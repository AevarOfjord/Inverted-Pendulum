// What the microcontroller decides: which force to apply, when to stop, and what to
// report.  No Arduino code in here, so the same file runs on a computer in tests and in the
// simulated rig (host_library.cpp).  pendulum_rig.ino connects it to the pins.
//
// tick() runs once per millisecond.  Twenty ticks make one control interval.  The joint readings
// come by radio, five ticks at a time and up to 3 ms late.  Once those of all twenty ticks of
// interval k are there they go to the computer, which answers with
//   CORRECT  a better force for the rest of interval k+1, and
//   PLAN     the forces for k+2 and, as a reserve, k+3.
// A message for an interval that has already begun is ignored, so a late answer cannot act at
// the wrong time; the reserve from the previous plan acts instead.
#pragma once

#include <math.h>
#include <stdint.h>
#include <string.h>

#include "joint_radio.hpp"

namespace rig {

constexpr int kTicks = 20;      // per control interval, 1 ms each
constexpr int kMaxLinks = 6;
constexpr float kTickSeconds = 0.001f;

// No configuration can go beyond these.
constexpr float kMaxForce = 120.0f;       // N
constexpr float kMaxTripSpeed = 6.0f;    // m/s
constexpr float kMaxTripPosition = 1.6f; // m
constexpr int kRadioTicks = 4;             // a report waits this long for joint readings, then leaves without them
constexpr int kJointTimeoutTicks = 25;     // a joint that is silent for longer ends the run
constexpr float kReactionSeconds = 0.012f; // from deciding to brake to the force acting, generously
constexpr float kBrakingShare = 0.7f;     // of the force limit that braking can count on; the cart may be heavier than told
constexpr float kHomingSpeed = 0.1f;       // m/s
constexpr float kHomingForce = 15.0f;      // N
constexpr int kHomingSilentTicks = 200;    // homing goes on only while the computer keeps asking for it
constexpr int kHomingStuckTicks = 1500;    // not moving for this long ends it

enum State : uint8_t { kIdle = 0, kRunning = 1, kBraking = 2, kFault = 3, kHoming = 4 };

enum Fault : uint8_t {
  kNone = 0,
  kEmergencyStop = 1,
  kLimitSwitch = 2,
  kPosition = 3,
  kSpeed = 4,
  kJointSensor = 5,
  kMotor = 6,
  kHostSilent = 7,
  kBadCommand = 8,
};

enum Reply : uint8_t {  // why the last START was refused
  kAccepted = 0,
  kNotConfigured = 1,
  kNotHomed = 2,
  kFaultActive = 3,
  kNotCentered = 4,
  kNotReady = 5,
};

enum MessageType : uint8_t { kConfigure = 1, kStart = 2, kStop = 3, kCorrect = 4, kPlan = 5, kClear = 6, kHome = 7, kTelemetry = 16 };

#pragma pack(push, 1)
struct Configuration {
  uint8_t n_links;
  float pulley_radius;       // m
  float moving_mass;         // kg, cart, motor rotor and pulleys
  float link_mass;           // kg, all links; counts when judging the stopping distance
  float force_limit;         // N
  float trip_position;       // m
  float trip_speed;          // m/s
};
struct Correct { uint32_t interval; float force[kTicks]; };  // N, for every tick of the interval
struct Plan { uint32_t interval; float force[kTicks]; float reserve; };  // the reserve is one force for the interval after
struct Telemetry {
  uint32_t interval;         // the interval these readings belong to
  uint8_t state, fault, homed, start_reply;
  float cart_speed;          // m/s at the last tick
  float cart[kTicks];        // m from the center of the track
  float joint[kTicks][kMaxLinks];  // rad, raw and relative to the part before; not a number where a reading is missing
  float force[kTicks];       // N, as commanded to the motor
};
#pragma pack(pop)

struct Inputs {
  float motor_angle;         // rad, positive moves the cart to +x
  float motor_speed;         // rad/s
  bool emergency_stop_closed;  // true while it is safe
  bool limit_low, limit_high;  // true while the cart presses that switch
  bool motor_ok;             // it reports in, without errors
};

struct Outputs {
  float torque;              // N m, positive pushes the cart to +x
  bool motor_enabled;
};

// Frame: A5 5A, type, length (16 bit), payload, CRC of type to payload.  Little-endian.
constexpr int kHeader = 5;
constexpr int kMaxPayload = 1024;

inline int frame(uint8_t type, const void* payload, int length, uint8_t* out) {
  out[0] = 0xA5;
  out[1] = 0x5A;
  out[2] = type;
  out[3] = uint8_t(length & 0xFF);
  out[4] = uint8_t(length >> 8);
  memcpy(out + kHeader, payload, size_t(length));
  const uint16_t crc = crc16(out + 2, 3 + length);
  out[kHeader + length] = uint8_t(crc & 0xFF);
  out[kHeader + length + 1] = uint8_t(crc >> 8);
  return kHeader + length + 2;
}

class Core {
 public:
  // ---- messages from the computer ------------------------------------------------------------

  void receive(uint8_t byte) {
    buffer_[filled_++] = byte;
    while (filled_ > 0 && !frame_may_start()) drop(1);
    if (filled_ < kHeader) return;
    const int length = buffer_[3] | (buffer_[4] << 8);
    if (filled_ < kHeader + length + 2) return;
    const uint16_t sent = uint16_t(buffer_[kHeader + length] | (buffer_[kHeader + length + 1] << 8));
    if (crc16(buffer_ + 2, 3 + length) == sent) {
      handle(buffer_[2], buffer_ + kHeader, length);
      drop(kHeader + length + 2);
    } else {
      drop(1);
      while (filled_ > 0 && !frame_may_start()) drop(1);
    }
  }

  // ---- readings from the joints ---------------------------------------------------------------

  // Block b holds the readings of the ticks 5 b - 4 to 5 b, so the last reading of an interval is
  // also the last of a block.  When tick() is about to run for the first tick of a block, this
  // returns true, and the receiver must be told the number.
  bool block_begins(uint8_t& number) const {
    number = uint8_t(count_ / kBatch + 1);
    return count_ % kBatch == 1;
  }

  void joints(const Batch& batch) {
    if (batch.link >= kMaxLinks || count_ == 0) return;
    // Which block it is: the newest one with this number that is over.
    const uint32_t over = (count_ - 1) / kBatch;
    const uint32_t age = uint8_t(uint8_t(over) - batch.block);
    if (age > 2 || over <= age) return;
    const uint32_t first = (over - age) * kBatch - (kBatch - 1);
    for (int i = 0; i < kBatch; ++i) {
      const uint32_t tick = first + uint32_t(i);
      if (batch.angle[i] == kNoReading) continue;
      Turns& turns = turns_[batch.link];
      if (turns.known && int32_t(tick - turns.tick) <= 0) continue;  // the repetition of a message
      int32_t step = int32_t((batch.angle[i] - turns.last) & (kTurn - 1));
      if (step >= int32_t(kTurn / 2)) step -= int32_t(kTurn);
      turns.total = turns.known ? turns.total + step : int32_t(batch.angle[i]);
      turns.last = batch.angle[i];
      turns.tick = tick;
      turns.known = true;
      store(batch.link, tick, float(turns.total) * (kTwoPi / float(kTurn)));
    }
  }

  // ---- one millisecond ------------------------------------------------------------------------

  // Returns true when an interval is complete and telemetry() holds it.
  bool tick(const Inputs& in, Outputs& out) {
    const float raw_position = in.motor_angle * config_.pulley_radius;
    const float speed = in.motor_speed * config_.pulley_radius;
    last_inputs_ = in;
    // A motor controller that lost power has forgotten where the cart is.
    if (!in.motor_ok) homed_ = seen_low_ = seen_high_ = false;
    else if (state_ == kIdle) home(in, raw_position);
    const float position = raw_position - center_;

    if (tick_ == 0 && state_ == kRunning) begin_interval();
    if (state_ == kRunning) check(in, position, speed);
    else if (state_ == kHoming) find_center(in, raw_position, speed);
    else if (state_ == kBraking && !in.motor_ok) state_ = kFault;

    float force = 0.0f;
    if (state_ == kRunning) {
      force = clamp(force_[tick_], config_.force_limit);
    } else if (state_ == kHoming) {
      force = clamp(60.0f * config_.moving_mass * (homing_speed(position) - speed), fminf(kHomingForce, config_.force_limit));
    } else if (state_ == kBraking) {
      // Slow the cart with up to the full force, then let go.
      force = clamp(-60.0f * config_.moving_mass * speed, config_.force_limit);
      if (fabsf(speed) < 0.03f || ++braking_ticks_ > 400) {
        state_ = kFault;
        force = 0.0f;
      }
    }
    out.motor_enabled = state_ == kRunning || state_ == kBraking || state_ == kHoming;
    out.torque = out.motor_enabled ? force * config_.pulley_radius : 0.0f;

    // The readings belong to the end of the previous tick's motion, the force to this one, so
    // the reading that this force leads to is stored by the next call.
    record(position, speed, force);
    ++count_;
    return release();
  }

  int telemetry(uint8_t* out) const { return frame(kTelemetry, &report_, int(sizeof(report_)), out); }

  State state() const { return state_; }
  Fault fault() const { return fault_; }

 private:
  static float clamp(float value, float limit) { return value > limit ? limit : (value < -limit ? -limit : value); }

  bool frame_may_start() const {
    if (buffer_[0] != 0xA5) return false;
    if (filled_ >= 2 && buffer_[1] != 0x5A) return false;
    if (filled_ >= kHeader && (buffer_[3] | (buffer_[4] << 8)) > kMaxPayload) return false;
    return true;
  }

  void drop(int count) {
    filled_ -= count;
    memmove(buffer_, buffer_ + count, size_t(filled_));
  }

  template <typename T>
  static bool read(const uint8_t* payload, int length, T& message) {
    if (length != int(sizeof(T))) return false;
    memcpy(&message, payload, sizeof(T));
    return true;
  }

  void handle(uint8_t type, const uint8_t* payload, int length) {
    if (type == kConfigure) {
      Configuration wanted;
      if (state_ == kIdle && read(payload, length, wanted) && valid(wanted)) {
        if (wanted.pulley_radius != config_.pulley_radius) seen_low_ = seen_high_ = homed_ = false;
        config_ = wanted;
        configured_ = true;
      }
    } else if (type == kStart) {
      start_reply_ = start();
    } else if (type == kStop) {
      if (state_ == kRunning || state_ == kHoming) brake(kNone);
    } else if (type == kHome) {
      uint8_t begin = 0;
      if (read(payload, length, begin)) begin_homing(begin != 0);
    } else if (type == kClear) {
      if (state_ == kFault) {
        state_ = kIdle;
        fault_ = kNone;
      }
      // Links can spin many turns as they fall.  Counting from one turn again keeps the numbers small.
      if (state_ == kIdle) for (Turns& turns : turns_) turns.known = false;
    } else if (type == kCorrect) {
      Correct message;
      if (state_ == kRunning && read(payload, length, message) && message.interval == interval_) {
        if (finite(message.force, kTicks)) memcpy(force_, message.force, sizeof(force_));
        else brake(kBadCommand);
      }
    } else if (type == kPlan) {
      Plan message;
      if (state_ == kRunning && read(payload, length, message) && message.interval == interval_ + 1) {
        if (finite(message.force, kTicks) && isfinite(message.reserve)) {
          plan_ = message;
          have_plan_ = true;
        } else {
          brake(kBadCommand);
        }
      }
    }
  }

  static bool valid(const Configuration& c) {
    return c.n_links >= 1 && c.n_links <= kMaxLinks && c.pulley_radius > 0.005f && c.pulley_radius < 0.1f &&
           c.moving_mass > 0.1f && c.moving_mass < 10.0f && c.link_mass >= 0.0f && c.link_mass < 5.0f && c.force_limit > 0.0f && c.force_limit <= kMaxForce &&
           c.trip_position > 0.0f &&
           c.trip_position <= kMaxTripPosition && c.trip_speed > 0.0f && c.trip_speed <= kMaxTripSpeed;
  }

  // The motor encoder does not know where the cart is.  Moving the cart to both limit switches
  // gives the center, and proves at every power-up that both switches work.
  void home(const Inputs& in, float raw_position) {
    if (!configured_ || homed_) return;
    if (in.limit_low && !in.limit_high && !seen_low_) { seen_low_ = true; low_ = raw_position; }
    if (in.limit_high && !in.limit_low && !seen_high_) { seen_high_ = true; high_ = raw_position; }
    if (!(seen_low_ && seen_high_)) return;
    const float half = 0.5f * (high_ - low_);
    if (fabsf(half - config_.trip_position) < 0.03f) {
      center_ = 0.5f * (high_ + low_);
      homed_ = true;
    } else {
      seen_low_ = seen_high_ = false;  // wrong direction, slipped belt or a switch that moved
    }
  }

  // The cart finds the switches by itself, slowly and with little force, so that nobody has to
  // reach behind the closed screen.  The computer repeats the message, with 0, for as long as it wants this.
  void begin_homing(bool begin) {
    homing_silent_ = 0;
    if (!begin) return;
    const Inputs& in = last_inputs_;
    if (state_ != kIdle || !configured_ || !in.motor_ok || !in.emergency_stop_closed || (in.limit_low && in.limit_high)) return;
    state_ = kHoming;
    fault_ = kNone;
    homed_ = seen_low_ = seen_high_ = false;
    // Where a switch opens is only known when the cart runs into it, so leave it first.
    homing_step_ = in.limit_low ? kLeaveLow : in.limit_high ? kLeaveHigh : kToLow;
    homing_stuck_ = 0;
  }

  float homing_speed(float position) const {
    if (homing_step_ == kToCenter) return clamp(-4.0f * position, kHomingSpeed);
    return homing_step_ == kLeaveLow || homing_step_ == kToHigh ? kHomingSpeed : -kHomingSpeed;
  }

  void find_center(const Inputs& in, float raw_position, float speed) {
    if (!in.motor_ok || !isfinite(raw_position) || !isfinite(speed)) return off(kMotor);
    if (!in.emergency_stop_closed) return brake(kEmergencyStop);
    if (++homing_silent_ > kHomingSilentTicks) return brake(kHostSilent);
    if (fabsf(speed) > 3.0f * kHomingSpeed) return brake(kSpeed);
    homing_stuck_ = fabsf(speed) < 0.2f * kHomingSpeed ? homing_stuck_ + 1 : 0;
    if (homing_step_ == kLeaveLow) {
      if (!in.limit_low) homing_step_ = kToLow;
    } else if (homing_step_ == kLeaveHigh) {
      if (!in.limit_high) homing_step_ = kToLow;
    } else if (homing_step_ == kToLow) {
      if (in.limit_high) return brake(kLimitSwitch);  // the motor turns the wrong way, or the switches are swapped
      if (in.limit_low) {
        low_ = raw_position;
        homing_step_ = kToHigh;
      }
    } else if (homing_step_ == kToHigh) {
      if (in.limit_high) {
        high_ = raw_position;
        if (fabsf(0.5f * (high_ - low_) - config_.trip_position) > 0.03f) return brake(kLimitSwitch);
        center_ = 0.5f * (high_ + low_);
        homed_ = true;
        homing_step_ = kToCenter;
      }
    } else if (fabsf(raw_position - center_) < 0.01f && fabsf(speed) < 0.04f) {
      state_ = kIdle;
      return;
    }
    if (homing_stuck_ > kHomingStuckTicks) return brake(kPosition);
  }

  Reply start() {
    if (!configured_) return kNotConfigured;
    if (state_ == kFault) return kFaultActive;
    if (state_ != kIdle) return kNotReady;
    if (!homed_) return kNotHomed;
    const Inputs& in = last_inputs_;
    bool ready = in.emergency_stop_closed && in.motor_ok && !in.limit_low && !in.limit_high;
    for (int i = 0; i < config_.n_links; ++i) ready = ready && joint_ok(i);
    if (!ready) return kNotReady;
    if (fabsf(in.motor_angle * config_.pulley_radius - center_) > 0.05f) return kNotCentered;
    state_ = kRunning;
    fault_ = kNone;
    hold(0.0f);
    have_plan_ = have_reserve_ = false;
    // The first complete interval applies no force: the computer needs one to answer.
    silent_grace_ = 2;
    return kAccepted;
  }

  void hold(float force) { for (float& tick : force_) tick = force; }

  void begin_interval() {
    if (have_plan_) {
      memcpy(force_, plan_.force, sizeof(force_));
      reserve_ = plan_.reserve;
      have_reserve_ = true;
      silent_grace_ = 0;
    } else if (have_reserve_) {
      hold(reserve_);
      have_reserve_ = false;
    } else if (silent_grace_ > 0) {
      --silent_grace_;
      hold(0.0f);
    } else {
      brake(kHostSilent);
    }
    have_plan_ = false;
  }

  void check(const Inputs& in, float position, float speed) {
    if (!in.motor_ok || !isfinite(position) || !isfinite(speed)) return off(kMotor);
    // The stop button's relay cuts the motor's power half a second later, whatever happens here.
    if (!in.emergency_stop_closed) return brake(kEmergencyStop);
    if (in.limit_low || in.limit_high) return brake(kLimitSwitch);
    if (fabsf(speed) > config_.trip_speed) return brake(kSpeed);
    if (fabsf(position) > config_.trip_position) return brake(kPosition);
    // Moving outwards too fast to stop in time counts as being outside already.
    const float outward = position > 0.0f ? speed : -speed;
    const float mass = config_.moving_mass + config_.link_mass;
    const float stopping = outward > 0.0f ? outward * kReactionSeconds + 0.5f * outward * outward * mass / (kBrakingShare * config_.force_limit) : 0.0f;
    if (fabsf(position) + stopping > config_.trip_position + 0.03f) return brake(kPosition);
    for (int i = 0; i < config_.n_links; ++i) if (!joint_ok(i)) return brake(kJointSensor);
  }

  void brake(Fault reason) {
    state_ = kBraking;
    fault_ = reason;
    braking_ticks_ = 0;
  }

  void off(Fault reason) {
    state_ = kFault;
    fault_ = reason;
  }

  enum HomingStep : uint8_t { kLeaveLow, kLeaveHigh, kToLow, kToHigh, kToCenter };

  static bool finite(const float* values, int count) {
    for (int i = 0; i < count; ++i) if (!isfinite(values[i])) return false;
    return true;
  }

  struct Turns { bool known = false; uint32_t last = 0, tick = 0; int32_t total = 0; };

  bool joint_ok(int link) const { return turns_[link].known && count_ - turns_[link].tick <= uint32_t(kJointTimeoutTicks); }

  // A reading of tick t is taken as tick() is called for the time number t, before the force of
  // that tick acts.  Entry e of a report is the state after tick e acted, so the reading that
  // belongs there is that of the next call.
  void store(int link, uint32_t tick, float angle) {
    if (!started_ || tick == 0) return;
    const uint32_t entry = tick - 1;
    if (waiting_ && entry - waiting_first_ < uint32_t(kTicks)) waiting_report_.joint[entry - waiting_first_][link] = angle;
    else if (entry - building_first_ < uint32_t(kTicks)) building_.joint[entry - building_first_][link] = angle;
  }

  void forget_joints(Telemetry& report) {
    for (auto& tick : report.joint) for (float& angle : tick) angle = NAN;
  }

  void record(float position, float speed, float force) {
    if (started_) {
      const int entry = tick_ == 0 ? kTicks - 1 : tick_ - 1;
      building_.cart[entry] = position;
      if (entry == kTicks - 1) {
        building_.interval = finished_interval_;
        building_.state = state_;
        building_.fault = fault_;
        building_.homed = homed_;
        building_.start_reply = start_reply_;
        building_.cart_speed = speed;
        waiting_report_ = building_;
        waiting_first_ = building_first_;
        waiting_ = true;
        waited_ = 0;
        building_first_ = count_;
        forget_joints(building_);
      }
    } else {
      building_first_ = count_;
      forget_joints(building_);
    }
    building_.force[tick_] = force;
    started_ = true;
    if (++tick_ == kTicks) {
      tick_ = 0;
      finished_interval_ = interval_++;
    }
  }

  // True when the waiting report has the readings of every link, or has waited long enough.
  bool release() {
    if (!waiting_) return false;
    bool complete = true;
    for (int i = 0; i < config_.n_links; ++i) complete = complete && isfinite(waiting_report_.joint[kTicks - 1][i]);
    if (!complete && waited_++ < kRadioTicks) return false;
    report_ = waiting_report_;
    waiting_ = false;
    return true;
  }

  Configuration config_{1, 0.03183f, 1.0f, 0.0f, 1.0f, 0.1f, 0.1f};
  Inputs last_inputs_{};
  State state_ = kIdle;
  Fault fault_ = kNone;
  Reply start_reply_ = kAccepted;
  bool configured_ = false, homed_ = false, seen_low_ = false, seen_high_ = false, started_ = false;
  float low_ = 0.0f, high_ = 0.0f, center_ = 0.0f;
  HomingStep homing_step_ = kToLow;
  int tick_ = 0, braking_ticks_ = 0, silent_grace_ = 0, homing_silent_ = 0, homing_stuck_ = 0;
  uint32_t interval_ = 0, finished_interval_ = 0;
  float force_[kTicks]{}, reserve_ = 0.0f;  // N
  Plan plan_{};
  bool have_plan_ = false, have_reserve_ = false;
  Telemetry building_{}, waiting_report_{}, report_{};
  uint32_t count_ = 0;                                // calls of tick()
  uint32_t building_first_ = 0, waiting_first_ = 0;   // the count at entry 0 of either report
  bool waiting_ = false;
  int waited_ = 0;
  Turns turns_[kMaxLinks]{};
  uint8_t buffer_[kHeader + kMaxPayload + 2]{};
  int filled_ = 0;
};

}  // namespace rig

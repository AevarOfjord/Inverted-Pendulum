// What the microcontroller on the cart decides: which force to apply, when to stop, and what to
// report.  No Arduino code in here, so the same file runs on a computer in tests and in the
// simulated rig (host_library.cpp).  pendulum_rig.ino connects it to the pins.
//
// tick() runs once per millisecond.  Twenty ticks make one control interval.  After the last
// tick of interval k the readings of all twenty ticks go to the computer, which answers with
//   CORRECT  a better force for the rest of interval k+1, and
//   PLAN     the forces for k+2 and, as a reserve, k+3.
// A message for an interval that has already begun is ignored, so a late answer cannot act at
// the wrong time; the reserve from the previous plan acts instead.
#pragma once

#include <math.h>
#include <stdint.h>
#include <string.h>

namespace rig {

constexpr int kTicks = 20;      // per control interval, 1 ms each
constexpr int kMaxLinks = 2;
constexpr float kTickSeconds = 0.001f;

// No configuration can go beyond these.
constexpr float kMaxForce = 80.0f;       // N
constexpr float kMaxTripSpeed = 3.0f;    // m/s
constexpr float kMaxTripPosition = 0.8f; // m
constexpr float kReactionSeconds = 0.012f; // from deciding to brake to the force acting, generously
constexpr float kBrakingShare = 0.7f;     // of the force limit that braking can count on; the cart may be heavier than told
constexpr float kMaxCompensation = 20.0f; // N, friction feed-forward and speed tracking together

enum State : uint8_t { kIdle = 0, kRunning = 1, kBraking = 2, kFault = 3 };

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

enum MessageType : uint8_t { kConfigure = 1, kStart = 2, kStop = 3, kCorrect = 4, kPlan = 5, kClear = 6, kTelemetry = 16 };

#pragma pack(push, 1)
struct Configuration {
  uint8_t n_links;
  float pulley_radius;       // m
  float moving_mass;         // kg, cart, motor rotor and pulleys
  float link_mass;           // kg, all links; counts when judging the stopping distance
  float force_limit;         // N
  float dry_friction;        // N to cancel
  float tracking_bandwidth;  // rad/s of the loop that holds the expected cart speed, 0 for none
  float tracking_lag;        // s from a force being due to its effect showing in motor_speed
  float trip_position;       // m
  float trip_speed;          // m/s
};
// A force together with the cart speed the model expects at the start and end of the interval.
struct Push { float force, speed_start, speed_end; };
struct Correct { uint32_t interval; Push push; };
struct Plan { uint32_t interval; Push push, reserve; };
struct Telemetry {
  uint32_t interval;         // the interval these readings belong to
  uint8_t state, fault, homed, start_reply;
  float cart_speed;          // m/s at the last tick
  float cart[kTicks];        // m from the center of the track
  float joint[kTicks][kMaxLinks];  // rad, raw and relative to the part the encoder sits on
  float force[kTicks];       // N, without the friction compensation
};
#pragma pack(pop)

struct Inputs {
  float motor_angle;         // rad, positive moves the cart to +x
  float motor_speed;         // rad/s
  float joint[kMaxLinks];    // rad
  bool joint_ok[kMaxLinks];
  bool emergency_stop_closed;  // true while it is safe
  bool limit_low, limit_high;  // true while the cart presses that switch
  bool motor_ok;             // it reports in, without errors
};

struct Outputs {
  float torque;              // N m, positive pushes the cart to +x
  bool motor_enabled;
};

inline uint16_t crc16(const uint8_t* data, int length) {  // CRC-16/CCITT-FALSE
  uint16_t crc = 0xFFFF;
  for (int i = 0; i < length; ++i) {
    crc ^= uint16_t(data[i]) << 8;
    for (int bit = 0; bit < 8; ++bit) crc = (crc & 0x8000) ? uint16_t((crc << 1) ^ 0x1021) : uint16_t(crc << 1);
  }
  return crc;
}

// Frame: A5 5A, type, length (16 bit), payload, CRC of type to payload.  Little-endian.
constexpr int kHeader = 5;
constexpr int kMaxPayload = 512;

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
    else if (state_ == kBraking && (!in.emergency_stop_closed || !in.motor_ok)) state_ = kFault;

    float force = 0.0f;
    if (state_ == kRunning) {
      force = clamp(push_.force, config_.force_limit);
    } else if (state_ == kBraking) {
      // Slow the cart with up to the full force, then let go.
      force = clamp(-60.0f * config_.moving_mass * speed, config_.force_limit);
      if (fabsf(speed) < 0.03f || ++braking_ticks_ > 400) {
        state_ = kFault;
        force = 0.0f;
      }
    }
    out.motor_enabled = state_ == kRunning || state_ == kBraking;
    const float compensation = state_ == kRunning ? clamp(friction(force, speed) + track(speed), kMaxCompensation) : 0.0f;
    out.torque = out.motor_enabled ? (force + compensation) * config_.pulley_radius : 0.0f;

    // The readings belong to the end of the previous tick's motion, the force to this one, so
    // the reading that this force leads to is stored by the next call.
    return record(in, position, speed, force);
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
      if (state_ == kRunning) brake(kNone);
    } else if (type == kClear) {
      if (state_ == kFault) {
        state_ = kIdle;
        fault_ = kNone;
      }
    } else if (type == kCorrect) {
      Correct message;
      if (state_ == kRunning && read(payload, length, message) && message.interval == interval_) {
        if (finite(message.push)) push_ = message.push;
        else brake(kBadCommand);
      }
    } else if (type == kPlan) {
      Plan message;
      if (state_ == kRunning && read(payload, length, message) && message.interval == interval_ + 1) {
        if (finite(message.push) && finite(message.reserve)) {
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
           c.dry_friction >= 0.0f && c.dry_friction <= 20.0f && c.tracking_bandwidth >= 0.0f &&
           c.tracking_bandwidth <= 200.0f && c.tracking_lag >= 0.0f && c.tracking_lag < 0.02f && c.trip_position > 0.0f &&
           c.trip_position <= kMaxTripPosition && c.trip_speed > 0.0f && c.trip_speed <= kMaxTripSpeed;
  }

  // The motor encoder does not know where the cart is.  Pushing the cart by hand to both limit
  // switches gives the center, and proves at every power-up that both switches work.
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

  Reply start() {
    if (!configured_) return kNotConfigured;
    if (state_ == kFault) return kFaultActive;
    if (state_ != kIdle) return kNotReady;
    if (!homed_) return kNotHomed;
    const Inputs& in = last_inputs_;
    bool ready = in.emergency_stop_closed && in.motor_ok && !in.limit_low && !in.limit_high;
    for (int i = 0; i < config_.n_links; ++i) ready = ready && in.joint_ok[i];
    if (!ready) return kNotReady;
    if (fabsf(in.motor_angle * config_.pulley_radius - center_) > 0.05f) return kNotCentered;
    state_ = kRunning;
    fault_ = kNone;
    push_ = Push{0.0f, 0.0f, 0.0f};
    unexplained_ = half_lagged_ = lagged_ = 0.0f;
    have_plan_ = have_reserve_ = false;
    bad_joint_ticks_ = 0;
    // The first complete interval applies no force: the computer needs one to answer.
    silent_grace_ = 2;
    return kAccepted;
  }

  void begin_interval() {
    if (have_plan_) {
      push_ = plan_.push;
      reserve_ = plan_.reserve;
      have_reserve_ = true;
      silent_grace_ = 0;
    } else if (have_reserve_) {
      push_ = reserve_;
      have_reserve_ = false;
    } else if (silent_grace_ > 0) {
      --silent_grace_;
      push_ = Push{0.0f, 0.0f, 0.0f};
    } else {
      brake(kHostSilent);
    }
    have_plan_ = false;
  }

  void check(const Inputs& in, float position, float speed) {
    if (!in.emergency_stop_closed) return off(kEmergencyStop);
    if (!in.motor_ok || !isfinite(position) || !isfinite(speed)) return off(kMotor);
    if (in.limit_low || in.limit_high) return brake(kLimitSwitch);
    if (fabsf(speed) > config_.trip_speed) return brake(kSpeed);
    if (fabsf(position) > config_.trip_position) return brake(kPosition);
    // Moving outwards too fast to stop in time counts as being outside already.
    const float outward = position > 0.0f ? speed : -speed;
    const float mass = config_.moving_mass + config_.link_mass;
    const float stopping = outward > 0.0f ? outward * kReactionSeconds + 0.5f * outward * outward * mass / (kBrakingShare * config_.force_limit) : 0.0f;
    if (fabsf(position) + stopping > config_.trip_position + 0.03f) return brake(kPosition);
    bool good = true;
    for (int i = 0; i < config_.n_links; ++i) good = good && in.joint_ok[i];
    bad_joint_ticks_ = good ? 0 : bad_joint_ticks_ + 1;
    if (bad_joint_ticks_ > 5) brake(kJointSensor);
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

  // Dry friction opposes the motion, or the push when the cart stands still.
  float friction(float force, float speed) const {
    const float moving = tanhf(speed / 0.02f);
    return config_.dry_friction * (moving + (1.0f - fabsf(moving)) * tanhf(force / 2.0f));
  }

  // Friction is never known exactly.  The cart is heavy compared with the links, so making it
  // move at the speed the model expects removes what is left of the friction.
  float track(float speed) {
    if (config_.tracking_bandwidth <= 0.0f) return 0.0f;
    const float due = push_.speed_start + (push_.speed_end - push_.speed_start) * (float(tick_) / kTicks);
    // The measured speed is a few milliseconds old.  Compare it with an equally old expectation,
    // or every hard acceleration would look like friction.
    const float share = kTickSeconds / (0.5f * config_.tracking_lag + kTickSeconds);
    half_lagged_ += share * (due - half_lagged_);
    lagged_ += share * (half_lagged_ - lagged_);
    const float error = lagged_ - speed;
    const float w = config_.tracking_bandwidth;
    unexplained_ = clamp(unexplained_ + w * w * config_.moving_mass * error * kTickSeconds, kMaxCompensation);
    return 2.0f * w * config_.moving_mass * error + unexplained_;
  }

  static bool finite(const Push& p) { return isfinite(p.force) && isfinite(p.speed_start) && isfinite(p.speed_end); }

  bool record(const Inputs& in, float position, float speed, float force) {
    // Entry t of the report is the state after tick t acted, which is what this call measures
    // for t - 1.  The forces are therefore written one entry ahead.
    bool complete = false;
    if (started_) {
      const int entry = tick_ == 0 ? kTicks - 1 : tick_ - 1;
      building_.cart[entry] = position;
      for (int i = 0; i < kMaxLinks; ++i) building_.joint[entry][i] = in.joint[i];
      if (entry == kTicks - 1) {
        building_.interval = finished_interval_;
        building_.state = state_;
        building_.fault = fault_;
        building_.homed = homed_;
        building_.start_reply = start_reply_;
        building_.cart_speed = speed;
        report_ = building_;
        complete = true;
      }
    }
    building_.force[tick_] = force;
    started_ = true;
    if (++tick_ == kTicks) {
      tick_ = 0;
      finished_interval_ = interval_++;
    }
    return complete;
  }

  Configuration config_{1, 0.03183f, 1.0f, 0.0f, 1.0f, 0.0f, 0.0f, 0.0f, 0.1f, 0.1f};
  Inputs last_inputs_{};
  State state_ = kIdle;
  Fault fault_ = kNone;
  Reply start_reply_ = kAccepted;
  bool configured_ = false, homed_ = false, seen_low_ = false, seen_high_ = false, started_ = false;
  float low_ = 0.0f, high_ = 0.0f, center_ = 0.0f;
  int tick_ = 0, braking_ticks_ = 0, bad_joint_ticks_ = 0, silent_grace_ = 0;
  uint32_t interval_ = 0, finished_interval_ = 0;
  Push push_{}, reserve_{};
  float unexplained_ = 0.0f;  // N, what speed tracking has learned about friction so far
  float half_lagged_ = 0.0f, lagged_ = 0.0f;
  Plan plan_{};
  bool have_plan_ = false, have_reserve_ = false;
  Telemetry building_{}, report_{};
  uint8_t buffer_[kHeader + kMaxPayload + 2]{};
  int filled_ = 0;
};

}  // namespace rig

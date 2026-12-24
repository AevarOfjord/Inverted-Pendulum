// Data formats of the encoder on joint 2 and of the motor controller.  No Arduino code in here.
#pragma once

#include <math.h>
#include <stdint.h>
#include <string.h>

namespace rig {

constexpr float kTwoPi = 6.28318530718f;

// AMT22, 14 bit, single turn.  The two top bits are odd parity over the odd and even bits.
inline bool amt22_valid(uint16_t word) {
  uint16_t folded = word;
  folded ^= folded >> 8;
  folded ^= folded >> 4;
  folded ^= folded >> 2;
  return (folded & 3) == 3;
}
inline uint16_t amt22_position(uint16_t word) { return word & 0x3FFF; }

// Turns the 0 to 16383 position into an angle that does not jump after a full turn.
class Unwrapper {
 public:
  float update(uint16_t position) {
    if (!started_) {
      started_ = true;
      counts_ = position;
    } else {
      int step = int(position) - int(last_);
      if (step > 8192) step -= 16384;
      if (step < -8192) step += 16384;
      counts_ += step;
    }
    last_ = position;
    return float(counts_) * (kTwoPi / 16384.0f);
  }

 private:
  bool started_ = false;
  uint16_t last_ = 0;
  int32_t counts_ = 0;
};

// ODrive "CANSimple": 11-bit id = node << 5 | command, little-endian payload.
enum OdriveCommand : uint32_t {
  kHeartbeat = 0x001,
  kSetAxisState = 0x007,
  kEncoderEstimates = 0x009,
  kSetControllerMode = 0x00B,
  kSetInputTorque = 0x00E,
  kClearErrors = 0x018,
};
constexpr uint32_t kAxisIdle = 1, kAxisClosedLoop = 8, kTorqueControl = 1, kPassthrough = 1;

struct OdriveStatus {
  uint32_t axis_error = 0;
  uint8_t axis_state = 0;
  float position = 0.0f;  // revolutions
  float speed = 0.0f;     // revolutions per second
  uint32_t heartbeat_ms = 0, encoder_ms = 0;
  bool seen = false;

  void receive(uint32_t id, const uint8_t* data, uint8_t length, uint32_t node, uint32_t now_ms) {
    if (length != 8 || (id >> 5) != node) return;
    if ((id & 0x1F) == kHeartbeat) {
      memcpy(&axis_error, data, 4);
      axis_state = data[4];
      heartbeat_ms = now_ms;
      seen = true;
    } else if ((id & 0x1F) == kEncoderEstimates) {
      memcpy(&position, data, 4);
      memcpy(&speed, data + 4, 4);
      encoder_ms = now_ms;
    }
  }

  // enabled_ms: how long the motor should have been on, 0 while it should be off.
  bool healthy(uint32_t now_ms, uint32_t enabled_ms) const {
    return seen && axis_error == 0 && now_ms - heartbeat_ms < 100 && now_ms - encoder_ms < 6 &&
           (enabled_ms < 60 || axis_state == kAxisClosedLoop);
  }
};

}  // namespace rig

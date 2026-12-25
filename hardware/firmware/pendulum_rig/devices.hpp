// Data formats of the motor controller.  No Arduino code in here.
#pragma once

#include <stdint.h>
#include <string.h>

namespace rig {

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

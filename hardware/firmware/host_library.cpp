// The firmware's decisions as a library for the computer, used by the simulated rig and tests.
#include "pendulum_rig/devices.hpp"
#include "pendulum_rig/rig_core.hpp"

#include <new>

extern "C" {
void* rig_create() { return new (std::nothrow) rig::Core(); }
void rig_destroy(void* core) { delete static_cast<rig::Core*>(core); }
void rig_receive(void* core, const uint8_t* bytes, int count) {
  for (int i = 0; i < count; ++i) static_cast<rig::Core*>(core)->receive(bytes[i]);
}
// inputs: motor angle, motor speed, joint 1, joint 2.  flags: joint 1 ok, joint 2 ok, emergency
// stop closed, low limit, high limit, motor ok.  outputs: torque, enabled.
int rig_tick(void* core, const double* inputs, const uint8_t* flags, double* outputs) {
  rig::Inputs in;
  in.motor_angle = float(inputs[0]);
  in.motor_speed = float(inputs[1]);
  in.joint[0] = float(inputs[2]);
  in.joint[1] = float(inputs[3]);
  in.joint_ok[0] = flags[0];
  in.joint_ok[1] = flags[1];
  in.emergency_stop_closed = flags[2];
  in.limit_low = flags[3];
  in.limit_high = flags[4];
  in.motor_ok = flags[5];
  rig::Outputs out;
  const bool complete = static_cast<rig::Core*>(core)->tick(in, out);
  outputs[0] = out.torque;
  outputs[1] = out.motor_enabled ? 1.0 : 0.0;
  return complete;
}
int rig_telemetry(void* core, uint8_t* out) { return static_cast<rig::Core*>(core)->telemetry(out); }
int rig_state(void* core) { return static_cast<rig::Core*>(core)->state(); }
int rig_fault(void* core) { return static_cast<rig::Core*>(core)->fault(); }

// The device formats, for tests.
int rig_amt22_valid(int word) { return rig::amt22_valid(uint16_t(word)); }
// Feeds one CAN message to a fresh status and returns: healthy, axis state, position, speed.
void rig_odrive(int id, const uint8_t* data, int length, double* outputs) {
  rig::OdriveStatus status;
  status.receive(uint32_t(id), data, uint8_t(length), 0, 5);
  outputs[0] = status.healthy(5, 0);
  outputs[1] = status.axis_state;
  outputs[2] = status.position;
  outputs[3] = status.speed;
}
double rig_unwrap(const int* positions, int count) {
  rig::Unwrapper unwrapper;
  float angle = 0.0f;
  for (int i = 0; i < count; ++i) angle = unwrapper.update(uint16_t(positions[i]));
  return angle;
}
}

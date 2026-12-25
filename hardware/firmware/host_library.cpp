// The firmware's decisions as a library for the computer, used by the simulated rig and tests.
#include "pendulum_rig/devices.hpp"
#include "pendulum_rig/rig_core.hpp"

#include <new>

namespace {
struct Machine {
  rig::Core core;
  rig::BatchReader radio;
};
rig::Core& core_of(void* machine) { return static_cast<Machine*>(machine)->core; }
}  // namespace

extern "C" {
void* rig_create() { return new (std::nothrow) Machine(); }
void rig_destroy(void* machine) { delete static_cast<Machine*>(machine); }
void rig_receive(void* machine, const uint8_t* bytes, int count) {
  for (int i = 0; i < count; ++i) core_of(machine).receive(bytes[i]);
}
// Bytes from the radio receiver.
void rig_radio(void* machine, const uint8_t* bytes, int count) {
  rig::Batch batch;
  for (int i = 0; i < count; ++i)
    if (static_cast<Machine*>(machine)->radio.feed(bytes[i], batch)) core_of(machine).joints(batch);
}
// The number of the block that the next tick begins, or -1.
int rig_block(void* machine) {
  uint8_t number;
  return core_of(machine).block_begins(number) ? number : -1;
}
// inputs: motor angle, motor speed.  flags: emergency stop closed, low limit, high limit, motor
// ok.  outputs: torque, enabled.
int rig_tick(void* machine, const double* inputs, const uint8_t* flags, double* outputs) {
  rig::Inputs in;
  in.motor_angle = float(inputs[0]);
  in.motor_speed = float(inputs[1]);
  in.emergency_stop_closed = flags[0];
  in.limit_low = flags[1];
  in.limit_high = flags[2];
  in.motor_ok = flags[3];
  rig::Outputs out;
  const bool complete = core_of(machine).tick(in, out);
  outputs[0] = out.torque;
  outputs[1] = out.motor_enabled ? 1.0 : 0.0;
  return complete;
}
int rig_telemetry(void* machine, uint8_t* out) { return core_of(machine).telemetry(out); }
int rig_state(void* machine) { return core_of(machine).state(); }
int rig_fault(void* machine) { return core_of(machine).fault(); }

// What a joint sends: angles in steps of 2^24 per turn, negative for no reading.
void rig_pack(int link, int block, const int* angles, uint8_t* out) {
  rig::Batch batch;
  batch.link = uint8_t(link);
  batch.block = uint8_t(block);
  for (int i = 0; i < rig::kBatch; ++i) batch.angle[i] = angles[i] < 0 ? rig::kNoReading : uint32_t(angles[i]);
  rig::pack(batch, out);
}

// ---- the device formats, for tests ---------------------------------------------------------------
int rig_mt6835(const uint8_t* bytes) { return int(rig::mt6835_angle(bytes)); }
int rig_average(const int* angles, const double* microseconds, int count) {
  rig::Average average;
  for (int i = 0; i < count; ++i) average.add(uint32_t(angles[i]), float(microseconds[i]));
  return int(average.finish());
}
// Feeds one CAN message to a fresh status and returns: healthy, axis state, position, speed.
void rig_odrive(int id, const uint8_t* data, int length, double* outputs) {
  rig::OdriveStatus status;
  status.receive(uint32_t(id), data, uint8_t(length), 0, 5);
  outputs[0] = status.healthy(5, 0);
  outputs[1] = status.axis_state;
  outputs[2] = status.position;
  outputs[3] = status.speed;
}
}

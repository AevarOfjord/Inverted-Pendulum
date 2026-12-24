// Program for the Teensy 4.1 on the cart.  Wiring: docs/hardware/build.md.
//
// Needs Teensyduino, which brings the Encoder, FlexCAN_T4 and SPI libraries.  This file only
// connects pins to rig_core.hpp, where all decisions are made and which is tested on a computer.
#include <Arduino.h>
#include <Encoder.h>
#include <FlexCAN_T4.h>
#include <SPI.h>

#include "devices.hpp"
#include "rig_core.hpp"

// ---- change these for your build ---------------------------------------------------------------
constexpr float MOTOR_SIGN = 1.0f;        // -1 if positive torque moves the cart to -x
constexpr uint32_t ODRIVE_NODE = 0;       // axis0.config.can.node_id
constexpr float JOINT_1_COUNTS = 20000.0f;  // four per line of the encoder disc
// ------------------------------------------------------------------------------------------------

constexpr int PIN_JOINT_1_A = 2, PIN_JOINT_1_B = 3;
constexpr int PIN_EMERGENCY_STOP = 4;     // closed to ground while it is safe to move
constexpr int PIN_LIMIT_LOW = 5, PIN_LIMIT_HIGH = 6;  // normally closed to ground, open when pressed
constexpr int PIN_JOINT_2_SELECT = 10;    // SPI on 11, 12, 13
                                          // CAN1 on 22 (TX) and 23 (RX)

Encoder joint_1(PIN_JOINT_1_A, PIN_JOINT_1_B);
FlexCAN_T4<CAN1, RX_SIZE_256, TX_SIZE_16> can;
IntervalTimer timer;
volatile uint32_t ticks_due = 0;

rig::Core core;
rig::OdriveStatus motor;
rig::Unwrapper joint_2_turns;
rig::Inputs inputs;
bool enabled = false;
uint32_t enabled_since = 0;

void on_timer() { ++ticks_due; }

void send(uint32_t command, const void* payload, uint8_t length) {
  CAN_message_t message;
  message.id = ODRIVE_NODE << 5 | command;
  message.len = length;
  memcpy(message.buf, payload, length);
  can.write(message);
}

void enable_motor(bool on) {
  if (on) {
    const uint8_t identify = 0;
    const uint32_t mode[2] = {rig::kTorqueControl, rig::kPassthrough};
    send(rig::kClearErrors, &identify, 1);
    send(rig::kSetControllerMode, mode, 8);
  }
  const uint32_t state = on ? rig::kAxisClosedLoop : rig::kAxisIdle;
  send(rig::kSetAxisState, &state, 4);
  enabled = on;
  enabled_since = millis();
}

void read_joint_2() {
  SPI.beginTransaction(SPISettings(1000000, MSBFIRST, SPI_MODE0));
  digitalWriteFast(PIN_JOINT_2_SELECT, LOW);
  delayMicroseconds(3);
  const uint8_t high = SPI.transfer(0);
  delayMicroseconds(3);
  const uint8_t low = SPI.transfer(0);
  delayMicroseconds(3);
  digitalWriteFast(PIN_JOINT_2_SELECT, HIGH);
  SPI.endTransaction();
  const uint16_t word = uint16_t(high) << 8 | low;
  inputs.joint_ok[1] = rig::amt22_valid(word);
  if (inputs.joint_ok[1]) inputs.joint[1] = joint_2_turns.update(rig::amt22_position(word));
}

void setup() {
  Serial.begin(2000000);
  pinMode(PIN_EMERGENCY_STOP, INPUT_PULLUP);
  pinMode(PIN_LIMIT_LOW, INPUT_PULLUP);
  pinMode(PIN_LIMIT_HIGH, INPUT_PULLUP);
  pinMode(PIN_JOINT_2_SELECT, OUTPUT);
  digitalWriteFast(PIN_JOINT_2_SELECT, HIGH);
  SPI.begin();
  can.begin();
  can.setBaudRate(1000000);
  delay(300);  // the joint 2 encoder needs 200 ms to start
  timer.begin(on_timer, 1000);
}

void loop() {
  CAN_message_t message;
  while (can.read(message)) motor.receive(message.id, message.buf, message.len, ODRIVE_NODE, millis());
  while (Serial.available() > 0) core.receive(uint8_t(Serial.read()));

  noInterrupts();
  const uint32_t due = ticks_due;
  ticks_due = 0;
  interrupts();
  if (due == 0) return;

  inputs.joint[0] = float(joint_1.read()) * (rig::kTwoPi / JOINT_1_COUNTS);
  inputs.joint_ok[0] = true;  // a quadrature encoder cannot report its own failure
  read_joint_2();
  inputs.motor_angle = MOTOR_SIGN * rig::kTwoPi * motor.position;
  inputs.motor_speed = MOTOR_SIGN * rig::kTwoPi * motor.speed;
  inputs.emergency_stop_closed = digitalReadFast(PIN_EMERGENCY_STOP) == LOW;
  inputs.limit_low = digitalReadFast(PIN_LIMIT_LOW) == HIGH;
  inputs.limit_high = digitalReadFast(PIN_LIMIT_HIGH) == HIGH;
  const uint32_t now = millis();
  // More than one tick due means this program fell behind, which must never happen in a run.
  inputs.motor_ok = motor.healthy(now, enabled ? now - enabled_since : 0) && (due == 1 || !enabled);

  rig::Outputs outputs;
  const bool complete = core.tick(inputs, outputs);
  if (outputs.motor_enabled != enabled) enable_motor(outputs.motor_enabled);
  // An old error, such as the watchdog tripping during a restart, would block the next start.
  // Clearing it does not switch the motor on.
  static uint32_t cleared = 0;
  if (!enabled && motor.axis_error != 0 && now - cleared > 1000) {
    const uint8_t identify = 0;
    send(rig::kClearErrors, &identify, 1);
    cleared = now;
  }
  // Sent every millisecond, also when it is zero: silence trips the motor controller's watchdog.
  const float torque = MOTOR_SIGN * outputs.torque;
  send(rig::kSetInputTorque, &torque, 4);

  if (complete) {
    static uint8_t report[600];
    const int length = core.telemetry(report);
    if (Serial.availableForWrite() >= length) Serial.write(report, size_t(length));
  }
}

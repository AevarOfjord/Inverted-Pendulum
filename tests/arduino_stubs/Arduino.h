// Just enough of the Arduino and Teensy interfaces to compile pendulum_rig.ino in a test.
#pragma once
#include <stddef.h>
#include <stdint.h>
#include <string.h>
enum { LOW, HIGH, INPUT_PULLUP, OUTPUT };
void pinMode(uint8_t pin, uint8_t mode);
void digitalWriteFast(uint8_t pin, uint8_t value);
uint8_t digitalReadFast(uint8_t pin);
void delay(uint32_t milliseconds);
void delayMicroseconds(uint32_t microseconds);
uint32_t millis();
void noInterrupts();
void interrupts();
struct IntervalTimer {
  bool begin(void (*function)(), float microseconds);
};
struct UsbSerial {
  void begin(long rate);
  int available();
  int read();
  int availableForWrite();
  size_t write(const uint8_t* data, size_t length);
};
extern UsbSerial Serial;

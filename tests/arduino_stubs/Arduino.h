// Just enough of the Arduino and Teensy interfaces to compile the programs of the rig in a test.
#pragma once
#include <stddef.h>
#include <stdint.h>
#include <string.h>
enum { LOW, HIGH, INPUT_PULLUP, OUTPUT };
void pinMode(uint8_t pin, uint8_t mode);
void digitalWrite(uint8_t pin, uint8_t value);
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
  size_t write(uint8_t byte);
  void println(const char* text);
  void addMemoryForRead(void* buffer, size_t length);
};
extern UsbSerial Serial, Serial1;

// The registers of the nRF52840 that joint_radio.ino uses.
struct NrfClock { volatile uint32_t EVENTS_HFCLKSTARTED, TASKS_HFCLKSTART; };
struct NrfTimer { volatile uint32_t TASKS_START, TASKS_CAPTURE[6], MODE, BITMODE, PRESCALER, CC[6]; };
struct NrfPpi { struct { volatile uint32_t EEP, TEP; } CH[20]; volatile uint32_t CHENSET; };
struct NrfRadio {
  volatile uint32_t TASKS_TXEN, TASKS_RXEN, TASKS_START, TASKS_DISABLE, EVENTS_ADDRESS, EVENTS_END, EVENTS_DISABLED,
      EVENTS_CRCERROR, SHORTS, CRCSTATUS, PACKETPTR, FREQUENCY, TXPOWER, MODE, PCNF0, PCNF1, BASE0, PREFIX0, TXADDRESS,
      RXADDRESSES, CRCCNF, CRCPOLY, CRCINIT, DATAWHITEIV, MODECNF0, POWER;
};
extern NrfClock* NRF_CLOCK;
extern NrfTimer* NRF_TIMER3;
extern NrfPpi* NRF_PPI;
extern NrfRadio* NRF_RADIO;

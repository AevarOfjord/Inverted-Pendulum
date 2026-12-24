#pragma once
#include <stdint.h>
enum { MSBFIRST = 1, SPI_MODE0 = 0 };
struct SPISettings {
  SPISettings(uint32_t clock, uint8_t order, uint8_t mode);
};
struct SpiPort {
  void begin();
  void beginTransaction(SPISettings settings);
  uint8_t transfer(uint8_t value);
  void endTransaction();
};
extern SpiPort SPI;

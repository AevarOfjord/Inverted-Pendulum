#pragma once
#include <stdint.h>
struct Encoder {
  Encoder(uint8_t pin_a, uint8_t pin_b);
  int32_t read();
};

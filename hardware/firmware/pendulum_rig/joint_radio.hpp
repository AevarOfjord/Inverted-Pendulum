// What the joint sensors, the radio receiver and the microcontroller say to each other.  No
// Arduino code in here.  The same file is copied into joint_node/ and receiver/ (a test checks
// that the copies agree), because the Arduino program only compiles what lies in its own folder.
//
// Every joint has its own magnetic sensor (MT6835), radio board and battery, so no wire has to
// cross a joint.  The microcontroller marks every fifth tick for the receiver, the receiver
// sends a beacon, and the boards read their sensor at the same five ticks.  They then answer one
// after the other, and all of them a second time on another channel.
#pragma once

#include <math.h>
#include <stdint.h>
#include <string.h>

namespace rig {

constexpr float kTwoPi = 6.28318530718f;
constexpr int kBatch = 5;                      // readings, one per tick, in one message
constexpr uint32_t kTurn = 1u << 24;           // steps per turn in a message; the sensor has 2^21
constexpr uint32_t kNoReading = 0xFFFFFFFFu;

inline uint16_t crc16(const uint8_t* data, int length) {  // CRC-16/CCITT-FALSE
  uint16_t crc = 0xFFFF;
  for (int i = 0; i < length; ++i) {
    crc ^= uint16_t(data[i]) << 8;
    for (int bit = 0; bit < 8; ++bit) crc = (crc & 0x8000) ? uint16_t((crc << 1) ^ 0x1021) : uint16_t(crc << 1);
  }
  return crc;
}

// ---- the sensor -----------------------------------------------------------------------------

inline uint8_t mt6835_crc(uint32_t value) {  // polynomial x^8 + x^2 + x + 1 over 24 bits
  uint8_t crc = 0;
  for (int byte = 2; byte >= 0; --byte) {
    crc ^= uint8_t(value >> (8 * byte));
    for (int bit = 0; bit < 8; ++bit) crc = (crc & 0x80) ? uint8_t((crc << 1) ^ 0x07) : uint8_t(crc << 1);
  }
  return crc;
}

// The four bytes after the burst command 0xA003: 21 bits of angle, 3 of status, then the CRC.
// Returns steps of 2^21 per turn, or kNoReading when damaged or when the sensor warns that the
// magnet is too weak, the voltage too low or the speed too high.
inline uint32_t mt6835_angle(const uint8_t bytes[4]) {
  const uint32_t value = uint32_t(bytes[0]) << 16 | uint32_t(bytes[1]) << 8 | bytes[2];
  if (mt6835_crc(value) != bytes[3] || (value & 7) != 0) return kNoReading;
  return value >> 3;
}

// Averages many quick readings around one tick.  A mean over many of them has less noise and
// finer steps than any single one.
class Average {
 public:
  void add(uint32_t angle, float microseconds) {  // time from the tick, may be negative
    if (angle == kNoReading) return;
    if (count_ == 0) first_ = angle;
    int32_t step = int32_t((angle - first_) & 0x1FFFFF);
    if (step >= 0x100000) step -= 0x200000;
    // A straight line through the readings, taken at the tick itself.
    const double y = step, t = microseconds;
    ++count_; sum_y_ += y; sum_t_ += t; sum_tt_ += t * t; sum_ty_ += t * y;
  }
  uint32_t finish() {  // steps of kTurn, or kNoReading after too few good readings
    uint32_t result = kNoReading;
    if (count_ >= 4) {
      const double n = count_, spread = n * sum_tt_ - sum_t_ * sum_t_;
      const double slope = spread > 1.0 ? (n * sum_ty_ - sum_t_ * sum_y_) / spread : 0.0;
      const double at_tick = (sum_y_ - slope * sum_t_) / n;
      result = uint32_t(int64_t(first_) * 8 + int64_t(floor(at_tick * 8.0 + 0.5))) & (kTurn - 1);
    }
    *this = Average();
    return result;
  }

 private:
  int count_ = 0;
  uint32_t first_ = 0;
  double sum_y_ = 0.0, sum_t_ = 0.0, sum_tt_ = 0.0, sum_ty_ = 0.0;
};

// ---- messages ---------------------------------------------------------------------------------

constexpr int kBatchBytes = 22;

struct Batch {
  uint8_t link = 0;                 // 0 is the joint at the cart
  uint8_t block = 0;                // which five ticks, counted by the microcontroller modulo 256
  uint8_t battery = 0;              // steps of 20 mV
  uint32_t angle[kBatch]{};         // steps of kTurn, or kNoReading
};

// Two marker bytes, link, block, battery, 5 x 24 bits, CRC.  0xFFFFFF stands for no reading.
inline void pack(const Batch& batch, uint8_t out[kBatchBytes]) {
  out[0] = 0x5A;
  out[1] = 0xC3;
  out[2] = batch.link;
  out[3] = batch.block;
  out[4] = batch.battery;
  for (int i = 0; i < kBatch; ++i) {
    uint32_t angle = batch.angle[i];
    if (angle == kNoReading) angle = 0xFFFFFF;
    else if (angle == 0xFFFFFF) angle = 0xFFFFFE;
    out[5 + 3 * i] = uint8_t(angle);
    out[6 + 3 * i] = uint8_t(angle >> 8);
    out[7 + 3 * i] = uint8_t(angle >> 16);
  }
  const uint16_t crc = crc16(out, kBatchBytes - 2);
  out[kBatchBytes - 2] = uint8_t(crc);
  out[kBatchBytes - 1] = uint8_t(crc >> 8);
}

inline bool unpack(const uint8_t in[kBatchBytes], Batch& batch) {
  if (in[0] != 0x5A || in[1] != 0xC3) return false;
  if (crc16(in, kBatchBytes - 2) != uint16_t(in[kBatchBytes - 2] | in[kBatchBytes - 1] << 8)) return false;
  batch.link = in[2];
  batch.block = in[3];
  batch.battery = in[4];
  for (int i = 0; i < kBatch; ++i) {
    const uint32_t angle = uint32_t(in[5 + 3 * i]) | uint32_t(in[6 + 3 * i]) << 8 | uint32_t(in[7 + 3 * i]) << 16;
    batch.angle[i] = angle == 0xFFFFFF ? kNoReading : angle;
  }
  return true;
}

// Finds batches in the stream of bytes from the receiver.
class BatchReader {
 public:
  bool feed(uint8_t byte, Batch& batch) {
    buffer_[filled_++] = byte;
    while (filled_ > 0 && (buffer_[0] != 0x5A || (filled_ > 1 && buffer_[1] != 0xC3))) drop();
    if (filled_ < kBatchBytes) return false;
    if (unpack(buffer_, batch)) {
      filled_ = 0;
      return true;
    }
    drop();
    while (filled_ > 0 && (buffer_[0] != 0x5A || (filled_ > 1 && buffer_[1] != 0xC3))) drop();
    return false;
  }

 private:
  void drop() { memmove(buffer_, buffer_ + 1, size_t(--filled_)); }
  uint8_t buffer_[kBatchBytes]{};
  int filled_ = 0;
};

}  // namespace rig

// Program for the small radio boards (Seeed XIAO nRF52840): one on every joint, and one as the
// receiver next to the Teensy.  Set ROLE, then flash the board.
//
// Never tried on real boards.  A test only checks that this file compiles, and the messages and
// the averaging, which live in joint_radio.hpp.
//
// Time runs in blocks of five ticks of 1 ms, begun by a byte from the Teensy to the receiver.
// In microseconds from there:
//   0, 1000 ... 4000   every joint reads its sensor, many times within 250 of each
//   2500               the receiver sends a beacon with the number of the block
//   4350 to 5350       the joints send their five readings, one after the other
//   5450 to 6450       the same once more on another channel, already in the next block
#include <Arduino.h>
#include <SPI.h>

#include "joint_radio.hpp"

// ---- change this for every board --------------------------------------------------------------
constexpr int RECEIVER = -1;
constexpr int ROLE = RECEIVER;   // RECEIVER, or the joint: 0 at the cart, 1 between links 1 and 2, up to 4
// ------------------------------------------------------------------------------------------------

constexpr int JOINTS = 5;
constexpr uint8_t PIN_SELECT = 7;       // sensor: CS here, SCK on D8, MISO on D9, MOSI on D10
constexpr uint8_t PIN_CALIBRATE = 1;    // sensor: CAL_EN
constexpr uint8_t CHANNEL_A = 78, CHANNEL_B = 4, CHANNEL_BEACON = 80;  // MHz above 2400, clear of most Wi-Fi
constexpr uint32_t BLOCK_US = 5000, BEACON_US = 2500, SEND_US = 4350, AGAIN_US = 5450, SLOT_US = 200;
constexpr int32_t AVERAGE_US = 250;     // before and after a tick
constexpr uint32_t RAMP_US = 45;        // the radio needs this before it can send
constexpr uint32_t ADDRESS_US = 24;     // from the start of a packet to the end of its address

struct Beacon { uint8_t mark[2]; uint8_t block; uint8_t spare; };

// ---- time and radio: registers of the nRF52840 --------------------------------------------------

uint8_t packet[rig::kBatchBytes];

uint32_t now_us() {
  NRF_TIMER3->TASKS_CAPTURE[0] = 1;
  return NRF_TIMER3->CC[0];
}

void radio_begin() {
  NRF_CLOCK->EVENTS_HFCLKSTARTED = 0;
  NRF_CLOCK->TASKS_HFCLKSTART = 1;
  while (NRF_CLOCK->EVENTS_HFCLKSTARTED == 0) {}
  NRF_TIMER3->MODE = 0;
  NRF_TIMER3->BITMODE = 3;    // 32 bit
  NRF_TIMER3->PRESCALER = 4;  // 1 MHz
  NRF_TIMER3->TASKS_START = 1;
  // The moment a packet's address arrives or leaves is caught without any program delay.
  NRF_PPI->CH[0].EEP = uint32_t(uintptr_t(&NRF_RADIO->EVENTS_ADDRESS));
  NRF_PPI->CH[0].TEP = uint32_t(uintptr_t(&NRF_TIMER3->TASKS_CAPTURE[1]));
  NRF_PPI->CHENSET = 1;
  NRF_RADIO->POWER = 1;
  NRF_RADIO->MODE = 1;        // 2 Mbit/s
  NRF_RADIO->MODECNF0 = 1;    // fast ramp-up
  NRF_RADIO->TXPOWER = 8;     // dBm
  NRF_RADIO->BASE0 = 0x52494731;
  NRF_RADIO->PREFIX0 = 0x5A;
  NRF_RADIO->TXADDRESS = 0;
  NRF_RADIO->RXADDRESSES = 1;
  NRF_RADIO->CRCCNF = 2;
  NRF_RADIO->CRCPOLY = 0x11021;
  NRF_RADIO->CRCINIT = 0xFFFF;
  NRF_RADIO->PCNF0 = 0;
  NRF_RADIO->PACKETPTR = uint32_t(uintptr_t(packet));
}

void radio_off() {
  NRF_RADIO->SHORTS = 0;
  NRF_RADIO->EVENTS_DISABLED = 0;
  NRF_RADIO->TASKS_DISABLE = 1;
  while (NRF_RADIO->EVENTS_DISABLED == 0) {}
}

void radio_start(bool send, uint8_t channel, uint8_t length) {
  radio_off();
  NRF_RADIO->FREQUENCY = channel;
  NRF_RADIO->PCNF1 = uint32_t(length) | uint32_t(length) << 8 | 4u << 16 | 1u << 25;  // fixed length, 4 + 1 address bytes, whitened
  NRF_RADIO->DATAWHITEIV = channel;
  NRF_RADIO->EVENTS_END = 0;
  NRF_RADIO->SHORTS = 1;  // start as soon as it is ready
  if (send) NRF_RADIO->TASKS_TXEN = 1;
  else NRF_RADIO->TASKS_RXEN = 1;
}

bool radio_received() {  // and listens on for the next packet if one came
  if (NRF_RADIO->EVENTS_END == 0) return false;
  NRF_RADIO->EVENTS_END = 0;
  return NRF_RADIO->CRCSTATUS == 1;
}

bool reached(uint32_t time) { return int32_t(now_us() - time) >= 0; }

// ---- the receiver ---------------------------------------------------------------------------------

void run_receiver() {
  static uint32_t begun = 0;
  static uint8_t block = 0;
  static int stage = 5;  // nothing yet
  while (Serial1.available() > 0) {
    block = uint8_t(Serial1.read());
    begun = now_us();
    stage = 0;  // the second round of the previous block is still to come
  }
  const uint32_t start = begun;
  // The second round of the last block, then the beacon, then the first round of this one.
  if (stage == 0 && reached(start + 380)) {  // the first round of the last block ends 350 after the byte
    radio_start(false, CHANNEL_B, rig::kBatchBytes);
    stage = 1;
  } else if (stage == 1 && reached(start + BEACON_US - RAMP_US)) {
    const Beacon beacon{{0xB1, 0x0C}, block, 0};
    memcpy(packet, &beacon, sizeof(beacon));
    radio_start(true, CHANNEL_BEACON, sizeof(beacon));
    stage = 2;
  } else if (stage == 2 && NRF_RADIO->EVENTS_END != 0) {
    radio_start(false, CHANNEL_A, rig::kBatchBytes);
    stage = 3;
  }
  const bool receiving = stage != 2 && stage != 5;
  if (receiving && radio_received()) {
    uint8_t copy[rig::kBatchBytes];
    memcpy(copy, packet, sizeof(copy));
    NRF_RADIO->TASKS_START = 1;
    rig::Batch batch;
    if (rig::unpack(copy, batch)) Serial1.write(copy, sizeof(copy));
  } else if (receiving && NRF_RADIO->EVENTS_CRCERROR != 0) {
    NRF_RADIO->EVENTS_CRCERROR = 0;
    NRF_RADIO->TASKS_START = 1;
  }
}

// ---- a joint --------------------------------------------------------------------------------------

uint32_t read_sensor() {
  uint8_t bytes[6] = {0xA0, 0x03, 0, 0, 0, 0};
  SPI.beginTransaction(SPISettings(8000000, MSBFIRST, SPI_MODE3));
  digitalWrite(PIN_SELECT, LOW);
  for (uint8_t& byte : bytes) byte = SPI.transfer(byte);
  digitalWrite(PIN_SELECT, HIGH);
  SPI.endTransaction();
  return rig::mt6835_angle(bytes + 2);
}

// Send "c" over USB while a drill turns the shaft steadily at 400 to 800 turns per minute.  The
// sensor then measures its own errors and stores the correction.
void calibrate() {
  digitalWrite(PIN_CALIBRATE, HIGH);
  Serial.println("Calibrating: keep the shaft turning steadily for 20 seconds.");
  delay(20000);
  Serial.println("Stop the drill, wait 10 seconds, then switch the power off and on.");
  delay(10000);
  digitalWrite(PIN_CALIBRATE, LOW);
}

void run_joint() {
  static bool locked = false;
  static uint32_t begun = 0;       // start of the current block, by this board's clock
  static float correction = 0.0f;  // microseconds that this clock gains per block
  static float fraction = 0.0f;
  static uint8_t block = 0;
  static int silent = 0;

  if (Serial.available() > 0 && Serial.read() == 'c') calibrate();
  if (!locked) {
    radio_start(false, CHANNEL_BEACON, sizeof(Beacon));
    const uint32_t since = now_us();
    while (!reached(since + 20000)) {
      if (!radio_received()) continue;
      if (packet[0] != 0xB1 || packet[1] != 0x0C) break;
      begun = NRF_TIMER3->CC[1] - ADDRESS_US - BEACON_US + BLOCK_US;
      block = uint8_t(packet[2] + 1);
      locked = true;
      silent = 0;
      break;
    }
    return;
  }

  rig::Batch batch;
  batch.link = uint8_t(ROLE);
  batch.block = block;
  static uint8_t last[rig::kBatchBytes];
  static bool have_last = false;
  bool repeated = !have_last, listening = false;
  const uint32_t again = begun + AGAIN_US - BLOCK_US + uint32_t(ROLE) * SLOT_US;
  for (int tick = 0; tick < rig::kBatch; ++tick) {
    const uint32_t middle = begun + uint32_t(tick) * 1000;
    rig::Average average;
    while (!reached(middle + AVERAGE_US)) {
      if (!repeated && reached(again - RAMP_US)) {  // the second round of the last block
        memcpy(packet, last, sizeof(packet));
        radio_start(true, CHANNEL_B, rig::kBatchBytes);
        repeated = true;
      }
      if (tick == 2 && !listening && reached(begun + 1600)) {  // after the last joint's second try
        radio_start(false, CHANNEL_BEACON, sizeof(Beacon));
        listening = true;
      }
      if (!reached(middle - AVERAGE_US)) continue;
      const uint32_t before = now_us();
      const uint32_t angle = read_sensor();
      const uint32_t after = now_us();
      average.add(angle, 0.5f * float(int32_t(before - middle) + int32_t(after - middle)));
    }
    batch.angle[tick] = average.finish();
    if (tick == 2) {  // the beacon comes between ticks 2 and 3
      while (listening && !reached(begun + BEACON_US + 150)) {
        if (!radio_received() || packet[0] != 0xB1 || packet[1] != 0x0C || packet[2] != block) continue;
        // Follow the receiver's clock slowly, so that its small jumps average out.
        const float error = float(int32_t(NRF_TIMER3->CC[1] - ADDRESS_US - BEACON_US - begun));
        correction += 0.01f * error;
        fraction += 0.12f * error;
        silent = 0;
        listening = false;
      }
      if (listening && ++silent > 20) locked = false;
    }
  }

  rig::pack(batch, last);
  have_last = locked;
  while (!reached(begun + SEND_US + uint32_t(ROLE) * SLOT_US - RAMP_US)) {}
  memcpy(packet, last, sizeof(packet));
  radio_start(true, CHANNEL_A, rig::kBatchBytes);

  fraction += correction;
  const int32_t whole = int32_t(fraction);
  fraction -= float(whole);
  begun += BLOCK_US + uint32_t(whole);
  ++block;
}

void setup() {
  Serial.begin(115200);
  radio_begin();
  if (ROLE == RECEIVER) {
    Serial1.begin(1000000);
    return;
  }
  pinMode(PIN_SELECT, OUTPUT);
  digitalWrite(PIN_SELECT, HIGH);
  pinMode(PIN_CALIBRATE, OUTPUT);
  digitalWrite(PIN_CALIBRATE, LOW);
  SPI.begin();
}

void loop() {
  if (ROLE == RECEIVER) run_receiver();
  else run_joint();
}

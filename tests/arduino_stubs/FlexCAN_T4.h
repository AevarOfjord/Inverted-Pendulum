#pragma once
#include <stdint.h>
struct CAN_message_t {
  uint32_t id = 0;
  uint8_t len = 8;
  uint8_t buf[8] = {0};
};
enum CAN_DEV_TABLE { CAN1 };
enum FLEXCAN_RXQUEUE_TABLE { RX_SIZE_256 = 256 };
enum FLEXCAN_TXQUEUE_TABLE { TX_SIZE_16 = 16 };
template <CAN_DEV_TABLE bus, FLEXCAN_RXQUEUE_TABLE rx, FLEXCAN_TXQUEUE_TABLE tx>
struct FlexCAN_T4 {
  void begin();
  void setBaudRate(uint32_t rate);
  int read(CAN_message_t& message);
  int write(const CAN_message_t& message);
};

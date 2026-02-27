# RefereeRxCallback

> 裁判系统数据接收回调函数

#函数 #裁判系统 #通信

---

## 函数原型

```c
void RefereeRxCallback(uint8_t *buff);
```

---

## 参数说明

| 参数 | 类型 | 说明 |
|------|------|------|
| `buff` | `uint8_t*` | 接收数据缓冲区指针 |

---

## 功能描述

解析裁判系统UART接收到的数据，更新`referee_info_t`结构体中的各项数据。

---

## 调用时机

在UART接收完成中断或DMA完成中断中调用：

```c
void USART_IRQHandler(void) {
    if (/* 接收完成 */) {
        RefereeRxCallback(rx_buffer);
    }
}
```

---

## 解析的数据类型

| 命令码 | 数据 | 更新位置 |
|--------|------|----------|
| 0x0001 | 比赛状态 | `GameState` |
| 0x0002 | 比赛结果 | `GameResult` |
| 0x0003 | 机器人血量 | `GameRobotHP` |
| 0x0201 | 机器人状态 | `GameRobotState` |
| 0x0202 | 功率热量 | `PowerHeatData` |
| 0x0207 | 射击数据 | `ShootData` |
| 0x0301 | 机器人间通信 | `ReceiveData` |

---

## 数据流

```
裁判系统 ──UART──> DMA接收缓冲 ──> RefereeRxCallback()
                                        │
                                        ▼
                                  帧头校验(CRC8)
                                        │
                                        ▼
                                  数据校验(CRC16)
                                        │
                                        ▼
                                  命令码分发
                                        │
              ┌─────────────────────────┼─────────────────────────┐
              ▼                         ▼                         ▼
         GameRobotState           PowerHeatData              ShootData
              │                         │                         │
              └─────────────────────────┼─────────────────────────┘
                                        ▼
                                  referee_info_t
```

---

## 使用示例

```c
#include "rm_referee.h"

// DMA接收完成回调
void HAL_UART_RxCpltCallback(UART_HandleTypeDef *huart) {
    if (huart->Instance == REFEREE_UART) {
        RefereeRxCallback(referee_rx_buffer);

        // 重新启动DMA接收
        HAL_UART_Receive_DMA(huart, referee_rx_buffer, REFEREE_RX_BUF_LEN);
    }
}

// 检查裁判系统在线
extern referee_info_t *referee_info;

uint8_t Is_Referee_Online(void) {
    return referee_info->init_flag;
}
```

---

## 相关链接

- [[rm_referee]] - 裁判系统模块
- [[RefereeInit]] - 裁判系统初始化
- [[RefereeSend]] - 发送函数
- [[referee_info_t]] - 裁判系统数据
- [[referee_protocol]] - 裁判系统协议
- [[HOME]] - 返回主页

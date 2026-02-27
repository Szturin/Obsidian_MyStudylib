# RefereeSend

> 裁判系统数据发送函数

#函数 #裁判系统 #通信

---

## 函数原型

```c
void RefereeSend(uint8_t *send, uint16_t tx_len);
```

---

## 参数说明

| 参数 | 类型 | 说明 |
|------|------|------|
| `send` | `uint8_t*` | 发送数据缓冲区指针 |
| `tx_len` | `uint16_t` | 发送数据长度 |

---

## 功能描述

通过UART向裁判系统发送数据，用于：
- 机器人间通信
- 客户端UI绘制
- 自定义数据发送

---

## 发送流程

```
应用层数据 ──> 组帧(帧头+CRC) ──> RefereeSend() ──> UART DMA发送
```

---

## 使用示例

```c
#include "rm_referee.h"

// 发送UI图形数据（内部使用）
void Send_UI_Data(uint8_t *data, uint16_t len) {
    RefereeSend(data, len);
}

// 通常不直接调用，而是通过UI函数间接调用
// UIGraphRefresh() 和 UICharRefresh() 内部调用 RefereeSend()

// 自定义通信示例
void Send_Custom_Data(uint16_t target_id, uint8_t *data, uint16_t len) {
    uint8_t tx_buf[128];
    uint16_t tx_len = 0;

    // 构建帧头
    tx_buf[tx_len++] = 0xA5;  // SOF
    // ... 添加帧头数据

    // 添加用户数据
    memcpy(&tx_buf[tx_len], data, len);
    tx_len += len;

    // 添加CRC
    Append_CRC16_Check_Sum(tx_buf, tx_len);

    // 发送
    RefereeSend(tx_buf, tx_len);
}
```

---

## 发送频率限制

| 数据类型 | 最大频率 |
|----------|----------|
| 机器人间通信 | 10Hz |
| 客户端UI | 10Hz |
| 小地图 | 1Hz |

---

## 相关链接

- [[rm_referee]] - 裁判系统模块
- [[RefereeInit]] - 裁判系统初始化
- [[RefereeRxCallback]] - 接收回调
- [[UIGraphRefresh]] - UI图形刷新
- [[referee_protocol]] - 裁判系统协议
- [[HOME]] - 返回主页

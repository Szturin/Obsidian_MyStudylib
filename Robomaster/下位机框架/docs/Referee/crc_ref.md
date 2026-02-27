# crc_ref

> 裁判系统CRC校验模块

#模块 #裁判系统 #CRC

---

## 模块概述

`crc_ref.h/c` 提供裁判系统通信协议所需的CRC8和CRC16校验功能。

---

## 文件位置

```
applications/RM_APP/referee/crc_ref.h
applications/RM_APP/referee/crc_ref.c
```

---

## 函数列表

### CRC8函数

| 函数 | 说明 |
|------|------|
| `Get_CRC8_Check_Sum` | 计算CRC8校验值 |
| `Verify_CRC8_Check_Sum` | 验证CRC8校验 |
| `Append_CRC8_Check_Sum` | 追加CRC8到数据末尾 |

### CRC16函数

| 函数 | 说明 |
|------|------|
| `Get_CRC16_Check_Sum` | 计算CRC16校验值 |
| `Verify_CRC16_Check_Sum` | 验证CRC16校验 |
| `Append_CRC16_Check_Sum` | 追加CRC16到数据末尾 |

---

## 函数原型

```c
// CRC8
void Append_CRC8_Check_Sum(uint8_t *pchMessage, uint16_t dwLength);
uint32_t Verify_CRC8_Check_Sum(uint8_t *pchMessage, uint16_t dwLength);
uint8_t Get_CRC8_Check_Sum(uint8_t *pchMessage, uint16_t dwLength, uint8_t ucCRC8);

// CRC16
void Append_CRC16_Check_Sum(uint8_t *pchMessage, uint32_t dwLength);
uint32_t Verify_CRC16_Check_Sum(uint8_t *pchMessage, uint32_t dwLength);
uint16_t Get_CRC16_Check_Sum(uint8_t *pchMessage, uint32_t dwLength, uint16_t wCRC);
```

---

## 裁判系统帧结构

```
┌────────────────────────────────────────────────────────┐
│ SOF │ 数据长度 │ 包序号 │ CRC8 │ 命令码 │ 数据 │ CRC16 │
│ 1B  │    2B    │   1B   │  1B  │   2B   │ N B  │  2B   │
└────────────────────────────────────────────────────────┘
       └────────────────┘
           帧头 (5B)
                        └──────────────────────────────┘
                                    帧数据
```

---

## 使用示例

```c
#include "crc_ref.h"

// 构建发送帧
void Build_Frame(uint8_t *frame, uint8_t *data, uint16_t data_len) {
    uint16_t index = 0;

    // 帧头
    frame[index++] = 0xA5;                    // SOF
    frame[index++] = data_len & 0xFF;         // 长度低位
    frame[index++] = (data_len >> 8) & 0xFF;  // 长度高位
    frame[index++] = 0;                       // 包序号

    // 追加CRC8到帧头
    Append_CRC8_Check_Sum(frame, 5);
    index = 5;

    // 命令码
    frame[index++] = 0x01;  // 命令码低位
    frame[index++] = 0x03;  // 命令码高位

    // 数据
    memcpy(&frame[index], data, data_len);
    index += data_len;

    // 追加CRC16到整帧
    Append_CRC16_Check_Sum(frame, index + 2);
}

// 验证接收帧
uint8_t Verify_Frame(uint8_t *frame, uint16_t len) {
    // 验证帧头CRC8
    if (!Verify_CRC8_Check_Sum(frame, 5)) {
        return FALSE;
    }

    // 验证整帧CRC16
    if (!Verify_CRC16_Check_Sum(frame, len)) {
        return FALSE;
    }

    return TRUE;
}
```

---

## CRC多项式

| 类型 | 多项式 | 初始值 |
|------|--------|--------|
| CRC8 | 0x31 | 0xFF |
| CRC16 | 0x8005 | 0xFFFF |

---

## 相关链接

- [[rm_referee]] - 裁判系统模块
- [[referee_protocol]] - 裁判系统协议
- [[RefereeRxCallback]] - 接收回调函数
- [[RefereeSend]] - 发送函数
- [[裁判系统概览]] - 裁判系统模块列表
- [[HOME]] - 返回主页

# tef_protocol

> TEF通信协议模块

#TASK #协议 #视觉 #通信

---

## 简介

TEF通信协议模块定义了与视觉系统和其他外部设备通信的数据格式，主要用于自动瞄准功能。

---

## 头文件

```c
#include "tef_protocol.h"
```

---

## 数据结构

### DataPacket

通用数据包结构。

```c
typedef struct {
    uint8_t data_type;  // 数据类型
    uint8_t data;       // 数据
} DataPacket;
```

| 成员 | 类型 | 说明 |
|------|------|------|
| `data_type` | `uint8_t` | 数据类型标识 |
| `data` | `uint8_t` | 数据内容 |

---

### AutoAimData

自动瞄准数据结构。

```c
typedef struct {
    uint8_t auto_aim_enabled;  // 自动瞄准启用标志
    float pitch_offset;        // Pitch轴偏移(角度)
    float yaw_offset;          // Yaw轴偏移(角度)
    uint8_t fire_flag;         // 开火标志位
    uint8_t receive_flag;      // 接收标志位
} AutoAimData;
```

| 成员 | 类型 | 说明 |
|------|------|------|
| `auto_aim_enabled` | `uint8_t` | 1启用/0关闭 |
| `pitch_offset` | `float` | 俯仰角偏移量 |
| `yaw_offset` | `float` | 偏航角偏移量 |
| `fire_flag` | `uint8_t` | 是否允许开火 |
| `receive_flag` | `uint8_t` | 数据接收有效标志 |

---

## 全局变量

```c
extern AutoAimData AutoAim_device1;  // 自瞄设备1
```

---

## 函数列表

| 函数 | 说明 |
|------|------|
| [[parse_buffer]] | 通用缓冲区解析 |
| [[VisionAim_Parse_data]] | 视觉瞄准数据解析 |
| [[task_parse_buffer]] | 任务缓冲区解析 |

---

## 函数详解

### parse_buffer

解析通用数据缓冲区。

```c
int parse_buffer(uint8_t *buffer, size_t size, DataPacket* data);
```

**参数:**

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `buffer` | `uint8_t*` | 输入 | 数据缓冲区 |
| `size` | `size_t` | 输入 | 缓冲区大小 |
| `data` | `DataPacket*` | 输出 | 解析结果 |

**返回值:** 成功返回0，失败返回错误码

---

### VisionAim_Parse_data

解析视觉自瞄数据。

```c
int VisionAim_Parse_data(const uint8_t *buffer, AutoAimData* aim_data, size_t size);
```

**参数:**

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `buffer` | `uint8_t*` | 输入 | 原始数据缓冲区 |
| `aim_data` | `AutoAimData*` | 输出 | 解析后的瞄准数据 |
| `size` | `size_t` | 输入 | 数据长度 |

**返回值:** 成功返回0，失败返回错误码

---

### task_parse_buffer

任务级缓冲区解析。

```c
int task_parse_buffer(uint8_t *buffer, size_t size, DataPacket* task_data);
```

**参数:**

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `buffer` | `uint8_t*` | 输入 | 数据缓冲区 |
| `size` | `size_t` | 输入 | 缓冲区大小 |
| `task_data` | `DataPacket*` | 输出 | 解析结果 |

**返回值:** 成功返回0，失败返回错误码

---

## 使用示例

```c
#include "tef_protocol.h"

// 自瞄数据处理
void Vision_Process(uint8_t *rx_buffer, size_t len) {
    AutoAimData aim;

    if (VisionAim_Parse_data(rx_buffer, &aim, len) == 0) {
        if (aim.auto_aim_enabled && aim.receive_flag) {
            // 应用瞄准偏移
            Gimbal_SetPitchOffset(aim.pitch_offset);
            Gimbal_SetYawOffset(aim.yaw_offset);

            // 检查开火许可
            if (aim.fire_flag) {
                Shoot_Fire();
            }
        }
    }
}
```

---

## 协议应用

```
视觉上位机 ──串口──> STM32
                      │
                      ▼
              VisionAim_Parse_data()
                      │
                      ▼
                 AutoAimData
                      │
          ┌──────────┴──────────┐
          ▼                     ▼
     云台偏移控制           开火控制
   [[gimbal_task]]      [[shoot_task]]
```

---

## 相关链接

- [[uart_task]] - UART任务
- [[gimbal_task]] - 云台任务
- [[shoot_task]] - 发射任务
- [[TASK层概览]] - TASK层概览
- [[HOME]] - 返回主页

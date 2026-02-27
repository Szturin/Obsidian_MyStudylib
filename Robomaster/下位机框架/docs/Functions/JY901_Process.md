# JY901_Process

> JY901 IMU数据处理

#函数 #IMU #传感器 #APP

---

## 函数原型

```c
void JY901_Process(size_t size);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `size` | `size_t` | 输入 | 接收数据长度 |

---

## 返回值

无

---

## 功能描述

处理JY901 IMU接收到的原始数据，解析出：
1. 加速度数据(Acc)
2. 角速度数据(Gyro)
3. 欧拉角数据(Angle)

---

## 数据帧格式

```
帧头: 0x55
数据类型: 0x51(加速度) / 0x52(角速度) / 0x53(欧拉角)
数据: 8字节
校验: 1字节(和校验)
```

---

## 调用时机

在UART接收完成回调中调用：

```c
void HAL_UARTEx_RxEventCallback(UART_HandleTypeDef *huart, uint16_t Size) {
    if (huart == &huart_imu) {
        JY901_Process(Size);
    }
}
```

---

## 解析流程

```
┌─────────────────────────────────────────┐
│          JY901_Process(size)            │
│                  │                      │
│            遍历接收缓冲区               │
│                  │                      │
│     ┌────────────┼────────────┐        │
│     ▼            ▼            ▼        │
│  0x51         0x52         0x53        │
│  加速度       角速度       欧拉角      │
│     │            │            │        │
│ProcessAccData ProcessGyroData ProcessAngleData
│     │            │            │        │
│     └────────────┴────────────┘        │
│                  │                      │
│            更新全局数据                 │
└─────────────────────────────────────────┘
```

---

## 输出数据

### 加速度
| 数据 | 单位 | 范围 |
|------|------|------|
| ax | g | ±16g |
| ay | g | ±16g |
| az | g | ±16g |

### 角速度
| 数据 | 单位 | 范围 |
|------|------|------|
| wx | °/s | ±2000 |
| wy | °/s | ±2000 |
| wz | °/s | ±2000 |

### 欧拉角
| 数据 | 单位 | 范围 |
|------|------|------|
| Roll | ° | ±180 |
| Pitch | ° | ±90 |
| Yaw | ° | ±180 |

---

## 使用示例

```c
#include "JY901.h"

extern SAngle stcAngle;  // 全局欧拉角数据

void Get_IMU_Data(float *yaw, float *pitch, float *roll) {
    *yaw = stcAngle.Angle[2];
    *pitch = stcAngle.Angle[1];
    *roll = stcAngle.Angle[0];
}
```

---

## 相关链接

- [[JY901]] - JY901模块
- [[JY901_Init]] - IMU初始化
- [[imudata_t]] - IMU数据结构体
- [[HOME]] - 返回主页

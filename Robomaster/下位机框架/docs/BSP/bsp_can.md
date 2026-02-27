# bsp_can

> CAN总线通信模块

#BSP #CAN #通信

---

## 概述

| 属性 | 值 |
|------|------|
| 头文件 | `bsp_can.h` |
| 源文件 | `bsp_can.c` |
| 依赖 | STM32 HAL CAN, RT-Thread |

CAN总线模块封装了STM32的CAN外设，提供设备注册、消息收发等功能。支持回调机制，实现模块化的CAN通信。

---

## 常量定义

```c
#define CAN_MX_REGISTER_CNT 16     // 最大CAN设备注册数量
#define MX_CAN_FILTER_CNT (2 * 14) // 最大过滤器数量
#define DEVICE_CAN_CNT 2           // CAN控制器数量(CAN1/CAN2)
```

---

## 数据结构

### [[CANInstance]]

CAN实例结构体，每个注册到CAN总线的模块都拥有一个实例。

```c
typedef struct _ {
    CAN_HandleTypeDef *can_handle; // CAN句柄
    CAN_TxHeaderTypeDef txconf;    // 发送配置
    uint32_t tx_id;                // 发送ID
    uint32_t tx_mailbox;           // 发送邮箱号
    uint8_t tx_buff[8];            // 发送缓存(最大8字节)
    uint8_t rx_buff[8];            // 接收缓存(最大8字节)
    uint32_t rx_id;                // 接收ID
    uint8_t rx_len;                // 接收数据长度(0-8)
    void (*can_module_callback)(struct _*); // 接收回调函数
    void *id;                      // 所属模块指针
} CANInstance;
```

**成员说明**:

| 成员 | 类型 | 说明 |
|------|------|------|
| `can_handle` | `CAN_HandleTypeDef*` | HAL库CAN句柄，指向hcan1或hcan2 |
| `tx_id` | `uint32_t` | 发送帧ID |
| `rx_id` | `uint32_t` | 接收帧ID(用于过滤器配置) |
| `tx_buff` | `uint8_t[8]` | 发送数据缓存 |
| `rx_buff` | `uint8_t[8]` | 接收数据缓存 |
| `can_module_callback` | 函数指针 | 接收到数据时的回调函数 |
| `id` | `void*` | 父模块指针(如DJIMotorInstance*) |

---

### [[CAN_Init_Config_s]]

CAN初始化配置结构体

```c
typedef struct {
    CAN_HandleTypeDef *can_handle;              // CAN句柄
    uint32_t tx_id;                             // 发送ID
    uint32_t rx_id;                             // 接收ID
    void (*can_module_callback)(CANInstance*);  // 回调函数
    void *id;                                   // 所属模块地址
} CAN_Init_Config_s;
```

---

## API 函数

### [[CANRegister]]

注册一个CAN实例

```c
CANInstance* CANRegister(CAN_Init_Config_s *config);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `config` | `CAN_Init_Config_s*` | 初始化配置指针 |

**返回值**: `CANInstance*` - 注册成功返回实例指针，失败返回NULL

**使用示例**:
```c
// 定义回调函数
void Motor_CAN_Callback(CANInstance *instance) {
    // 处理接收到的数据
    uint8_t *data = instance->rx_buff;
    // ...
}

// 配置并注册
CAN_Init_Config_s config = {
    .can_handle = &hcan1,
    .tx_id = 0x200,
    .rx_id = 0x201,
    .can_module_callback = Motor_CAN_Callback,
    .id = motor_instance
};

CANInstance *can = CANRegister(&config);
```

**注意事项**:
- 必须在使用CAN设备前调用
- 最多注册 `CAN_MX_REGISTER_CNT` 个设备
- tx_id和rx_id不应与其他设备冲突

---

### [[CANSetDLC]]

设置CAN发送帧的数据长度

```c
void CANSetDLC(CANInstance *_instance, uint8_t length);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `_instance` | `CANInstance*` | CAN实例指针 |
| `length` | `uint8_t` | 数据长度(0-8) |

**使用示例**:
```c
CANSetDLC(can_instance, 4); // 设置发送4字节
```

**注意**: 默认长度为8字节

---

### [[CANTransmit]]

发送CAN消息

```c
uint8_t CANTransmit(CANInstance *_instance, float timeout);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `_instance` | `CANInstance*` | CAN实例指针 |
| `timeout` | `float` | 超时时间(ms) |

**返回值**: `uint8_t` - 0成功，其他失败

**使用示例**:
```c
// 填充发送数据
can_instance->tx_buff[0] = 0x01;
can_instance->tx_buff[1] = 0x02;
// ...

// 发送，超时10ms
uint8_t result = CANTransmit(can_instance, 10.0f);
if (result != 0) {
    // 发送失败处理
}
```

**注意事项**:
- 发送前需先填充 `tx_buff`
- 超时时间不应超过调用任务的周期

---

## 使用流程

```mermaid
graph TD
    A[定义回调函数] --> B[创建配置结构体]
    B --> C[调用CANRegister]
    C --> D{注册成功?}
    D -->|是| E[填充tx_buff]
    D -->|否| F[错误处理]
    E --> G[调用CANTransmit]
    G --> H[等待回调]
    H --> I[处理rx_buff]
    I --> E
```

---

## 完整示例

```c
#include "bsp_can.h"

// 全局变量
CANInstance *motor_can;
uint16_t motor_angle;
int16_t motor_speed;

// 回调函数
void Motor_Callback(CANInstance *instance) {
    uint8_t *data = instance->rx_buff;
    motor_angle = (data[0] << 8) | data[1];
    motor_speed = (data[2] << 8) | data[3];
}

// 初始化
void Motor_CAN_Init(void) {
    CAN_Init_Config_s config = {
        .can_handle = &hcan1,
        .tx_id = 0x200,
        .rx_id = 0x201,
        .can_module_callback = Motor_Callback,
        .id = NULL
    };
    motor_can = CANRegister(&config);
}

// 发送控制指令
void Motor_SetCurrent(int16_t current) {
    motor_can->tx_buff[0] = (current >> 8) & 0xFF;
    motor_can->tx_buff[1] = current & 0xFF;
    CANTransmit(motor_can, 5.0f);
}
```

---

## 相关链接

- [[BSP层概览]] - BSP层总览
- [[dji_motor]] - DJI电机(使用CAN通信)
- [[CANInstance]] - CAN实例数据结构
- [[HOME]] - 返回主页

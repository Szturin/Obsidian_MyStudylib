# CAN_Init_Config_s

> CAN实例初始化配置结构体

#数据结构 #CAN #配置

---

## 定义

```c
typedef struct {
    CAN_HandleTypeDef *can_handle;              // CAN句柄
    uint32_t tx_id;                             // 发送ID
    uint32_t rx_id;                             // 接收ID
    void (*can_module_callback)(CANInstance *); // 接收回调函数
    void *id;                                   // 模块地址
} CAN_Init_Config_s;
```

---

## 成员说明

| 成员 | 类型 | 说明 |
|------|------|------|
| `can_handle` | `CAN_HandleTypeDef*` | HAL库CAN句柄(hcan1/hcan2) |
| `tx_id` | `uint32_t` | 发送消息的CAN ID |
| `rx_id` | `uint32_t` | 接收消息的CAN ID(用于过滤) |
| `can_module_callback` | `void(*)(CANInstance*)` | 收到数据时的回调函数 |
| `id` | `void*` | 拥有此CAN实例的模块指针 |

---

## 使用示例

```c
#include "bsp_can.h"

CANInstance *motor_can;

// 接收回调
void Motor_CAN_Callback(CANInstance *can) {
    // 从can->rx_buff解析数据
    int16_t angle = (can->rx_buff[0] << 8) | can->rx_buff[1];
    int16_t speed = (can->rx_buff[2] << 8) | can->rx_buff[3];
    int16_t current = (can->rx_buff[4] << 8) | can->rx_buff[5];
}

void Motor_Init(void) {
    CAN_Init_Config_s config = {
        .can_handle = &hcan1,           // 使用CAN1
        .tx_id = 0x200,                 // 发送ID
        .rx_id = 0x201,                 // 接收ID
        .can_module_callback = Motor_CAN_Callback,
        .id = NULL,                     // 可选
    };

    motor_can = CANRegister(&config);
}
```

---

## DJI电机CAN ID参考

### M3508/M2006电机

| 发送ID | 控制电机 |
|--------|----------|
| 0x200 | ID 1-4 |
| 0x1FF | ID 5-8 |

| 电机ID | 反馈ID |
|--------|--------|
| 1 | 0x201 |
| 2 | 0x202 |
| 3 | 0x203 |
| 4 | 0x204 |
| 5 | 0x205 |
| 6 | 0x206 |
| 7 | 0x207 |
| 8 | 0x208 |

### GM6020电机

| 发送ID | 控制电机 |
|--------|----------|
| 0x1FF | ID 1-4 |
| 0x2FF | ID 5-7 |

| 电机ID | 反馈ID |
|--------|--------|
| 1 | 0x205 |
| 2 | 0x206 |
| 3 | 0x207 |
| 4 | 0x208 |
| 5 | 0x209 |
| 6 | 0x20A |
| 7 | 0x20B |

---

## 相关链接

- [[bsp_can]] - CAN模块
- [[CANRegister]] - 注册函数
- [[CANInstance]] - CAN实例结构体
- [[dji_motor]] - DJI电机驱动
- [[HOME]] - 返回主页

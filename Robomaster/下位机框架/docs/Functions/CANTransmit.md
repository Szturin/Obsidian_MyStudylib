# CANTransmit

> CAN总线数据发送函数

#函数 #CAN #通信

---

## 函数原型

```c
uint8_t CANTransmit(CANInstance *_instance, float timeout);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `_instance` | `CANInstance*` | 输入 | CAN实例指针 |
| `timeout` | `float` | 输入 | 超时时间(ms) |

---

## 返回值

| 值 | 说明 |
|------|------|
| 0 | 发送成功 |
| 非0 | 发送失败 |

---

## 功能描述

通过指定的CAN实例发送数据。发送前需要先将数据写入实例的`tx_buff`缓冲区。

---

## 使用前提

1. 已通过[[CANRegister]]注册CAN实例
2. 已将发送数据写入`tx_buff[0-7]`
3. 如需修改数据长度，先调用[[CANSetDLC]]

---

## 使用示例

```c
#include "bsp_can.h"

CANInstance *motor_can;

void Motor_Send(void) {
    // 填充发送缓冲区
    motor_can->tx_buff[0] = (current >> 8) & 0xFF;
    motor_can->tx_buff[1] = current & 0xFF;
    motor_can->tx_buff[2] = (current >> 8) & 0xFF;
    motor_can->tx_buff[3] = current & 0xFF;
    motor_can->tx_buff[4] = 0;
    motor_can->tx_buff[5] = 0;
    motor_can->tx_buff[6] = 0;
    motor_can->tx_buff[7] = 0;

    // 发送，超时10ms
    uint8_t ret = CANTransmit(motor_can, 10.0f);
    if (ret != 0) {
        LOGERROR("CAN transmit failed!");
    }
}
```

---

## 注意事项

- 超时时间不应超过调用此函数的任务周期，否则会导致任务阻塞
- 默认数据长度为8字节，可通过[[CANSetDLC]]修改
- 发送失败时应有错误处理

---

## 相关链接

- [[bsp_can]] - CAN模块
- [[CANRegister]] - CAN注册函数
- [[CANSetDLC]] - 设置DLC函数
- [[CANInstance]] - CAN实例结构体
- [[HOME]] - 返回主页

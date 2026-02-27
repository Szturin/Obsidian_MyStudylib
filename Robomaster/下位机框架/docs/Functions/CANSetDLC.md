# CANSetDLC

> 设置CAN数据帧长度

#函数 #CAN #配置

---

## 函数原型

```c
void CANSetDLC(CANInstance *_instance, uint8_t length);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `_instance` | `CANInstance*` | 输入 | CAN实例指针 |
| `length` | `uint8_t` | 输入 | 数据长度(0-8) |

---

## 返回值

无

---

## 功能描述

修改CAN发送报文的数据帧长度(DLC)。默认长度为8字节。

---

## 使用示例

```c
#include "bsp_can.h"

CANInstance *sensor_can;

void Sensor_Init(void) {
    // 传感器只需要发送4字节数据
    CANSetDLC(sensor_can, 4);
}

void Sensor_Send(void) {
    sensor_can->tx_buff[0] = data1;
    sensor_can->tx_buff[1] = data2;
    sensor_can->tx_buff[2] = data3;
    sensor_can->tx_buff[3] = data4;

    CANTransmit(sensor_can, 5.0f);
}
```

---

## 注意事项

- 长度最大为8字节
- 修改后对该实例的所有后续发送生效
- 未修改时默认使用8字节

---

## 相关链接

- [[bsp_can]] - CAN模块
- [[CANTransmit]] - CAN发送函数
- [[CANInstance]] - CAN实例结构体
- [[HOME]] - 返回主页

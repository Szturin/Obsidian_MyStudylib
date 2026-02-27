# parse_wbus_data

> WBUS遥控器数据解析

#函数 #遥控器 #协议 #APP

---

## 函数原型

```c
void parse_wbus_data(wbus_rc_info_t *rc_wbus, uint8_t *buff);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `rc_wbus` | `wbus_rc_info_t*` | 输出 | 解析后的遥控器数据 |
| `buff` | `uint8_t*` | 输入 | 原始WBUS数据缓冲区(25字节) |

---

## 返回值

无

---

## 功能描述

解析ET16S遥控器WBUS协议数据，提取：
1. 4个摇杆通道值
2. 8个三档开关状态
3. 2个旋钮值
4. 2个滑块值

---

## WBUS协议格式

| 字节 | 内容 |
|------|------|
| 0 | 帧头 0x0F |
| 1-22 | 通道数据(11bit×16通道) |
| 23 | 标志位 |
| 24 | 帧尾 0x00 |

---

## 通道值范围

| 类型 | 原始值 | 映射值 |
|------|--------|--------|
| 摇杆 | 200~1800 | -660~660 |
| 三档开关 | 200/1000/1800 | 0/1/2 |
| 旋钮 | 200~1800 | -660~660 |
| 滑块 | 200~1800 | -660~660 |

---

## 解析原理

11位通道数据解析示例：
```c
// 通道1: buff[1]的全部8位 + buff[2]的低3位
ch1 = ((buff[1] | (buff[2] << 8)) & 0x07FF);

// 通道2: buff[2]的高5位 + buff[3]的低6位
ch2 = ((buff[2] >> 3 | (buff[3] << 5)) & 0x07FF);
```

---

## 调用时机

在UART接收回调中调用：

```c
void HAL_UARTEx_RxEventCallback(UART_HandleTypeDef *huart, uint16_t Size) {
    if (huart == &huart_rc && Size == WBUS_BUFLEN) {
        parse_wbus_data(&wbus_rc, uart_rx_buffer);
    }
}
```

---

## 使用示例

```c
#include "remoter_uart.h"

wbus_rc_info_t rc;
uint8_t rx_buff[25];

void Process_Remote(void) {
    // 解析WBUS数据
    parse_wbus_data(&rc, rx_buff);

    // 使用解析后的数据
    float vx = rc.ch2 * CHASSIS_VX_RC_SEN;
    float vy = rc.ch1 * CHASSIS_VY_RC_SEN;
    float wz = rc.ch4 * CHASSIS_WZ_RC_SEN;

    // 检查开关状态
    if (rc.SA == 2) {  // 开关A在下位
        // 执行某操作
    }
}
```

---

## 滤波处理

内部使用一阶低通滤波器平滑数据：

```c
void remote_filter(int16_t *data, int16_t new_data, float filter_a) {
    *data = (int16_t)(filter_a * new_data + (1 - filter_a) * (*data));
}
```

---

## 相关链接

- [[remoter_uart]] - 遥控器模块
- [[RemoteInit]] - 遥控器初始化
- [[wbus_rc_info_t]] - 遥控器数据结构体
- [[HOME]] - 返回主页

# USARTSend

> UART发送函数

#函数 #UART #通信 #BSP

---

## 函数原型

```c
void USARTSend(UART_HandleTypeDef *huart, uint8_t *send_buf, uint16_t send_size, USART_TRANSFER_MODE mode);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `huart` | `UART_HandleTypeDef*` | 输入 | UART句柄 |
| `send_buf` | `uint8_t*` | 输入 | 发送数据缓冲区 |
| `send_size` | `uint16_t` | 输入 | 发送数据长度 |
| `mode` | `USART_TRANSFER_MODE` | 输入 | 传输模式 |

---

## 返回值

无

---

## 传输模式

```c
typedef enum {
    USART_TRANSFER_NONE = 0,    // 无传输
    USART_TRANSFER_BLOCKING,    // 阻塞模式
    USART_TRANSFER_IT,          // 中断模式
    USART_TRANSFER_DMA,         // DMA模式
} USART_TRANSFER_MODE;
```

| 模式 | 说明 | 适用场景 |
|------|------|----------|
| `BLOCKING` | 阻塞等待发送完成 | 短数据/调试 |
| `IT` | 中断方式发送 | 中等数据量 |
| `DMA` | DMA方式发送 | 大数据量/高效率 |

---

## 使用示例

```c
#include "bsp_uart.h"

uint8_t tx_data[] = {0x01, 0x02, 0x03, 0x04};

// 阻塞发送
void Send_Blocking(void) {
    USARTSend(&huart1, tx_data, sizeof(tx_data), USART_TRANSFER_BLOCKING);
}

// DMA发送
void Send_DMA(void) {
    USARTSend(&huart1, tx_data, sizeof(tx_data), USART_TRANSFER_DMA);
}

// 发送字符串
void Send_String(char *str) {
    USARTSend(&huart2, (uint8_t*)str, strlen(str), USART_TRANSFER_BLOCKING);
}
```

---

## 注意事项

- DMA模式需要确保发送缓冲区在发送完成前有效
- 阻塞模式会占用CPU时间
- 中断模式需要配置好UART中断

---

## 相关链接

- [[bsp_uart]] - UART模块
- [[my_printf]] - 格式化打印
- [[HOME]] - 返回主页

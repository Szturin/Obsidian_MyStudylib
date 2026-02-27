# bsp_uart

> UART串口通信模块

#BSP #UART #通信 #日志

---

## 概述

| 属性 | 值 |
|------|------|
| 头文件 | `bsp_uart.h` |
| 源文件 | `bsp_uart.c` |
| 依赖 | STM32 HAL UART, RT-Thread |

UART模块提供串口通信和日志输出功能，支持阻塞、中断、DMA三种传输模式。

---

## 枚举类型

### USART_TRANSFER_MODE

串口传输模式枚举

```c
typedef enum {
    USART_TRANSFER_NONE = 0,    // 无传输
    USART_TRANSFER_BLOCKING,    // 阻塞模式
    USART_TRANSFER_IT,          // 中断模式
    USART_TRANSFER_DMA,         // DMA模式
} USART_TRANSFER_MODE;
```

**模式对比**:

| 模式 | 优点 | 缺点 | 适用场景 |
|------|------|------|----------|
| BLOCKING | 简单可靠 | 阻塞CPU | 调试、少量数据 |
| IT | 非阻塞 | 中断开销 | 中等数据量 |
| DMA | 高效、非阻塞 | 配置复杂 | 大量数据、高频通信 |

---

## API 函数

### [[my_printf]]

格式化串口打印

```c
int my_printf(UART_HandleTypeDef *huart, const char *format, ...);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `huart` | `UART_HandleTypeDef*` | UART句柄 |
| `format` | `const char*` | 格式化字符串 |
| `...` | 可变参数 | 格式化参数 |

**返回值**: `int` - 打印的字符数

**使用示例**:
```c
my_printf(&huart2, "Motor speed: %d rpm\r\n", speed);
my_printf(&huart2, "Angle: %.2f deg\r\n", angle);
```

---

### [[USARTSend]]

串口发送数据

```c
void USARTSend(UART_HandleTypeDef *huart,
               uint8_t *send_buf,
               uint16_t send_size,
               USART_TRANSFER_MODE mode);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `huart` | `UART_HandleTypeDef*` | UART句柄 |
| `send_buf` | `uint8_t*` | 发送数据缓存 |
| `send_size` | `uint16_t` | 发送数据长度 |
| `mode` | `USART_TRANSFER_MODE` | 传输模式 |

**使用示例**:
```c
uint8_t data[] = {0x55, 0xAA, 0x01, 0x02};

// 阻塞发送
USARTSend(&huart2, data, sizeof(data), USART_TRANSFER_BLOCKING);

// DMA发送
USARTSend(&huart2, data, sizeof(data), USART_TRANSFER_DMA);
```

---

## 日志宏

系统提供了分级日志宏，默认输出到 `huart2`：

### LOGPRINT

普通打印输出

```c
#define LOGPRINT(format, ...) \
    my_printf(&huart2, "" format "\r\n", ##__VA_ARGS__)
```

### LOGINFO

信息级别日志 `[INFO]`

```c
#define LOGINFO(format, ...) \
    my_printf(&huart2, "[INFO] " format "\r\n", ##__VA_ARGS__)
```

### LOGERROR

错误级别日志 `[ERROR]`

```c
#define LOGERROR(format, ...) \
    my_printf(&huart2, "[ERROR] " format "\r\n", ##__VA_ARGS__)
```

### LOGWARNING

警告级别日志 `[WARNING]`

```c
#define LOGWARNING(format, ...) \
    my_printf(&huart2, "[WARNING] " format "\r\n", ##__VA_ARGS__)
```

---

## 使用示例

### 基础日志输出

```c
#include "bsp_uart.h"

void App_Init(void) {
    LOGINFO("System initializing...");

    if (Motor_Init() != 0) {
        LOGERROR("Motor init failed!");
        return;
    }

    LOGINFO("Motor init success");
}

void App_Loop(void) {
    static uint32_t count = 0;

    if (error_detected) {
        LOGWARNING("Error detected at count %d", count);
    }

    LOGPRINT("Loop count: %d", count++);
}
```

### 串口数据发送

```c
// 发送原始数据
uint8_t frame[] = {0x55, 0xAA, 0x00, 0x01, 0x02, 0x03};
USARTSend(&huart6, frame, sizeof(frame), USART_TRANSFER_DMA);

// 格式化发送
my_printf(&huart6, "CMD:%02X,DATA:%04X\r\n", cmd, data);
```

---

## 串口分配

| 串口 | 用途 | 波特率 | 备注 |
|------|------|--------|------|
| UART1 | 遥控器 | 100000 | WBUS协议 |
| UART2 | 调试 | 115200 | 日志输出 |
| UART3 | 裁判系统 | 115200 | - |
| UART6 | 裁判系统 | 115200 | 备用 |
| UART7 | 视觉 | 115200 | 自瞄数据 |
| UART8 | IMU | 115200 | JY901 |

---

## 相关链接

- [[BSP层概览]] - BSP层总览
- [[uart_task]] - 串口任务
- [[remoter_uart]] - 遥控器通信
- [[JY901]] - IMU通信
- [[HOME]] - 返回主页

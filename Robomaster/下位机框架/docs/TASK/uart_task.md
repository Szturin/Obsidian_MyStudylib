# uart_task

> UART任务模块

#TASK #UART #DMA #通信

---

## 简介

UART任务模块负责管理所有UART外设的DMA接收缓冲区，并提供串口数据处理的统一入口。

---

## 头文件

```c
#include "uart_task.h"
```

---

## 宏定义

| 宏 | 值 | 说明 |
|------|------|------|
| `BUFFER_SIZE` | 256 | 标准缓冲区大小 |
| `BUFFER_SIZE_SMALL` | 64 | 小型缓冲区大小 |
| `BUFFER_SIZE_LARGE` | 512 | 大型缓冲区大小 |
| `WBUS_BUFLEN` | 25 | WBUS协议缓冲区长度 |

---

## DMA缓冲区

| 缓冲区 | 大小 | 用途 |
|--------|------|------|
| `uart1_rx_dma_buffer` | 25 | WBUS遥控器数据 |
| `uart2_rx_dma_buffer` | 256 | 通用数据 |
| `uart3_rx_dma_buffer` | RE_RX_BUFFER_SIZE | 裁判系统数据 |
| `uart6_rx_dma_buffer` | RE_RX_BUFFER_SIZE | 裁判系统备用 |
| `uart7_rx_dma_buffer` | 256 | 通用数据 |
| `uart8_rx_dma_buffer` | 64 | 小型数据包 |

---

## 函数列表

| 函数 | 说明 |
|------|------|
| [[UartTask]] | UART主任务函数 |
| [[uart_ringbuffer_init]] | 初始化串口环形缓冲区 |
| [[AutoAim_DeviceInit]] | 初始化自瞄设备 |

---

## 函数详解

### UartTask

UART数据处理主任务，在RT-Thread中周期运行。

```c
void UartTask(void);
```

**功能:**
- 处理各UART通道接收到的数据
- 分发数据到对应的解析模块

---

### uart_ringbuffer_init

初始化所有UART相关的环形缓冲区。

```c
void uart_ringbuffer_init(void);
```

**功能:**
- 创建环形缓冲区实例
- 分配缓冲区内存
- 应在系统初始化时调用

---

### AutoAim_DeviceInit

初始化自动瞄准设备。

```c
AutoAimData* AutoAim_DeviceInit(void);
```

**返回值:** [[AutoAimData]] 结构体指针

---

## 数据流

```
硬件UART ──DMA──> DMA缓冲区 ──> UartTask ──> 各解析模块
                                   │
                    ┌──────────────┼──────────────┐
                    ▼              ▼              ▼
              遥控器解析      裁判系统解析    视觉通信解析
            [[parse_wbus_data]] [[RefereeRx]]  [[VisionAim_Parse_data]]
```

---

## 使用示例

```c
#include "uart_task.h"

void System_Init(void) {
    // 初始化环形缓冲区
    uart_ringbuffer_init();

    // 初始化自瞄设备
    AutoAimData *aim = AutoAim_DeviceInit();
}

// RT-Thread线程入口
void uart_thread_entry(void *param) {
    while (1) {
        UartTask();
        rt_thread_mdelay(1);
    }
}
```

---

## 相关链接

- [[tef_protocol]] - TEF通信协议
- [[remoter_uart]] - 遥控器解析
- [[rm_referee]] - 裁判系统
- [[bsp_uart]] - UART底层驱动
- [[TASK层概览]] - TASK层概览
- [[HOME]] - 返回主页

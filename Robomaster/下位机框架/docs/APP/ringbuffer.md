# ringbuffer

> 环形缓冲区模块

#APP #数据结构 #缓冲区

---

## 概述

| 属性 | 值 |
|------|------|
| 头文件 | `ringbuffer.h` |
| 源文件 | `ringbuffer.c` |
| 位置 | `RM_APP/ringbuffer/` |

环形缓冲区是一种先进先出(FIFO)的数据结构，常用于串口接收、数据缓存等场景。

---

## 数据结构

### [[ringbuffer_t]]

环形缓冲区结构

```c
typedef struct {
    uint32_t w;                       // 写指针
    uint32_t r;                       // 读指针
    uint8_t buffer[RINGBUFFER_SIZE];  // 数据缓存
    uint32_t itemCount;               // 数据计数
} ringbuffer_t;
```

---

## 常量定义

```c
#define RINGBUFFER_SIZE 256  // 缓冲区大小
```

---

## API 函数

### [[ringbuffer_init]]

初始化环形缓冲区

```c
void ringbuffer_init(ringbuffer_t *rb);
```

**示例**:
```c
ringbuffer_t rx_buffer;
ringbuffer_init(&rx_buffer);
```

---

### [[ringbuffer_is_full]]

检查缓冲区是否满

```c
uint8_t ringbuffer_is_full(ringbuffer_t *rb);
```

**返回值**: `uint8_t` - 1=满，0=未满

---

### [[ringbuffer_is_empty]]

检查缓冲区是否空

```c
uint8_t ringbuffer_is_empty(ringbuffer_t *rb);
```

**返回值**: `uint8_t` - 1=空，0=非空

---

### [[ringbuffer_write]]

写入数据到缓冲区

```c
int8_t ringbuffer_write(ringbuffer_t *rb, uint8_t *data, uint32_t num);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `rb` | `ringbuffer_t*` | 缓冲区指针 |
| `data` | `uint8_t*` | 数据指针 |
| `num` | `uint32_t` | 数据长度 |

**返回值**: `int8_t` - 0成功，-1失败

---

### [[ringbuffer_read]]

从缓冲区读取数据

```c
int8_t ringbuffer_read(ringbuffer_t *rb, uint8_t *data, uint32_t num);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `rb` | `ringbuffer_t*` | 缓冲区指针 |
| `data` | `uint8_t*` | 接收缓存 |
| `num` | `uint32_t` | 读取长度 |

**返回值**: `int8_t` - 0成功，-1失败

---

## 使用示例

```c
#include "ringbuffer.h"

ringbuffer_t uart_rx_buffer;

void UART_Init(void) {
    ringbuffer_init(&uart_rx_buffer);
}

// 中断中写入
void UART_RX_IRQ(uint8_t data) {
    ringbuffer_write(&uart_rx_buffer, &data, 1);
}

// 任务中读取
void Data_Process_Task(void) {
    uint8_t data;
    while (!ringbuffer_is_empty(&uart_rx_buffer)) {
        ringbuffer_read(&uart_rx_buffer, &data, 1);
        Process_Byte(data);
    }
}
```

---

## 相关链接

- [[APP层概览]] - APP层总览
- [[uart_task]] - 串口任务
- [[HOME]] - 返回主页

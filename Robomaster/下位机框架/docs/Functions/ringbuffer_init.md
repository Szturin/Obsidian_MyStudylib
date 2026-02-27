# ringbuffer_init

> 初始化环形缓冲区

#函数 #数据结构 #ringbuffer

---

## 函数原型

```c
void ringbuffer_init(ringbuffer_t *rb);
```

---

## 参数说明

| 参数 | 类型 | 说明 |
|------|------|------|
| `rb` | `ringbuffer_t*` | 环形缓冲区指针 |

---

## 功能描述

初始化环形缓冲区，将读写指针归零，清空缓冲区内容。

---

## ringbuffer_t 结构

```c
#define RINGBUFFER_SIZE (256)

typedef struct {
    uint32_t w;                      // 写指针
    uint32_t r;                      // 读指针
    uint8_t buffer[RINGBUFFER_SIZE]; // 数据缓冲区
    uint32_t itemCount;              // 当前数据量
} ringbuffer_t;
```

---

## 使用示例

```c
#include "ringbuffer.h"

// 声明缓冲区
static ringbuffer_t uart_rx_buffer;

// 初始化
void UART_Buffer_Init(void) {
    ringbuffer_init(&uart_rx_buffer);
}

// 在中断中写入数据
void UART_IRQHandler(void) {
    uint8_t data = UART->DR;
    ringbuffer_write(&uart_rx_buffer, &data, 1);
}

// 在任务中读取数据
void UART_Process_Task(void) {
    uint8_t data;
    while (ringbuffer_read(&uart_rx_buffer, &data, 1) == 0) {
        // 处理数据
        Process_Byte(data);
    }
}
```

---

## 环形缓冲区原理

```
      写指针(w)
         ↓
  ┌──┬──┬──┬──┬──┬──┬──┬──┐
  │  │  │D3│D4│D5│  │  │  │
  └──┴──┴──┴──┴──┴──┴──┴──┘
            ↑
         读指针(r)

写入时: w = (w + 1) % SIZE
读取时: r = (r + 1) % SIZE
```

---

## 相关链接

- [[ringbuffer]] - 环形缓冲区模块
- [[ringbuffer_write]] - 写入数据
- [[ringbuffer_read]] - 读取数据
- [[ringbuffer_t]] - 环形缓冲区结构体
- [[HOME]] - 返回主页

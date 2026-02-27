# ringbuffer_t

> 环形缓冲区数据结构

#数据结构 #缓冲区 #通信

---

## 定义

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

## 成员说明

| 成员 | 类型 | 说明 |
|------|------|------|
| `w` | `uint32_t` | 写指针位置 |
| `r` | `uint32_t` | 读指针位置 |
| `buffer` | `uint8_t[256]` | 数据存储区 |
| `itemCount` | `uint32_t` | 缓冲区中数据量 |

---

## 工作原理

```
写入操作:
                    w
                    ↓
  ┌──┬──┬──┬──┬──┬──┬──┬──┐
  │  │D1│D2│D3│  │  │  │  │
  └──┴──┴──┴──┴──┴──┴──┴──┘
      ↑
      r

环绕写入:
  ┌──┬──┬──┬──┬──┬──┬──┬──┐
  │D6│  │  │D3│D4│D5│  │  │
  └──┴──┴──┴──┴──┴──┴──┴──┘
      ↑           ↑
      w           r
```

---

## 状态判断

```c
// 缓冲区空
uint8_t is_empty = (rb->itemCount == 0);

// 缓冲区满
uint8_t is_full = (rb->itemCount >= RINGBUFFER_SIZE);

// 可用空间
uint32_t available = RINGBUFFER_SIZE - rb->itemCount;
```

---

## 使用场景

### 1. UART接收缓冲
```c
static ringbuffer_t uart_rx_buffer;

void UART_Init(void) {
    ringbuffer_init(&uart_rx_buffer);
}

void UART_IRQHandler(void) {
    uint8_t byte = UART->DR;
    ringbuffer_write(&uart_rx_buffer, &byte, 1);
}
```

### 2. 生产者-消费者模式
```c
// 生产者(中断)
void Producer_ISR(uint8_t *data, uint32_t len) {
    ringbuffer_write(&buffer, data, len);
}

// 消费者(任务)
void Consumer_Task(void) {
    uint8_t data[64];
    if (ringbuffer_read(&buffer, data, 64) == 0) {
        Process_Data(data, 64);
    }
}
```

### 3. 协议帧缓冲
```c
static ringbuffer_t frame_buffer;

void Frame_Receive(uint8_t *frame, uint16_t len) {
    // 缓冲帧数据
    ringbuffer_write(&frame_buffer, frame, len);
}

void Frame_Parse_Task(void) {
    if (frame_buffer.itemCount >= MIN_FRAME_LEN) {
        uint8_t frame[MAX_FRAME_LEN];
        ringbuffer_read(&frame_buffer, frame, frame_len);
        Parse_Frame(frame);
    }
}
```

---

## 线程安全注意

默认实现非线程安全，多任务环境需加锁：

```c
void Safe_Write(ringbuffer_t *rb, uint8_t *data, uint32_t len) {
    rt_enter_critical();
    ringbuffer_write(rb, data, len);
    rt_exit_critical();
}
```

---

## 相关链接

- [[ringbuffer]] - 环形缓冲区模块
- [[ringbuffer_init]] - 初始化函数
- [[ringbuffer_write]] - 写入函数
- [[ringbuffer_read]] - 读取函数
- [[HOME]] - 返回主页

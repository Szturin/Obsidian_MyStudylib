# ringbuffer_write

> 向环形缓冲区写入数据

#函数 #数据结构 #ringbuffer

---

## 函数原型

```c
int8_t ringbuffer_write(ringbuffer_t *rb, uint8_t *data, uint32_t num);
```

---

## 参数说明

| 参数 | 类型 | 说明 |
|------|------|------|
| `rb` | `ringbuffer_t*` | 环形缓冲区指针 |
| `data` | `uint8_t*` | 要写入的数据指针 |
| `num` | `uint32_t` | 写入数据长度 |

---

## 返回值

| 值 | 说明 |
|----|------|
| 0 | 写入成功 |
| -1 | 写入失败(缓冲区满或空间不足) |

---

## 使用示例

```c
#include "ringbuffer.h"

static ringbuffer_t tx_buffer;

// 写入单字节
void Write_Byte(uint8_t byte) {
    ringbuffer_write(&tx_buffer, &byte, 1);
}

// 写入数据块
void Write_Data(uint8_t *data, uint32_t len) {
    if (ringbuffer_write(&tx_buffer, data, len) != 0) {
        // 缓冲区满，处理溢出
        Handle_Buffer_Full();
    }
}

// UART DMA发送回调中使用
void UART_TxComplete_Callback(void) {
    uint8_t tx_data[64];
    int8_t ret = ringbuffer_read(&tx_buffer, tx_data, 64);
    if (ret == 0) {
        HAL_UART_Transmit_DMA(&huart1, tx_data, 64);
    }
}

// 在中断中安全写入
void CAN_RxCallback(uint8_t *data) {
    // 将CAN数据写入缓冲区供任务处理
    ringbuffer_write(&can_rx_buffer, data, 8);
}
```

---

## 写入流程

```
写入前:
  ┌──┬──┬──┬──┬──┬──┬──┬──┐
  │D1│D2│  │  │  │  │  │  │
  └──┴──┴──┴──┴──┴──┴──┴──┘
        ↑
        w

写入 [D3, D4, D5] 后:
  ┌──┬──┬──┬──┬──┬──┬──┬──┐
  │D1│D2│D3│D4│D5│  │  │  │
  └──┴──┴──┴──┴──┴──┴──┴──┘
                    ↑
                    w
```

---

## 相关链接

- [[ringbuffer]] - 环形缓冲区模块
- [[ringbuffer_init]] - 初始化
- [[ringbuffer_read]] - 读取数据
- [[ringbuffer_t]] - 环形缓冲区结构体
- [[HOME]] - 返回主页

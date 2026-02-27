# ringbuffer_read

> 从环形缓冲区读取数据

#函数 #数据结构 #ringbuffer

---

## 函数原型

```c
int8_t ringbuffer_read(ringbuffer_t *rb, uint8_t *data, uint32_t num);
```

---

## 参数说明

| 参数 | 类型 | 说明 |
|------|------|------|
| `rb` | `ringbuffer_t*` | 环形缓冲区指针 |
| `data` | `uint8_t*` | 读取数据存放位置 |
| `num` | `uint32_t` | 请求读取的长度 |

---

## 返回值

| 值 | 说明 |
|----|------|
| 0 | 读取成功 |
| -1 | 读取失败(数据不足) |

---

## 使用示例

```c
#include "ringbuffer.h"

static ringbuffer_t rx_buffer;

// 读取单字节
int8_t Read_Byte(uint8_t *byte) {
    return ringbuffer_read(&rx_buffer, byte, 1);
}

// 尝试读取完整帧
int8_t Read_Frame(uint8_t *frame, uint32_t frame_len) {
    if (rx_buffer.itemCount >= frame_len) {
        return ringbuffer_read(&rx_buffer, frame, frame_len);
    }
    return -1;  // 数据不足
}

// 协议解析任务
void Protocol_Parse_Task(void) {
    uint8_t header[4];

    while (1) {
        // 等待足够数据
        if (rx_buffer.itemCount >= 4) {
            // 读取帧头
            if (ringbuffer_read(&rx_buffer, header, 4) == 0) {
                uint16_t data_len = (header[2] << 8) | header[3];
                uint8_t payload[256];

                // 读取有效载荷
                if (ringbuffer_read(&rx_buffer, payload, data_len) == 0) {
                    Process_Packet(header, payload, data_len);
                }
            }
        }
        rt_thread_mdelay(1);
    }
}

// 辅助函数检查数据量
uint32_t Get_Available_Data(ringbuffer_t *rb) {
    return rb->itemCount;
}
```

---

## 读取流程

```
读取前:
  ┌──┬──┬──┬──┬──┬──┬──┬──┐
  │D1│D2│D3│D4│D5│  │  │  │
  └──┴──┴──┴──┴──┴──┴──┴──┘
   ↑
   r

读取3字节后:
  ┌──┬──┬──┬──┬──┬──┬──┬──┐
  │  │  │  │D4│D5│  │  │  │
  └──┴──┴──┴──┴──┴──┴──┴──┘
               ↑
               r

读取的数据: [D1, D2, D3]
```

---

## 相关链接

- [[ringbuffer]] - 环形缓冲区模块
- [[ringbuffer_init]] - 初始化
- [[ringbuffer_write]] - 写入数据
- [[ringbuffer_t]] - 环形缓冲区结构体
- [[HOME]] - 返回主页

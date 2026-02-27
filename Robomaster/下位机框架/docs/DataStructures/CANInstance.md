# CANInstance

> CAN实例数据结构

#数据结构 #CAN

---

## 定义

```c
typedef struct _ {
    CAN_HandleTypeDef *can_handle; // CAN句柄
    CAN_TxHeaderTypeDef txconf;    // 发送配置
    uint32_t tx_id;                // 发送ID
    uint32_t tx_mailbox;           // 发送邮箱号
    uint8_t tx_buff[8];            // 发送缓存
    uint8_t rx_buff[8];            // 接收缓存
    uint32_t rx_id;                // 接收ID
    uint8_t rx_len;                // 接收长度
    void (*can_module_callback)(struct _*); // 回调函数
    void *id;                      // 所属模块指针
} CANInstance;
```

---

## 成员说明

| 成员 | 类型 | 说明 |
|------|------|------|
| `can_handle` | `CAN_HandleTypeDef*` | HAL库CAN外设句柄 |
| `txconf` | `CAN_TxHeaderTypeDef` | CAN发送帧配置 |
| `tx_id` | `uint32_t` | 发送帧ID |
| `tx_mailbox` | `uint32_t` | 发送使用的邮箱编号 |
| `tx_buff` | `uint8_t[8]` | 发送数据缓存(最大8字节) |
| `rx_buff` | `uint8_t[8]` | 接收数据缓存(最大8字节) |
| `rx_id` | `uint32_t` | 接收帧ID(用于过滤器) |
| `rx_len` | `uint8_t` | 实际接收数据长度 |
| `can_module_callback` | 函数指针 | 接收数据回调 |
| `id` | `void*` | 父模块指针，用于回调中识别 |

---

## 使用方式

### 发送数据

```c
CANInstance *can;

// 填充发送数据
can->tx_buff[0] = 0x01;
can->tx_buff[1] = 0x02;

// 发送
CANTransmit(can, 10.0f);
```

### 接收处理

```c
void CAN_Callback(CANInstance *instance) {
    // 接收的数据在 rx_buff 中
    uint8_t data0 = instance->rx_buff[0];
    uint8_t data1 = instance->rx_buff[1];

    // 通过 id 识别所属模块
    MyModule *module = (MyModule *)instance->id;
}
```

---

## 相关链接

- [[bsp_can]] - CAN模块
- [[CANRegister]] - 注册函数
- [[CANTransmit]] - 发送函数
- [[HOME]] - 返回主页

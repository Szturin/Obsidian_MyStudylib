# CANRegister

> 注册CAN设备实例

#函数 #CAN #BSP

---

## 函数原型

```c
CANInstance* CANRegister(CAN_Init_Config_s *config);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `config` | `CAN_Init_Config_s*` | 输入 | 初始化配置结构体指针 |

### 配置结构体

```c
typedef struct {
    CAN_HandleTypeDef *can_handle;  // CAN句柄(&hcan1或&hcan2)
    uint32_t tx_id;                 // 发送ID
    uint32_t rx_id;                 // 接收ID
    void (*can_module_callback)(CANInstance*); // 回调函数
    void *id;                       // 所属模块指针
} CAN_Init_Config_s;
```

---

## 返回值

| 类型 | 说明 |
|------|------|
| `CANInstance*` | 成功返回CAN实例指针，失败返回NULL |

---

## 功能描述

1. 分配CAN实例内存
2. 配置发送/接收ID
3. 注册接收过滤器
4. 绑定回调函数
5. 返回实例指针

---

## 使用示例

```c
#include "bsp_can.h"

CANInstance *motor_can;

// 回调函数
void Motor_RX_Callback(CANInstance *instance) {
    uint8_t *data = instance->rx_buff;
    // 解析数据...
}

// 初始化
void Motor_Init(void) {
    CAN_Init_Config_s config = {
        .can_handle = &hcan1,
        .tx_id = 0x200,
        .rx_id = 0x201,
        .can_module_callback = Motor_RX_Callback,
        .id = NULL,
    };

    motor_can = CANRegister(&config);

    if (motor_can == NULL) {
        // 注册失败
        LOGERROR("CAN register failed!");
    }
}
```

---

## 注意事项

- 最多注册16个CAN设备
- tx_id/rx_id不应与其他设备冲突
- 必须在使用CAN前调用

---

## 相关链接

- [[bsp_can]] - CAN模块
- [[CANInstance]] - CAN实例结构
- [[CANTransmit]] - 发送函数
- [[HOME]] - 返回主页

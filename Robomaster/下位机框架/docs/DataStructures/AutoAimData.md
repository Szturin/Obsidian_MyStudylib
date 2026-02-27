# AutoAimData

> 自动瞄准数据结构体

#数据结构 #视觉 #自动瞄准

---

## 定义

```c
typedef struct {
    uint8_t auto_aim_enabled;  // 自动瞄准启用标志
    float pitch_offset;        // Pitch轴偏移(角度)
    float yaw_offset;          // Yaw轴偏移(角度)
    uint8_t fire_flag;         // 开火标志位
    uint8_t receive_flag;      // 接收标志位
} AutoAimData;
```

---

## 成员说明

| 成员 | 类型 | 范围 | 说明 |
|------|------|------|------|
| `auto_aim_enabled` | `uint8_t` | 0/1 | 自动瞄准功能开关 |
| `pitch_offset` | `float` | -90~90 | 俯仰角偏移量(度) |
| `yaw_offset` | `float` | -180~180 | 偏航角偏移量(度) |
| `fire_flag` | `uint8_t` | 0/1 | 允许开火标志 |
| `receive_flag` | `uint8_t` | 0/1 | 数据有效标志 |

---

## 全局变量

```c
extern AutoAimData AutoAim_device1;
```

---

## 数据流向

```
视觉上位机 ──UART──> 接收缓冲区 ──> VisionAim_Parse_data()
                                          │
                                          ▼
                                    AutoAimData
                                          │
                    ┌─────────────────────┴─────────────────────┐
                    ▼                                           ▼
             云台控制                                      发射控制
       pitch_offset/yaw_offset                          fire_flag
```

---

## 使用示例

```c
#include "tef_protocol.h"

void Vision_Control_Loop(void) {
    AutoAimData *aim = &AutoAim_device1;

    // 检查数据有效性
    if (!aim->receive_flag) {
        return;
    }

    // 检查自瞄使能
    if (aim->auto_aim_enabled) {
        // 应用云台偏移
        Gimbal_AddPitchAngle(aim->pitch_offset);
        Gimbal_AddYawAngle(aim->yaw_offset);

        // 检查开火条件
        if (aim->fire_flag) {
            Shoot_Fire();
        }
    }

    // 清除接收标志(等待新数据)
    aim->receive_flag = 0;
}

// 在串口接收中断中
void UART_Rx_Handler(uint8_t *data, uint16_t len) {
    VisionAim_Parse_data(data, &AutoAim_device1, len);
}
```

---

## 典型应用

### 云台跟踪

```c
// 目标在视野右上方
aim->pitch_offset = -5.0f;  // 需要抬头5度
aim->yaw_offset = 10.0f;    // 需要右转10度
aim->auto_aim_enabled = 1;
aim->fire_flag = 0;         // 未对准，不允许开火
aim->receive_flag = 1;
```

### 目标锁定

```c
// 目标已对准
aim->pitch_offset = 0.2f;   // 微小偏差
aim->yaw_offset = -0.1f;
aim->auto_aim_enabled = 1;
aim->fire_flag = 1;         // 可以开火
aim->receive_flag = 1;
```

---

## 注意事项

- `receive_flag` 应在处理后清零
- 偏移量单位为角度，非弧度
- 需要检查 `auto_aim_enabled` 才应用偏移

---

## 相关链接

- [[tef_protocol]] - TEF通信协议
- [[VisionAim_Parse_data]] - 数据解析函数
- [[gimbal_task]] - 云台任务
- [[shoot_task]] - 发射任务
- [[HOME]] - 返回主页

# ext_power_heat_data_t

> 裁判系统功率热量数据结构

#数据结构 #裁判系统 #功率

---

## 定义

```c
typedef struct {
    uint16_t reserved[2];               // 保留
    float reserved_float;               // 保留
    uint16_t buffer_energy;             // 缓冲能量(J)
    uint16_t shooter_17mm_1_barrel_heat; // 17mm 1号枪口热量
    uint16_t shooter_17mm_2_barrel_heat; // 17mm 2号枪口热量
    uint16_t shooter_42mm_barrel_heat;   // 42mm枪口热量
} ext_power_heat_data_t;
```

---

## 成员说明

| 成员 | 类型 | 单位 | 说明 |
|------|------|------|------|
| `buffer_energy` | `uint16_t` | J | 底盘缓冲能量(60J上限) |
| `shooter_17mm_1_barrel_heat` | `uint16_t` | - | 17mm 1号枪口当前热量 |
| `shooter_17mm_2_barrel_heat` | `uint16_t` | - | 17mm 2号枪口当前热量 |
| `shooter_42mm_barrel_heat` | `uint16_t` | - | 42mm枪口当前热量 |

---

## 命令码

- **CMD_ID**: `0x0202`
- **数据长度**: 16字节
- **发送频率**: 50Hz

---

## 使用示例

```c
#include "rm_referee.h"

extern referee_info_t referee_info;

// 获取缓冲能量用于底盘功率控制
float Get_Chassis_Buffer(void) {
    return (float)referee_info.PowerHeatData.buffer_energy;
}

// 获取17mm枪口热量用于射速控制
uint16_t Get_Shooter_Heat(void) {
    return referee_info.PowerHeatData.shooter_17mm_1_barrel_heat;
}

// 热量控制逻辑
void Heat_Control(void) {
    ext_power_heat_data_t *heat = &referee_info.PowerHeatData;
    ext_game_robot_state_t *state = &referee_info.RobotState;

    // 计算剩余热量
    int16_t heat_remain = state->shooter_barrel_heat_limit -
                          heat->shooter_17mm_1_barrel_heat;

    // 热量不足时停止射击
    if (heat_remain < 20) {
        Shoot_Stop();
    }
}

// 功率控制逻辑
void Power_Control(void) {
    ext_power_heat_data_t *power = &referee_info.PowerHeatData;

    // 缓冲能量低时降低功率
    if (power->buffer_energy < 30) {
        Chassis_LimitPower(0.7f);  // 限制70%功率
    } else if (power->buffer_energy < 20) {
        Chassis_LimitPower(0.5f);  // 限制50%功率
    } else {
        Chassis_LimitPower(1.0f);  // 全功率
    }
}
```

---

## 缓冲能量说明

- 最大值: 60J
- 当功率超限时消耗缓冲能量
- 缓冲能量耗尽会扣血
- 应实时监控并限制功率

---

## 热量管理

```
热量增加: 每发子弹增加固定热量
热量冷却: 按冷却速率持续降低
热量上限: 超过上限会扣血

shooter_barrel_heat_limit (上限)
        │
        │  ┌──────┐
        │  │警戒区│ → 减缓射击
        │  └──────┘
        │  ┌──────┐
        │  │安全区│ → 正常射击
        │  └──────┘
        0
```

---

## 相关链接

- [[referee_protocol]] - 裁判系统协议
- [[rm_referee]] - 裁判系统模块
- [[ext_game_robot_state_t]] - 机器人状态
- [[shoot_task]] - 发射任务
- [[chassis_task]] - 底盘任务
- [[HOME]] - 返回主页

# ext_game_robot_state_t

> 裁判系统机器人状态数据结构

#数据结构 #裁判系统 #状态

---

## 定义

```c
typedef struct {
    uint8_t robot_id;                           // 机器人ID
    uint8_t robot_level;                        // 机器人等级
    uint16_t current_HP;                        // 当前血量
    uint16_t maximum_HP;                        // 最大血量
    uint16_t shooter_barrel_cooling_value;      // 枪口冷却速率
    uint16_t shooter_barrel_heat_limit;         // 枪口热量上限
    uint16_t chassis_power_limit;               // 底盘功率上限
    uint8_t power_management_gimbal_output : 1;  // 云台输出允许
    uint8_t power_management_chassis_output : 1; // 底盘输出允许
    uint8_t power_management_shooter_output : 1; // 发射输出允许
} ext_game_robot_state_t;
```

---

## 成员说明

| 成员 | 类型 | 单位 | 说明 |
|------|------|------|------|
| `robot_id` | `uint8_t` | - | 机器人ID(见Robot_ID_e) |
| `robot_level` | `uint8_t` | - | 等级(1-3) |
| `current_HP` | `uint16_t` | - | 当前血量 |
| `maximum_HP` | `uint16_t` | - | 血量上限 |
| `shooter_barrel_cooling_value` | `uint16_t` | /s | 每秒冷却热量 |
| `shooter_barrel_heat_limit` | `uint16_t` | - | 热量上限 |
| `chassis_power_limit` | `uint16_t` | W | 功率上限 |
| `power_management_*_output` | 位域 | - | 输出许可(0禁用/1允许) |

---

## 命令码

- **CMD_ID**: `0x0201`
- **数据长度**: 13字节
- **发送频率**: 10Hz

---

## 机器人ID对照

| ID | 红方 | ID | 蓝方 |
|------|------|------|------|
| 1 | 英雄 | 101 | 英雄 |
| 2 | 工程 | 102 | 工程 |
| 3 | 步兵1 | 103 | 步兵1 |
| 4 | 步兵2 | 104 | 步兵2 |
| 5 | 步兵3 | 105 | 步兵3 |
| 6 | 空中 | 106 | 空中 |
| 7 | 哨兵 | 107 | 哨兵 |

---

## 使用示例

```c
#include "rm_referee.h"

extern referee_info_t referee_info;

// 获取机器人ID
uint8_t Get_Robot_ID(void) {
    return referee_info.RobotState.robot_id;
}

// 判断队伍颜色
uint8_t Is_Red_Team(void) {
    return referee_info.RobotState.robot_id < 100;
}

// 获取功率限制
uint16_t Get_Power_Limit(void) {
    return referee_info.RobotState.chassis_power_limit;
}

// 获取热量限制
uint16_t Get_Heat_Limit(void) {
    return referee_info.RobotState.shooter_barrel_heat_limit;
}

// 检查输出许可
void Check_Output_Enable(void) {
    ext_game_robot_state_t *state = &referee_info.RobotState;

    if (!state->power_management_chassis_output) {
        Chassis_Disable();
    }

    if (!state->power_management_gimbal_output) {
        Gimbal_Disable();
    }

    if (!state->power_management_shooter_output) {
        Shoot_Disable();
    }
}

// 血量监控
void HP_Monitor(void) {
    ext_game_robot_state_t *state = &referee_info.RobotState;

    float hp_percent = (float)state->current_HP / state->maximum_HP;

    if (hp_percent < 0.2f) {
        // 血量过低警报
        Buzzer_Alarm();
    }
}
```

---

## 等级效果参考

| 等级 | 血量上限 | 功率上限 | 热量上限 |
|------|----------|----------|----------|
| 1 | 基础值 | 基础值 | 基础值 |
| 2 | +50 | +20W | +50 |
| 3 | +100 | +40W | +100 |

*具体数值以当年规则为准*

---

## 相关链接

- [[referee_protocol]] - 裁判系统协议
- [[rm_referee]] - 裁判系统模块
- [[ext_power_heat_data_t]] - 功率热量数据
- [[chassis_task]] - 底盘任务
- [[shoot_task]] - 发射任务
- [[HOME]] - 返回主页

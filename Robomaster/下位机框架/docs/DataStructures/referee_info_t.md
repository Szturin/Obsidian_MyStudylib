# referee_info_t

> 裁判系统数据结构体

#数据结构 #裁判系统 #通信

---

## 定义

```c
typedef struct {
    referee_id_t referee_id;                       // 机器人ID信息
    xFrameHeader FrameHeader;                      // 帧头信息
    uint16_t CmdID;                                // 命令码

    ext_game_state_t GameState;                    // 0x0001 比赛状态
    ext_game_result_t GameResult;                  // 0x0002 比赛结果
    ext_game_robot_HP_t GameRobotHP;               // 0x0003 机器人血量
    ext_event_data_t EventData;                    // 0x0101 场地事件
    ext_supply_projectile_action_t SupplyProjectileAction; // 0x0102 补给站
    ext_game_robot_state_t GameRobotState;         // 0x0201 机器人状态
    ext_power_heat_data_t PowerHeatData;           // 0x0202 功率热量
    ext_game_robot_pos_t GameRobotPos;             // 0x0203 机器人位置
    ext_buff_musk_t BuffMusk;                      // 0x0204 增益数据
    aerial_robot_energy_t AerialRobotEnergy;       // 0x0205 空中能量
    ext_robot_hurt_t RobotHurt;                    // 0x0206 伤害状态
    ext_shoot_data_t ShootData;                    // 0x0207 射击数据

    Communicate_ReceiveData_t ReceiveData;         // 0x0301 交互数据
    ext_robot_command_t RobotCommand;              // 0x0304 图传键鼠

    uint8_t init_flag;                             // 初始化标志
} referee_info_t;
```

---

## 核心成员说明

### referee_id_t - 机器人ID
```c
typedef struct {
    uint8_t Robot_Color;         // 颜色(0红/1蓝)
    uint16_t Robot_ID;           // 机器人ID
    uint16_t Cilent_ID;          // 客户端ID
    uint16_t Receiver_Robot_ID;  // 通信接收者ID
} referee_id_t;
```

### 常用数据

| 成员 | 命令码 | 频率 | 用途 |
|------|--------|------|------|
| `GameRobotState` | 0x0201 | 10Hz | 血量、等级、功率限制 |
| `PowerHeatData` | 0x0202 | 50Hz | 实时热量、缓冲能量 |
| `ShootData` | 0x0207 | 触发 | 射速、射频 |

---

## 使用示例

```c
#include "rm_referee.h"

extern referee_info_t *referee_info;

// 获取机器人ID
uint8_t Get_Robot_ID(void) {
    return referee_info->referee_id.Robot_ID;
}

// 判断队伍颜色
uint8_t Is_Red_Team(void) {
    return referee_info->referee_id.Robot_Color == 0;
}

// 获取当前血量
uint16_t Get_Current_HP(void) {
    return referee_info->GameRobotState.current_HP;
}

// 获取功率限制
uint16_t Get_Power_Limit(void) {
    return referee_info->GameRobotState.chassis_power_limit;
}

// 获取枪口热量
uint16_t Get_Shooter_Heat(void) {
    return referee_info->PowerHeatData.shooter_17mm_1_barrel_heat;
}

// 获取热量上限
uint16_t Get_Heat_Limit(void) {
    return referee_info->GameRobotState.shooter_barrel_heat_limit;
}

// 获取缓冲能量
uint16_t Get_Buffer_Energy(void) {
    return referee_info->PowerHeatData.buffer_energy;
}

// 检查数据有效
uint8_t Is_Referee_Online(void) {
    return referee_info->init_flag;
}
```

---

## 数据流

```
裁判系统串口 ──DMA──> 接收缓冲区 ──> RefereeRxCallback()
                                          │
                                          ▼
                                   referee_info_t
                                          │
              ┌───────────────────────────┼───────────────────────────┐
              ▼                           ▼                           ▼
         底盘功率控制               发射热量控制               UI绘制
        [[chassis_task]]          [[shoot_task]]          [[referee_task]]
```

---

## 相关链接

- [[rm_referee]] - 裁判系统模块
- [[RefereeInit]] - 裁判系统初始化
- [[referee_protocol]] - 通信协议
- [[ext_game_robot_state_t]] - 机器人状态
- [[ext_power_heat_data_t]] - 功率热量
- [[HOME]] - 返回主页

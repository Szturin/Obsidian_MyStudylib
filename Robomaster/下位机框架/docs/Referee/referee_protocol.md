# referee_protocol

> 裁判系统通信协议

#协议 #裁判系统 #通信

---

## 简介

定义了RoboMaster裁判系统的完整通信协议，包括帧格式、命令码、数据结构等。

---

## 头文件

```c
#include "referee_protocol.h"
```

---

## 协议常量

| 宏 | 值 | 说明 |
|------|------|------|
| `REFEREE_SOF` | 0xA5 | 起始字节 |
| `Robot_Red` | 0 | 红方标识 |
| `Robot_Blue` | 1 | 蓝方标识 |
| `Communicate_Data_LEN` | 5 | 自定义交互数据长度 |

---

## 帧格式

### 帧结构

```
┌────────┬────────┬────────┬────────┐
│ 帧头   │ 命令码 │ 数据段 │ 帧尾   │
│ 5字节  │ 2字节  │ n字节  │ 2字节  │
└────────┴────────┴────────┴────────┘
```

### 帧头结构 (xFrameHeader)

```c
typedef struct {
    uint8_t SOF;           // 起始字节 0xA5
    uint16_t DataLength;   // 数据长度
    uint8_t Seq;           // 包序号
    uint8_t CRC8;          // CRC8校验
} xFrameHeader;
```

---

## 命令码 (CmdID_e)

### 比赛状态类

| 命令码 | 值 | 说明 | 数据长度 |
|--------|------|------|----------|
| `ID_game_state` | 0x0001 | 比赛状态 | 11 |
| `ID_game_result` | 0x0002 | 比赛结果 | 1 |
| `ID_game_robot_survivors` | 0x0003 | 机器人血量 | 32 |

### 场地事件类

| 命令码 | 值 | 说明 | 数据长度 |
|--------|------|------|----------|
| `ID_event_data` | 0x0101 | 场地事件 | 4 |
| `ID_supply_projectile_action` | 0x0102 | 补给站动作 | 4 |

### 机器人状态类

| 命令码 | 值 | 说明 | 数据长度 |
|--------|------|------|----------|
| `ID_game_robot_state` | 0x0201 | 机器人状态 | 13 |
| `ID_power_heat_data` | 0x0202 | 功率热量 | 16 |
| `ID_game_robot_pos` | 0x0203 | 机器人位置 | 16 |
| `ID_buff_musk` | 0x0204 | 增益数据 | 6 |
| `ID_robot_hurt` | 0x0206 | 伤害状态 | 1 |
| `ID_shoot_data` | 0x0207 | 射击数据 | 7 |

### 交互类

| 命令码 | 值 | 说明 |
|--------|------|------|
| `ID_student_interactive` | 0x0301 | 机器人间交互 |
| `ID_robot_control_command` | 0x0304 | 图传键鼠控制 |

---

## 核心数据结构

### ext_game_robot_state_t - 机器人状态

```c
typedef struct {
    uint8_t robot_id;                    // 机器人ID
    uint8_t robot_level;                 // 等级
    uint16_t current_HP;                 // 当前血量
    uint16_t maximum_HP;                 // 最大血量
    uint16_t shooter_barrel_cooling_value;  // 枪口冷却值
    uint16_t shooter_barrel_heat_limit;     // 枪口热量上限
    uint16_t chassis_power_limit;           // 底盘功率限制
    uint8_t power_management_gimbal_output : 1;   // 云台输出
    uint8_t power_management_chassis_output : 1;  // 底盘输出
    uint8_t power_management_shooter_output : 1;  // 发射输出
} ext_game_robot_state_t;
```

### ext_power_heat_data_t - 功率热量

```c
typedef struct {
    uint16_t reserved[2];
    float reserved_float;
    uint16_t buffer_energy;              // 缓冲能量
    uint16_t shooter_17mm_1_barrel_heat; // 17mm 1号枪口热量
    uint16_t shooter_17mm_2_barrel_heat; // 17mm 2号枪口热量
    uint16_t shooter_42mm_barrel_heat;   // 42mm枪口热量
} ext_power_heat_data_t;
```

### ext_shoot_data_t - 射击数据

```c
typedef struct {
    uint8_t bullet_type;   // 弹丸类型
    uint8_t shooter_id;    // 发射机构ID
    uint8_t bullet_freq;   // 弹丸射频
    float bullet_speed;    // 弹丸射速
} ext_shoot_data_t;
```

---

## 机器人ID (Robot_ID_e)

### 红方

| ID | 值 | 说明 |
|----|------|------|
| `RobotID_RHero` | 1 | 红方英雄 |
| `RobotID_REngineer` | 2 | 红方工程 |
| `RobotID_RStandard1` | 3 | 红方步兵1 |
| `RobotID_RStandard2` | 4 | 红方步兵2 |
| `RobotID_RStandard3` | 5 | 红方步兵3 |
| `RobotID_RAerial` | 6 | 红方空中 |
| `RobotID_RSentry` | 7 | 红方哨兵 |
| `RobotID_RRadar` | 9 | 红方雷达 |

### 蓝方

| ID | 值 | 说明 |
|----|------|------|
| `RobotID_BHero` | 101 | 蓝方英雄 |
| `RobotID_BEngineer` | 102 | 蓝方工程 |
| `RobotID_BStandard1` | 103 | 蓝方步兵1 |
| `RobotID_BStandard2` | 104 | 蓝方步兵2 |
| `RobotID_BStandard3` | 105 | 蓝方步兵3 |
| `RobotID_BAerial` | 106 | 蓝方空中 |
| `RobotID_BSentry` | 107 | 蓝方哨兵 |
| `RobotID_BRadar` | 109 | 蓝方雷达 |

---

## UI交互数据

### Graph_Data_t - 图形数据

```c
typedef struct {
    uint8_t graphic_name[3];     // 图形名称
    uint32_t operate_tpye : 3;   // 操作类型
    uint32_t graphic_tpye : 3;   // 图形类型
    uint32_t layer : 4;          // 图层
    uint32_t color : 4;          // 颜色
    uint32_t start_angle : 9;    // 起始角度
    uint32_t end_angle : 9;      // 终止角度
    uint32_t width : 10;         // 线宽
    uint32_t start_x : 11;       // 起点X
    uint32_t start_y : 11;       // 起点Y
    uint32_t radius : 10;        // 半径
    uint32_t end_x : 11;         // 终点X
    uint32_t end_y : 11;         // 终点Y
} Graph_Data_t;
```

### 图形类型 (UI_Graph_Type_e)

| 类型 | 值 | 说明 |
|------|------|------|
| `UI_Graph_Line` | 0 | 直线 |
| `UI_Graph_Rectangle` | 1 | 矩形 |
| `UI_Graph_Circle` | 2 | 整圆 |
| `UI_Graph_Ellipse` | 3 | 椭圆 |
| `UI_Graph_Arc` | 4 | 圆弧 |
| `UI_Graph_Float` | 5 | 浮点数 |
| `UI_Graph_Int` | 6 | 整数 |
| `UI_Graph_Char` | 7 | 字符 |

### 颜色 (UI_Graph_Color_e)

| 颜色 | 值 | 说明 |
|------|------|------|
| `UI_Color_Main` | 0 | 红蓝主色 |
| `UI_Color_Yellow` | 1 | 黄色 |
| `UI_Color_Green` | 2 | 绿色 |
| `UI_Color_Orange` | 3 | 橙色 |
| `UI_Color_Purplish_red` | 4 | 紫红色 |
| `UI_Color_Pink` | 5 | 粉色 |
| `UI_Color_Cyan` | 6 | 青色 |
| `UI_Color_Black` | 7 | 黑色 |
| `UI_Color_White` | 8 | 白色 |

---

## 相关链接

- [[rm_referee]] - 裁判系统主模块
- [[referee_UI]] - UI绘制模块
- [[referee_task]] - 裁判系统任务
- [[裁判系统概览]] - 裁判系统概览
- [[HOME]] - 返回主页

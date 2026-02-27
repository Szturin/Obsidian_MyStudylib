# rm_referee

> 裁判系统核心模块

#裁判系统 #UART #协议

---

## 概述

| 属性 | 值 |
|------|------|
| 头文件 | `rm_referee.h` |
| 源文件 | `rm_referee.c` |
| 位置 | `RM_APP/referee/` |
| 通信 | UART (115200 bps) |

裁判系统核心模块负责与裁判系统主控的通信，解析接收数据并提供发送接口。

---

## 常量定义

```c
#define REFEREE_SOF 0xA5           // 帧头标识
#define Robot_Red 0                // 红方
#define Robot_Blue 1               // 蓝方
#define RE_RX_BUFFER_SIZE 255      // 接收缓冲区大小
#define Communicate_Data_LEN 5     // 自定义数据长度
```

---

## 数据结构

### [[referee_id_t]]

裁判系统ID信息

```c
typedef struct {
    uint8_t Robot_Color;        // 机器人颜色(红0/蓝1)
    uint16_t Robot_ID;          // 本机器人ID
    uint16_t Cilent_ID;         // 客户端ID
    uint16_t Receiver_Robot_ID; // 接收方机器人ID
} referee_id_t;
```

**机器人ID对照**:

| ID | 红方 | 蓝方 |
|----|------|------|
| 1 | 英雄 | 英雄 |
| 2 | 工程 | 工程 |
| 3-5 | 步兵 | 步兵 |
| 6 | 无人机 | 无人机 |
| 7 | 哨兵 | 哨兵 |

---

### [[referee_info_t]]

裁判系统完整数据

```c
typedef struct {
    referee_id_t referee_id;           // ID信息

    xFrameHeader FrameHeader;          // 帧头
    uint16_t CmdID;                    // 命令码

    // 接收数据
    ext_game_state_t GameState;        // 0x0001 比赛状态
    ext_game_result_t GameResult;      // 0x0002 比赛结果
    ext_game_robot_HP_t GameRobotHP;   // 0x0003 血量数据
    ext_event_data_t EventData;        // 0x0101 场地事件
    ext_supply_projectile_action_t SupplyProjectileAction; // 0x0102 补给站
    ext_game_robot_state_t GameRobotState; // 0x0201 机器人状态
    ext_power_heat_data_t PowerHeatData;   // 0x0202 功率热量
    ext_game_robot_pos_t GameRobotPos;     // 0x0203 位置
    ext_buff_musk_t BuffMusk;              // 0x0204 增益
    aerial_robot_energy_t AerialRobotEnergy; // 0x0205 无人机能量
    ext_robot_hurt_t RobotHurt;            // 0x0206 伤害
    ext_shoot_data_t ShootData;            // 0x0207 射击数据

    Communicate_ReceiveData_t ReceiveData; // 0x0301 交互数据
    ext_robot_command_t RobotCommand;      // 0x0304 键鼠控制

    uint8_t init_flag;                 // 初始化标志
} referee_info_t;
```

---

## 常用数据结构

### 功率热量数据

```c
typedef struct {
    uint16_t reserved[2];
    float reserved_float;
    uint16_t buffer_energy;              // 缓冲能量(J)
    uint16_t shooter_17mm_1_barrel_heat; // 17mm枪口1热量
    uint16_t shooter_17mm_2_barrel_heat; // 17mm枪口2热量
    uint16_t shooter_42mm_barrel_heat;   // 42mm枪口热量
} ext_power_heat_data_t;
```

### 机器人状态数据

```c
typedef struct {
    uint8_t robot_id;                          // 机器人ID
    uint8_t robot_level;                       // 等级
    uint16_t current_HP;                       // 当前HP
    uint16_t maximum_HP;                       // 最大HP
    uint16_t shooter_barrel_cooling_value;     // 冷却值
    uint16_t shooter_barrel_heat_limit;        // 热量上限
    uint16_t chassis_power_limit;              // 功率上限
    uint8_t power_management_gimbal_output:1;  // 云台输出
    uint8_t power_management_chassis_output:1; // 底盘输出
    uint8_t power_management_shooter_output:1; // 发射输出
} ext_game_robot_state_t;
```

---

## API 函数

### [[RefereeInit]]

初始化裁判系统

```c
referee_info_t* RefereeInit(void);
```

**返回值**: `referee_info_t*` - 裁判系统数据指针

---

### [[RefereeSend]]

发送数据到裁判系统

```c
void RefereeSend(uint8_t *send, uint16_t tx_len);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `send` | `uint8_t*` | 发送数据 |
| `tx_len` | `uint16_t` | 数据长度 |

---

### [[RefereeRxCallback]]

接收回调函数

```c
void RefereeRxCallback(uint8_t *buff);
```

---

### [[RefereeUART_Init]]

初始化裁判系统串口

```c
void RefereeUART_Init(void);
```

---

## 使用示例

### 初始化

```c
referee_info_t *referee;

void Referee_Init(void) {
    referee = RefereeInit();
    RefereeUART_Init();
}
```

### 读取数据

```c
void Control_Task(void) {
    // 获取功率限制
    uint16_t power_limit = referee->GameRobotState.chassis_power_limit;

    // 获取热量
    uint16_t heat = referee->PowerHeatData.shooter_17mm_1_barrel_heat;
    uint16_t heat_limit = referee->GameRobotState.shooter_barrel_heat_limit;

    // 获取缓冲能量
    uint16_t buffer = referee->PowerHeatData.buffer_energy;

    // 热量控制
    if (heat > heat_limit - 20) {
        // 禁止射击
    }

    // 功率控制
    Chassis_Power_Limit(power_limit, buffer);
}
```

---

## 相关链接

- [[裁判系统概览]] - 裁判系统总览
- [[referee_UI]] - UI绘制
- [[referee_protocol]] - 协议定义
- [[HOME]] - 返回主页

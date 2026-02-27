# RefereeInit

> 裁判系统初始化

#函数 #裁判系统 #通信 #APP

---

## 函数原型

```c
referee_info_t *RefereeInit(void);
```

---

## 参数

无

---

## 返回值

| 类型 | 说明 |
|------|------|
| `referee_info_t*` | 裁判系统数据结构体指针 |

---

## 功能描述

初始化裁判系统通信，包括：
1. 配置UART参数
2. 启动DMA接收
3. 注册守护实例
4. 返回数据指针

---

## 通信配置

| 参数 | 值 |
|------|------|
| 波特率 | 115200 |
| 数据位 | 8 |
| 停止位 | 1 |
| 校验 | 无 |
| 缓冲区 | 255字节 |

---

## 调用时机

在系统初始化阶段调用：

```c
void System_Init(void) {
    // 初始化裁判系统
    referee_info_t *ref = RefereeInit();

    if (ref != NULL) {
        LOGINFO("Referee system initialized");
    }
}
```

---

## 返回数据结构

`referee_info_t` 包含所有裁判系统数据：

| 成员 | 命令码 | 说明 |
|------|--------|------|
| `GameState` | 0x0001 | 比赛状态 |
| `GameResult` | 0x0002 | 比赛结果 |
| `GameRobotHP` | 0x0003 | 机器人血量 |
| `EventData` | 0x0101 | 场地事件 |
| `GameRobotState` | 0x0201 | 机器人状态 |
| `PowerHeatData` | 0x0202 | 功率热量 |
| `ShootData` | 0x0207 | 射击数据 |

---

## 使用示例

```c
#include "rm_referee.h"

referee_info_t *referee;

void Referee_Setup(void) {
    // 初始化
    referee = RefereeInit();

    // 等待数据有效
    while (!referee->init_flag) {
        rt_thread_mdelay(10);
    }

    LOGINFO("Robot ID: %d", referee->referee_id.Robot_ID);
}

// 获取功率数据
void Get_Power_Data(void) {
    uint16_t heat = referee->PowerHeatData.shooter_17mm_1_barrel_heat;
    uint16_t buffer = referee->PowerHeatData.buffer_energy;
}
```

---

## 相关链接

- [[rm_referee]] - 裁判系统模块
- [[referee_info_t]] - 裁判系统数据结构体
- [[referee_protocol]] - 裁判系统协议
- [[RefereeSend]] - 裁判系统发送
- [[RefereeRxCallback]] - 接收回调
- [[HOME]] - 返回主页

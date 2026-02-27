# ChassisTask

> 底盘控制任务

#函数 #TASK #底盘 #控制

---

## 函数原型

```c
void ChassisTask(void);
```

---

## 参数

无

---

## 返回值

无

---

## 功能描述

底盘控制主循环，在RT-Thread线程中周期性调用。功能包括：
1. 订阅底盘命令消息
2. 根据模式执行运动解算
3. 计算各电机目标速度
4. 执行PID控制
5. 设置电机输出

---

## 调用方式

```c
// RT-Thread线程入口
void chassis_entry(void *param) {
    while (1) {
        ChassisTask();
        rt_thread_mdelay(5);  // 5ms周期
    }
}
```

---

## 控制流程

```
┌─────────────────────────────────────────┐
│           ChassisTask()                  │
│                  │                       │
│    ┌─────────────┴─────────────┐        │
│    ▼                           ▼        │
│ 订阅命令                   检查模式     │
│ CMD_Subscribe()           chassis_mode  │
│    │                           │        │
│    └─────────────┬─────────────┘        │
│                  ▼                       │
│           麦轮运动解算                   │
│    vx, vy, wz → 4轮速度                 │
│                  │                       │
│    ┌─────────────┴─────────────┐        │
│    ▼             ▼             ▼        │
│  LF PID       RF PID        LB PID     │
│    │             │             │        │
│    └─────────────┴─────────────┘        │
│                  ▼                       │
│         DJIMotorSetRef_Current          │
└─────────────────────────────────────────┘
```

---

## 运动模式

| 模式 | 枚举值 | 说明 |
|------|--------|------|
| 自由模式 | `CHASSIS_FREE` | 底盘独立运动 |
| 小陀螺 | `CHASSIS_ROTATE` | 底盘持续旋转 |
| 跟随云台 | `CHASSIS_FOLLOW_GIMBAL_YAW` | 底盘跟随云台朝向 |
| 零力矩 | `CHASSIS_ZERO_FORCE` | 电机输出为0 |

---

## 麦轮解算

```c
// 四麦轮运动学解算
speed_lf = vx - vy - wz * WHEEL_BASE;
speed_rf = vx + vy + wz * WHEEL_BASE;
speed_lb = vx + vy - wz * WHEEL_BASE;
speed_rb = vx - vy + wz * WHEEL_BASE;
```

---

## 使用示例

```c
#include "chassis_task.h"

// 发送底盘命令
void Control_Chassis(float vx, float vy, float wz) {
    Chassis_Command_s cmd = {
        .vx = vx,
        .vy = vy,
        .wz = wz,
        .mode = CHASSIS_FREE,
    };
    CMD_Publish("chassis_cmd", &cmd, sizeof(cmd));
}
```

---

## 相关链接

- [[chassis_task]] - 底盘任务模块
- [[ChassisInit]] - 底盘初始化
- [[Chassis_Command_s]] - 底盘命令结构体
- [[chassis_mode_e]] - 底盘模式枚举
- [[CMD_Subscribe]] - 消息订阅
- [[HOME]] - 返回主页

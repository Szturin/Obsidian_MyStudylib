# GimbalTask

> 云台控制任务

#函数 #TASK #云台 #控制

---

## 函数原型

```c
void GimbalTask(void);
```

---

## 参数

无

---

## 返回值

无

---

## 功能描述

云台控制主循环，在RT-Thread线程中周期性调用。功能包括：
1. 订阅云台命令消息
2. 获取IMU姿态数据
3. 执行级联PID控制
4. 设置电机电压输出

---

## 调用方式

```c
// RT-Thread线程入口
void gimbal_entry(void *param) {
    while (1) {
        GimbalTask();
        rt_thread_mdelay(5);  // 5ms周期
    }
}
```

---

## 控制流程

```
┌─────────────────────────────────────────────┐
│             GimbalTask()                     │
│                   │                          │
│     ┌─────────────┴─────────────┐           │
│     ▼                           ▼           │
│  订阅命令                    获取IMU数据    │
│  yaw_set, pitch_set         yaw, pitch      │
│     │                           │           │
│     └─────────────┬─────────────┘           │
│                   ▼                          │
│     ┌─────────────┴─────────────┐           │
│     ▼                           ▼           │
│   Yaw轴控制               Pitch轴控制      │
│     │                           │           │
│  [角度环PID]               [角度环PID]     │
│     │                           │           │
│  [速度环PID]               [速度环PID]     │
│     │                           │           │
│     └─────────────┬─────────────┘           │
│                   ▼                          │
│       DJIMotorSetRef_Current                │
└─────────────────────────────────────────────┘
```

---

## 级联PID控制

```c
// Yaw轴控制示例
float angle_error = target_yaw - current_yaw;
float speed_target = Position_PID(&yaw_angle_pid, current_yaw, target_yaw);
float voltage = Position_PID(&yaw_speed_pid, current_speed, speed_target);
DJIMotorSetRef_Current(yaw_motor, (int16_t)voltage);
```

---

## 使用示例

```c
#include "gimbal_task.h"

// 发送云台命令
void Control_Gimbal(float yaw, float pitch) {
    Gimbal_Command_s cmd = {
        .yaw_set = yaw,
        .pitch_set = pitch,
    };
    CMD_Publish("gimbal_cmd", &cmd, sizeof(cmd));
}

// 云台跟踪目标
void Track_Target(float target_yaw, float target_pitch) {
    Control_Gimbal(target_yaw, target_pitch);
}
```

---

## 注意事项

- Pitch轴需要限位保护
- Yaw轴需要处理角度过零点
- 控制周期建议5ms以内

---

## 相关链接

- [[gimbal_task]] - 云台任务模块
- [[GimbalInit]] - 云台初始化
- [[Gimbal_Command_s]] - 云台命令结构体
- [[imudata_t]] - IMU数据结构体
- [[JY901]] - IMU模块
- [[Position_PID]] - 位置式PID
- [[HOME]] - 返回主页

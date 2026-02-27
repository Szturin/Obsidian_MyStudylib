# GimbalInit

> 云台系统初始化

#函数 #TASK #云台 #电机

---

## 函数原型

```c
void GimbalInit(void);
```

---

## 参数

无

---

## 返回值

无

---

## 功能描述

初始化云台系统，包括：
1. 配置Yaw轴电机(GM6020)
2. 配置Pitch轴电机(GM6020)
3. 设置级联PID参数(角度环+速度环)
4. 注册CAN通信回调
5. 初始化守护实例

---

## 调用时机

在`Robot_Init()`中调用，系统启动时执行一次。

```c
void Robot_Init(void) {
    ChassisInit();
    GimbalInit();  // 云台初始化
    ShootInit();
    // ...
}
```

---

## 电机配置

| 电机 | 轴向 | 型号 | CAN | ID |
|------|------|------|-----|-----|
| Yaw | 偏航 | GM6020 | CAN1 | 0x205 |
| Pitch | 俯仰 | GM6020 | CAN1 | 0x206 |

---

## PID配置

云台采用级联PID控制：

```
目标角度 ──> [角度环PID] ──> 目标速度 ──> [速度环PID] ──> 电压输出
                ▲                            ▲
                │                            │
            角度反馈                      速度反馈
            (IMU/编码器)                  (电机转速)
```

### 参数示例
```c
// 角度环
PID_TypeDef angle_pid = {
    .Kp = 8.0f, .Ki = 0.0f, .Kd = 0.3f,
    .Output_Max = 500,
};

// 速度环
PID_TypeDef speed_pid = {
    .Kp = 50.0f, .Ki = 0.5f, .Kd = 0.0f,
    .Output_Max = 30000,
};
```

---

## 使用示例

```c
#include "gimbal_task.h"

void System_Init(void) {
    // 初始化云台
    GimbalInit();

    LOGINFO("Gimbal initialized");
}
```

---

## 相关链接

- [[gimbal_task]] - 云台任务模块
- [[GimbalTask]] - 云台控制循环
- [[Gimbal_Command_s]] - 云台命令结构体
- [[imudata_t]] - IMU数据结构体
- [[dji_motor]] - DJI电机驱动
- [[HOME]] - 返回主页

# Incremental_PID

> 增量式PID控制器

#函数 #PID #控制

---

## 函数原型

```c
float Incremental_PID(PID_TypeDef *PID, float Input, float Setpoint);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `PID` | `PID_TypeDef*` | 输入/输出 | PID参数结构体 |
| `Input` | `float` | 输入 | 当前测量值(反馈) |
| `Setpoint` | `float` | 输入 | 目标值(设定值) |

---

## 返回值

| 类型 | 说明 |
|------|------|
| `float` | PID输出增量(需累加到上次输出) |

---

## 功能描述

增量式PID控制算法，输出的是控制量的增量，需要与上次输出累加后使用。

**计算公式:**
```
Δu(k) = Kp * [e(k) - e(k-1)] + Ki * e(k) + Kd * [e(k) - 2*e(k-1) + e(k-2)]
u(k) = u(k-1) + Δu(k)
```

---

## 与位置式PID对比

| 特性 | 增量式 | 位置式 |
|------|--------|--------|
| 输出 | 增量Δu | 绝对值u |
| 积分饱和 | 无 | 有 |
| 手动/自动切换 | 无冲击 | 可能冲击 |
| 适用场景 | 电机速度控制 | 位置控制 |

---

## 使用示例

```c
#include "pid.h"

PID_TypeDef speed_pid = {
    .Kp = 15.0f,
    .Ki = 0.8f,
    .Kd = 0.0f,
    .Output_Max = 16000,
    .EIS_Max = 5000,      // 积分分离阈值
    .EAIS_Max = 10000,    // 积分限幅阈值
};

float motor_output = 0;

void Speed_Control(float current_speed, float target_speed) {
    // 计算增量
    float delta = Incremental_PID(&speed_pid, current_speed, target_speed);

    // 累加到输出
    motor_output += delta;

    // 输出限幅
    if (motor_output > speed_pid.Output_Max) {
        motor_output = speed_pid.Output_Max;
    } else if (motor_output < -speed_pid.Output_Max) {
        motor_output = -speed_pid.Output_Max;
    }

    // 应用输出
    Motor_SetCurrent((int16_t)motor_output);
}
```

---

## PID参数说明

| 参数 | 用途 | 调节效果 |
|------|------|----------|
| `Kp` | 比例系数 | 响应速度，过大会振荡 |
| `Ki` | 积分系数 | 消除稳态误差，过大会超调 |
| `Kd` | 微分系数 | 抑制超调，对噪声敏感 |
| `EIS_Max` | 积分分离阈值 | 误差大于此值时禁止积分 |
| `EAIS_Max` | 抗积分饱和阈值 | 限制积分累积 |

---

## 注意事项

- 输出需要自行累加到上次输出
- 需要额外做输出限幅
- 适合控制速度等"增量型"执行器
- 对于位置控制，推荐使用[[Position_PID]]

---

## 相关链接

- [[pid]] - PID模块
- [[Position_PID]] - 位置式PID
- [[PID_Reset]] - PID重置
- [[PID_TypeDef]] - PID结构体
- [[HOME]] - 返回主页

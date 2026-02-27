# pid

> PID控制器模块

#APP #算法 #控制

---

## 概述

| 属性 | 值 |
|------|------|
| 头文件 | `pid.h` |
| 源文件 | `pid.c` |
| 位置 | `RM_APP/algorithm/PID/` |

PID控制器是机器人控制的核心算法，本模块实现了位置式PID和增量式PID两种算法，并支持积分分离、变积分等高级特性。

---

## 数据结构

### [[PID_TypeDef]]

PID控制器结构体

```c
typedef struct __PID_TypeDef {
    // ========== PID参数 ==========
    float Kp;              // 比例系数
    float Ki;              // 积分系数
    float Kd;              // 微分系数

    // ========== 输出限制 ==========
    float Output_Max;      // 输出上限

    // ========== 高级特性 ==========
    float DeadZone;        // 死区(为0时无效)
    float EIS_Max;         // 积分分离阈值(为大值时无效)
    float EAIS_Max;        // 变积分阈值(为大值时无效)
    float Integral_Max;    // 积分限幅(为大值时无效)

    // ========== 内部状态 ==========
    float Error[3];        // [0]当前误差 [1]上次误差 [2]上上次误差
    float Integral;        // 积分累加值

    // ========== 输出 ==========
    float Output;          // 当前输出
    float Output_Last;     // 上次输出
    float SpeedStep;       // 速度步进(预留)
    float TargetValue;     // 目标值(预留)

    // ========== 函数指针 ==========
    float (*Calc)(struct __PID_TypeDef *pid, float Input, float Setpoint);
    void (*RST)(struct __PID_TypeDef *pid);
} PID_TypeDef;
```

---

## 参数说明

### 基础参数

| 参数 | 说明 | 典型范围 |
|------|------|----------|
| `Kp` | 比例系数，响应速度 | 1-100 |
| `Ki` | 积分系数，消除稳态误差 | 0.001-1 |
| `Kd` | 微分系数，抑制超调 | 0-50 |
| `Output_Max` | 输出限幅 | 依据执行器 |

### 高级参数

| 参数 | 说明 | 使用建议 |
|------|------|----------|
| `DeadZone` | 死区，误差小于此值时输出为0 | 消除抖动 |
| `EIS_Max` | 积分分离阈值，误差大于此值时不积分 | 防止积分饱和 |
| `EAIS_Max` | 变积分上限，用于变速积分 | 平滑响应 |
| `Integral_Max` | 积分限幅，限制积分项大小 | 防止积分饱和 |

---

## API 函数

### [[PID_Reset]]

重置PID状态

```c
void PID_Reset(PID_TypeDef *PID);
```

**功能**: 清零误差历史和积分累加值

**使用场景**:
- 切换控制模式时
- 目标值大幅变化时
- 检测到异常时

**示例**:
```c
void Mode_Switch(void) {
    PID_Reset(&speed_pid);
    PID_Reset(&angle_pid);
}
```

---

### [[Position_PID]]

位置式PID计算

```c
float Position_PID(PID_TypeDef *PID, float Input, float Setpoint);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `PID` | `PID_TypeDef*` | PID结构体指针 |
| `Input` | `float` | 当前反馈值 |
| `Setpoint` | `float` | 目标设定值 |

**返回值**: `float` - PID输出值

**算法公式**:
```
error = Setpoint - Input
Output = Kp * error + Ki * ∫error + Kd * d(error)/dt
```

**特点**:
- 输出是绝对量
- 适用于位置控制、角度控制
- 需要注意积分饱和

**示例**:
```c
PID_TypeDef angle_pid = {
    .Kp = 50.0f,
    .Ki = 0.1f,
    .Kd = 10.0f,
    .Output_Max = 10000,
    .Integral_Max = 5000,
};

void Angle_Control(void) {
    float target_angle = 90.0f;
    float current_angle = Get_IMU_Angle();

    float output = Position_PID(&angle_pid, current_angle, target_angle);
    Motor_SetCurrent(output);
}
```

---

### [[Incremental_PID]]

增量式PID计算

```c
float Incremental_PID(PID_TypeDef *PID, float Input, float Setpoint);
```

**参数**: 同 [[Position_PID]]

**返回值**: `float` - PID输出值(累加后)

**算法公式**:
```
error = Setpoint - Input
ΔOutput = Kp*(e[0]-e[1]) + Ki*e[0] + Kd*(e[0]-2*e[1]+e[2])
Output = Output_Last + ΔOutput
```

**特点**:
- 输出是增量，累加到上次输出
- 无积分饱和问题
- 适用于速度控制
- 计算更稳定

**示例**:
```c
PID_TypeDef speed_pid = {
    .Kp = 20.0f,
    .Ki = 1.0f,
    .Kd = 0.0f,
    .Output_Max = 16000,
};

void Speed_Control(void) {
    float target_speed = 1000.0f;  // rpm
    float current_speed = Motor_GetSpeed();

    float output = Incremental_PID(&speed_pid, current_speed, target_speed);
    Motor_SetCurrent(output);
}
```

---

### [[feedforward_control_angle]]

前馈控制（角度）

```c
float feedforward_control_angle(float target, float target_last, float K);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `target` | `float` | 当前目标值 |
| `target_last` | `float` | 上次目标值 |
| `K` | `float` | 前馈系数 |

**返回值**: `float` - 前馈量

**使用场景**: 跟踪快速变化的目标时，前馈可减小跟踪延迟

**示例**:
```c
float target = Get_TargetAngle();
float feedforward = feedforward_control_angle(target, target_last, 10.0f);

float pid_out = Position_PID(&angle_pid, current, target);
float output = pid_out + feedforward;  // PID + 前馈

target_last = target;
```

---

## 调参指南

### 调参步骤

```mermaid
graph TD
    A[设置Ki=0, Kd=0] --> B[增大Kp直到振荡]
    B --> C[Kp减小20-30%]
    C --> D[增大Kd抑制超调]
    D --> E{稳态误差?}
    E -->|有| F[增大Ki消除]
    E -->|无| G[完成]
    F --> G
```

### 参数影响

| 增大参数 | 响应速度 | 超调量 | 稳态误差 | 稳定性 |
|----------|----------|--------|----------|--------|
| Kp | 加快 | 增大 | 减小 | 降低 |
| Ki | 加快 | 增大 | 消除 | 降低 |
| Kd | - | 减小 | - | 提高 |

### 典型参数参考

| 应用 | Kp | Ki | Kd | Output_Max |
|------|----|----|----|----|
| M3508速度环 | 10-30 | 0.5-2 | 0 | 16000 |
| GM6020速度环 | 100-300 | 10-50 | 0 | 30000 |
| 角度环 | 50-200 | 0.1-1 | 10-50 | - |
| 底盘跟随 | 5-20 | 0 | 0.5-2 | - |

---

## 完整示例：串级PID

```c
// 外环：角度环
PID_TypeDef angle_pid = {
    .Kp = 80.0f,
    .Ki = 0.0f,
    .Kd = 5.0f,
    .Output_Max = 500,  // 输出作为内环设定值
};

// 内环：速度环
PID_TypeDef speed_pid = {
    .Kp = 20.0f,
    .Ki = 1.0f,
    .Kd = 0.0f,
    .Output_Max = 16000,
    .Integral_Max = 10000,
};

void Cascade_PID_Control(float target_angle) {
    // 获取反馈
    float current_angle = Get_Angle();
    float current_speed = Get_Speed();

    // 外环计算
    float speed_ref = Position_PID(&angle_pid, current_angle, target_angle);

    // 内环计算
    float current_out = Position_PID(&speed_pid, current_speed, speed_ref);

    // 输出
    Motor_SetCurrent(current_out);
}
```

---

## 相关链接

- [[APP层概览]] - APP层总览
- [[dji_motor]] - DJI电机(使用PID控制)
- [[chassis_task]] - 底盘任务(PID应用)
- [[gimbal_task]] - 云台任务(串级PID)
- [[HOME]] - 返回主页

# Position_PID

> 位置式PID计算

#函数 #PID #算法

---

## 函数原型

```c
float Position_PID(PID_TypeDef *PID, float Input, float Setpoint);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `PID` | `PID_TypeDef*` | 输入/输出 | PID结构体指针 |
| `Input` | `float` | 输入 | 当前反馈值 |
| `Setpoint` | `float` | 输入 | 目标设定值 |

---

## 返回值

| 类型 | 说明 |
|------|------|
| `float` | PID计算输出值 |

---

## 算法公式

```
error = Setpoint - Input

P = Kp * error
I = Ki * Σerror
D = Kd * (error - error_last)

Output = P + I + D
```

---

## 功能特性

- **积分限幅**: `Integral` 限制在 `±Integral_Max`
- **输出限幅**: `Output` 限制在 `±Output_Max`
- **死区**: 误差小于 `DeadZone` 时输出0
- **积分分离**: 误差大于 `EIS_Max` 时不积分

---

## 使用示例

### 基本使用

```c
PID_TypeDef speed_pid = {
    .Kp = 20.0f,
    .Ki = 1.0f,
    .Kd = 0.0f,
    .Output_Max = 16000,
    .Integral_Max = 10000,
};

void Speed_Control(float target, float feedback) {
    float output = Position_PID(&speed_pid, feedback, target);
    Motor_SetCurrent((int16_t)output);
}
```

### 串级PID

```c
PID_TypeDef angle_pid = {.Kp = 80, .Ki = 0, .Kd = 10, .Output_Max = 500};
PID_TypeDef speed_pid = {.Kp = 20, .Ki = 1, .Kd = 0, .Output_Max = 16000};

void Cascade_Control(float target_angle, float current_angle, float current_speed) {
    // 外环：角度环
    float speed_target = Position_PID(&angle_pid, current_angle, target_angle);

    // 内环：速度环
    float current_out = Position_PID(&speed_pid, current_speed, speed_target);

    Motor_SetCurrent((int16_t)current_out);
}
```

---

## 适用场景

- 位置控制
- 角度控制
- 需要消除稳态误差的场合

---

## 相关链接

- [[pid]] - PID模块
- [[PID_TypeDef]] - PID结构体
- [[Incremental_PID]] - 增量式PID
- [[PID_Reset]] - 重置函数
- [[HOME]] - 返回主页

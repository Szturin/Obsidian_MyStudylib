# feedforward_control_angle

> 角度前馈控制

#函数 #PID #前馈 #控制

---

## 函数原型

```c
float feedforward_control_angle(float target, float target_last, float K);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `target` | `float` | 输入 | 当前目标角度 |
| `target_last` | `float` | 输入 | 上次目标角度 |
| `K` | `float` | 输入 | 前馈增益系数 |

---

## 返回值

| 类型 | 说明 |
|------|------|
| `float` | 前馈控制量 |

---

## 功能描述

根据目标值的变化率计算前馈控制量，用于提高系统的动态响应速度。

**计算公式:**
```
feedforward = K * (target - target_last)
```

---

## 前馈控制原理

```
目标值变化 ──> 前馈控制器 ──┐
                           ├──> 总输出 ──> 执行器
反馈误差 ──> PID控制器 ────┘
```

前馈控制可以预测目标变化，提前输出控制量，减少PID的跟踪延迟。

---

## 使用示例

```c
#include "pid.h"

PID_TypeDef gimbal_pid;
float last_target = 0;
float FF_K = 0.5f;  // 前馈系数

void Gimbal_Control(float target_angle, float current_angle) {
    // 计算前馈量
    float ff_output = feedforward_control_angle(target_angle, last_target, FF_K);

    // 计算PID输出
    float pid_output = Position_PID(&gimbal_pid, current_angle, target_angle);

    // 叠加输出
    float total_output = pid_output + ff_output;

    // 应用到电机
    Motor_SetVoltage((int16_t)total_output);

    // 更新上次目标值
    last_target = target_angle;
}
```

---

## 参数调节

| K值范围 | 效果 |
|---------|------|
| 0 | 无前馈 |
| 0.1-0.5 | 轻微加速响应 |
| 0.5-1.0 | 中等加速响应 |
| >1.0 | 强烈加速响应(易超调) |

---

## 典型应用

1. **云台跟随**: 快速跟踪目标位置变化
2. **底盘加速**: 响应遥控器快速操作
3. **轨迹跟踪**: 提高运动轨迹的跟踪精度

---

## 注意事项

- K值过大会导致超调和振荡
- 需要保存上次目标值
- 与PID输出叠加使用
- 对目标值噪声敏感

---

## 相关链接

- [[pid]] - PID模块
- [[Position_PID]] - 位置式PID
- [[gimbal_task]] - 云台任务
- [[HOME]] - 返回主页

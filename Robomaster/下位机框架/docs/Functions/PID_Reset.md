# PID_Reset

> 重置PID控制器状态

#函数 #PID #控制

---

## 函数原型

```c
void PID_Reset(PID_TypeDef *PID);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `PID` | `PID_TypeDef*` | 输入/输出 | PID参数结构体 |

---

## 返回值

无

---

## 功能描述

重置PID控制器的内部状态，包括:
- 清除历史误差 `Error[0-2]`
- 清除积分累积 `Integral`
- 清除上次输出 `Output_Last`
- 清除当前输出 `Output`

---

## 使用场景

1. **模式切换时**: 从遥控模式切换到自动模式
2. **目标值突变时**: 防止积分累积导致超调
3. **系统重新使能时**: 从停止状态恢复
4. **错误恢复后**: 重新开始控制

---

## 使用示例

```c
#include "pid.h"

PID_TypeDef chassis_pid;

void Mode_Switch_Handler(uint8_t new_mode) {
    if (new_mode == MODE_AUTO) {
        // 切换到自动模式前重置PID
        PID_Reset(&chassis_pid);
    }
}

void Motor_Enable(void) {
    // 电机使能前重置PID
    PID_Reset(&motor_speed_pid);
    PID_Reset(&motor_angle_pid);

    // 使能电机
    Motor_SetEnable(1);
}

void Emergency_Stop_Recovery(void) {
    // 急停恢复时重置所有PID
    PID_Reset(&chassis_vx_pid);
    PID_Reset(&chassis_vy_pid);
    PID_Reset(&chassis_wz_pid);
    PID_Reset(&gimbal_yaw_pid);
    PID_Reset(&gimbal_pitch_pid);
}
```

---

## 注意事项

- 重置后PID从零状态开始
- 不会影响PID的配置参数(Kp, Ki, Kd等)
- 在控制循环中不应频繁调用

---

## 相关链接

- [[pid]] - PID模块
- [[Position_PID]] - 位置式PID
- [[Incremental_PID]] - 增量式PID
- [[PID_TypeDef]] - PID结构体
- [[HOME]] - 返回主页

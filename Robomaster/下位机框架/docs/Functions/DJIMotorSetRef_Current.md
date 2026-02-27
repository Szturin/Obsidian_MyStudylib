# DJIMotorSetRef_Current

> 设置DJI电机电流参考值

#函数 #电机 #控制

---

## 函数原型

```c
void DJIMotorSetRef_Current(DJIMotorInstance *motor, int16_t current);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `motor` | `DJIMotorInstance*` | 输入 | 电机实例指针 |
| `current` | `int16_t` | 输入 | 目标电流值 |

---

## 返回值

无

---

## 功能描述

设置电机的目标电流值(M3508/M2006)或电压值(GM6020)。该值将在下次调用[[DJIMotorControl]]时通过CAN发送。

---

## 电流范围

| 电机型号 | 电流范围 | 控制模式 |
|----------|----------|----------|
| M3508 | -16384 ~ 16384 | 电流控制 |
| M2006 | -10000 ~ 10000 | 电流控制 |
| GM6020 | -30000 ~ 30000 | 电压控制 |

---

## 使用示例

```c
#include "dji_motor.h"
#include "pid.h"

DJIMotorInstance *chassis_motor;
PID_TypeDef speed_pid;

void Chassis_Speed_Control(float target_speed, float current_speed) {
    // 计算PID输出
    float output = Position_PID(&speed_pid, current_speed, target_speed);

    // 限幅
    if (output > 16000) output = 16000;
    if (output < -16000) output = -16000;

    // 设置电流
    DJIMotorSetRef_Current(chassis_motor, (int16_t)output);
}

// 四轮底盘控制
void Mecanum_Control(float vx, float vy, float wz) {
    // 麦轮解算
    float fl = vx - vy - wz;
    float fr = vx + vy + wz;
    float bl = vx + vy - wz;
    float br = vx - vy + wz;

    // 设置各电机电流
    DJIMotorSetRef_Current(motor_FL, Speed_PID_Calc(fl));
    DJIMotorSetRef_Current(motor_FR, Speed_PID_Calc(fr));
    DJIMotorSetRef_Current(motor_BL, Speed_PID_Calc(bl));
    DJIMotorSetRef_Current(motor_BR, Speed_PID_Calc(br));
}
```

---

## 注意事项

- 设置值仅在DJIMotorControl()调用后才发送
- 电机禁用时设置无效
- 应配合PID控制器使用
- 注意不同电机型号的范围不同

---

## 相关链接

- [[dji_motor]] - DJI电机模块
- [[DJIMotorControl]] - 电机控制
- [[Position_PID]] - PID计算
- [[DJIMotorInstance]] - 电机实例
- [[HOME]] - 返回主页

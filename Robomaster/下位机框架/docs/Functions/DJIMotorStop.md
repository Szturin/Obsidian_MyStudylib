# DJIMotorStop

> 停止DJI电机

#函数 #电机 #控制

---

## 函数原型

```c
void DJIMotorStop(DJIMotorInstance *motor);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `motor` | `DJIMotorInstance*` | 输入 | 电机实例指针 |

---

## 返回值

无

---

## 功能描述

停止指定电机的输出，将控制量设为0并禁用电机。

---

## 使用场景

1. **紧急停止**: 检测到异常时立即停机
2. **离线处理**: 设备离线回调中停止电机
3. **模式切换**: 切换到禁用模式时
4. **安全保护**: 超温、过流等保护触发

---

## 使用示例

```c
#include "dji_motor.h"

DJIMotorInstance *chassis_motors[4];

// 紧急停止
void Emergency_Stop(void) {
    for (int i = 0; i < 4; i++) {
        DJIMotorStop(chassis_motors[i]);
    }
    LOGWARNING("Emergency stop activated!");
}

// 电机离线回调
void Motor_Offline_Callback(void *owner) {
    DJIMotorInstance *motor = (DJIMotorInstance *)owner;
    DJIMotorStop(motor);
    LOGERROR("Motor offline, stopped!");
}

// 遥控器离线处理
void Remote_Lost_Handler(void) {
    // 停止所有电机
    DJIMotorStop(chassis_FL);
    DJIMotorStop(chassis_FR);
    DJIMotorStop(chassis_BL);
    DJIMotorStop(chassis_BR);
    DJIMotorStop(gimbal_yaw);
    DJIMotorStop(gimbal_pitch);
    DJIMotorStop(trigger);
}
```

---

## 与DJIMotorEnable对比

| 函数 | 功能 |
|------|------|
| `DJIMotorStop` | 停止电机输出 |
| `DJIMotorEnable` | 使能/禁用电机 |

---

## 注意事项

- 停止后需要重新使能才能控制
- 不会清除PID状态
- 调用后下次DJIMotorControl会发送0

---

## 相关链接

- [[dji_motor]] - DJI电机模块
- [[DJIMotorEnable]] - 使能电机
- [[DJIMotorControl]] - 电机控制
- [[HOME]] - 返回主页

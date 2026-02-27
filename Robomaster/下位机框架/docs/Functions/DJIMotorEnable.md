# DJIMotorEnable

> 使能/禁用DJI电机

#函数 #电机 #控制

---

## 函数原型

```c
void DJIMotorEnable(DJIMotorInstance *motor);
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

使能指定电机，允许其接收控制命令并输出。

---

## 使用示例

```c
#include "dji_motor.h"

DJIMotorInstance *motor;

// 系统初始化后使能电机
void Motor_Ready(void) {
    // 等待电机上线
    while (!DaemonIsOnline(motor->daemon)) {
        rt_thread_mdelay(10);
    }

    // 使能电机
    DJIMotorEnable(motor);
    LOGINFO("Motor enabled");
}

// 从安全模式恢复
void Resume_From_Safe_Mode(void) {
    // 重置PID
    PID_Reset(&motor_pid);

    // 使能电机
    DJIMotorEnable(chassis_FL);
    DJIMotorEnable(chassis_FR);
    DJIMotorEnable(chassis_BL);
    DJIMotorEnable(chassis_BR);
}
```

---

## 电机状态切换

```
初始化 ──> 禁用状态 ──DJIMotorEnable()──> 使能状态
                ▲                            │
                │                            │
                └──── DJIMotorStop() ────────┘
```

---

## 注意事项

- 新初始化的电机默认禁用
- 使能前应确保电机在线
- 建议在使能前重置PID状态

---

## 相关链接

- [[dji_motor]] - DJI电机模块
- [[DJIMotorStop]] - 停止电机
- [[DJIMotorInit]] - 电机初始化
- [[HOME]] - 返回主页

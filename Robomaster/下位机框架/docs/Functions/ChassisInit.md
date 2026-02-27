# ChassisInit

> 底盘系统初始化

#函数 #TASK #底盘 #电机

---

## 函数原型

```c
void ChassisInit(void);
```

---

## 参数

无

---

## 返回值

无

---

## 功能描述

初始化底盘系统，包括：
1. 配置4个底盘电机(M3508)
2. 设置电机PID参数
3. 注册CAN通信回调
4. 初始化守护实例

---

## 调用时机

在`Robot_Init()`中调用，系统启动时执行一次。

```c
void Robot_Init(void) {
    ChassisInit();
    GimbalInit();
    ShootInit();
    // ...
}
```

---

## 初始化内容

### 电机配置
| 电机 | 位置 | CAN | ID |
|------|------|-----|-----|
| LF | 左前 | CAN1 | 0x201 |
| RF | 右前 | CAN1 | 0x202 |
| LB | 左后 | CAN1 | 0x203 |
| RB | 右后 | CAN1 | 0x204 |

### PID参数示例
```c
PID_TypeDef chassis_speed_pid = {
    .Kp = 20.0f,
    .Ki = 1.0f,
    .Kd = 0.0f,
    .Output_Max = 16000,
};
```

---

## 使用示例

```c
#include "chassis_task.h"

void System_Init(void) {
    // 初始化底盘
    ChassisInit();

    LOGINFO("Chassis initialized");
}
```

---

## 相关链接

- [[chassis_task]] - 底盘任务模块
- [[ChassisTask]] - 底盘控制循环
- [[Chassis_Command_s]] - 底盘命令结构体
- [[chassis_mode_e]] - 底盘模式枚举
- [[dji_motor]] - DJI电机驱动
- [[HOME]] - 返回主页

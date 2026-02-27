# ShootInit

> 发射系统初始化

#函数 #TASK #发射 #电机

---

## 函数原型

```c
void ShootInit(void);
```

---

## 参数

无

---

## 返回值

无

---

## 功能描述

初始化发射系统，包括：
1. 配置左摩擦轮电机(M3508)
2. 配置右摩擦轮电机(M3508)
3. 配置拨弹电机(M2006)
4. 设置各电机PID参数
5. 注册CAN通信回调
6. 初始化守护实例

---

## 调用时机

在`Robot_Init()`中调用，系统启动时执行一次。

```c
void Robot_Init(void) {
    ChassisInit();
    GimbalInit();
    ShootInit();  // 发射初始化
    // ...
}
```

---

## 电机配置

| 电机 | 功能 | 型号 | CAN | ID |
|------|------|------|-----|-----|
| friction_l | 左摩擦轮 | M3508 | CAN2 | 0x201 |
| friction_r | 右摩擦轮 | M3508 | CAN2 | 0x202 |
| loader | 拨弹盘 | M2006 | CAN2 | 0x203 |

---

## PID配置

### 摩擦轮速度PID
```c
PID_TypeDef friction_pid = {
    .Kp = 15.0f,
    .Ki = 0.5f,
    .Kd = 0.0f,
    .Output_Max = 16000,
};
```

### 拨弹电机PID
```c
// 速度环
PID_TypeDef loader_speed_pid = {
    .Kp = 10.0f,
    .Ki = 0.3f,
    .Kd = 0.0f,
    .Output_Max = 10000,
};

// 位置环(单发模式)
PID_TypeDef loader_angle_pid = {
    .Kp = 5.0f,
    .Ki = 0.0f,
    .Kd = 0.1f,
    .Output_Max = 500,
};
```

---

## 使用示例

```c
#include "shoot_task.h"

void System_Init(void) {
    // 初始化发射系统
    ShootInit();

    LOGINFO("Shoot system initialized");
}
```

---

## 相关链接

- [[shoot_task]] - 发射任务模块
- [[ShootTask]] - 发射控制循环
- [[Shoot_Command_s]] - 发射命令结构体
- [[friction_mode_e]] - 摩擦轮模式枚举
- [[shoot_mode_e]] - 发射模式枚举
- [[dji_motor]] - DJI电机驱动
- [[HOME]] - 返回主页

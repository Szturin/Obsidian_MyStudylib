# robot_init

> 机器人初始化模块

#模块 #初始化 #TASK层

---

## 模块概述

`robot_init.c` 负责整个机器人系统的初始化流程，按顺序初始化各个子系统。

---

## 文件位置

```
applications/RM_TASK/robot_init.c
```

---

## 初始化流程

```
Robot_Init()
    │
    ├── 1. BSP层初始化
    │   ├── DWT_Init()      // 时钟计数器
    │   ├── CAN_Init()      // CAN总线
    │   └── UART_Init()     // 串口
    │
    ├── 2. APP层初始化
    │   ├── DJIMotorInit()  // 电机
    │   ├── RemoteInit()    // 遥控器
    │   └── JY901_Init()    // IMU
    │
    ├── 3. TASK层初始化
    │   ├── ChassisInit()   // 底盘
    │   ├── GimbalInit()    // 云台
    │   └── ShootInit()     // 发射
    │
    └── 4. 守护任务启动
        └── DaemonInit()    // 离线检测
```

---

## 初始化顺序依赖

```
BSP层 ──> APP层 ──> TASK层 ──> 守护任务

必须按顺序执行，后层依赖前层
```

---

## 使用示例

```c
#include "robot_init.h"

// 在main函数中调用
int main(void) {
    // HAL初始化
    HAL_Init();
    SystemClock_Config();

    // 机器人初始化
    Robot_Init();

    // 启动RT-Thread调度器
    rtthread_startup();

    return 0;
}
```

---

## 初始化检查

```c
// 检查各模块初始化状态
void Check_Init_Status(void) {
    // 检查遥控器
    if (!Remote_Is_Online()) {
        LOGERROR("Remote offline!");
    }

    // 检查IMU
    if (!IMU_Is_Ready()) {
        LOGERROR("IMU not ready!");
    }

    // 检查电机
    for (int i = 0; i < 4; i++) {
        if (!Motor_Is_Online(i)) {
            LOGERROR("Motor %d offline!", i);
        }
    }
}
```

---

## 相关链接

- [[Robot_Init]] - 初始化函数
- [[ChassisInit]] - 底盘初始化
- [[GimbalInit]] - 云台初始化
- [[ShootInit]] - 发射初始化
- [[DWT_Init]] - DWT初始化
- [[RemoteInit]] - 遥控器初始化
- [[TASK层概览]] - TASK层模块列表
- [[HOME]] - 返回主页

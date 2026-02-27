# Robot_Init

> 机器人系统初始化

#函数 #TASK #初始化 #系统

---

## 函数原型

```c
void Robot_Init(void);
```

---

## 参数

无

---

## 返回值

无

---

## 功能描述

机器人整车系统初始化入口，统一调用各子系统初始化函数：
1. 云台初始化
2. 底盘初始化
3. 发射初始化
4. 消息队列初始化
5. 命令任务初始化

---

## 调用时机

在`main()`函数中，硬件初始化完成后调用：

```c
int main(void) {
    HAL_Init();
    SystemClock_Config();
    MX_GPIO_Init();
    MX_CAN1_Init();
    MX_CAN2_Init();
    // ...其他外设初始化

    // 机器人系统初始化
    Robot_Init();

    // 创建线程
    RM_thread_create();

    // ...
}
```

---

## 初始化顺序

```
Robot_Init()
    │
    ├── GimbalInit()      // 云台电机和PID
    │
    ├── ChassisInit()     // 底盘电机和PID
    │
    ├── ShootInit()       // 发射电机和PID
    │
    ├── CMD_InitQueues()  // 消息队列
    │       │
    │       ├── 创建 chassis_cmd 队列
    │       ├── 创建 gimbal_cmd 队列
    │       ├── 创建 shoot_cmd 队列
    │       └── RemoteInit()
    │
    └── RefereeInit()     // 裁判系统(可选)
```

---

## 使用示例

```c
#include "robot_init.h"

int main(void) {
    // HAL初始化
    HAL_Init();
    SystemClock_Config();

    // 外设初始化
    MX_GPIO_Init();
    MX_DMA_Init();
    MX_CAN1_Init();
    MX_CAN2_Init();
    MX_USART1_UART_Init();
    MX_USART2_UART_Init();

    // 机器人系统初始化
    Robot_Init();

    LOGINFO("Robot system initialized");

    // 启动RTOS
    // ...
}
```

---

## 注意事项

- 必须在外设初始化完成后调用
- 初始化顺序可能影响依赖关系
- 初始化失败应有错误处理

---

## 相关链接

- [[ChassisInit]] - 底盘初始化
- [[GimbalInit]] - 云台初始化
- [[ShootInit]] - 发射初始化
- [[CMD_InitQueues]] - 命令初始化
- [[TASK层概览]] - TASK层概览
- [[HOME]] - 返回主页

---
tags:
  - README
  - Robomaster
aliases:
topic:
date: 2026-01-09 21:01
type:
---

Simple OS 是裸机任务调度器，基于STM32 系统滴答定时器的周期性任务调度功能，无需 RTOS。

---
### 1. C++ 接口使用

> [!NOTE]
> CubeMX重新生成系统文件后，Keil 中记得将 main.c 属性改成CPP文件
> 

```cpp
#include "task/simple_os/scheduler.h"

// 定义任务函数
void task1(void) {
    // 任务 1 的代码
    uart_log.printf("Task 1 running\r\n");
}

void task2(void) {
    // 任务 2 的代码
    uart_log.printf("Task 2 running\r\n");
}

// 创建全局调度器实例
Scheduler os;

int main(void) {
    // 硬件初始化
    HAL_Init();
    SystemClock_Config();

    // 初始化调度器
    os.init();

    // 添加任务
    // 参数：任务函数, 周期(ms), 优先级(可选，默认0)
    os.addTask(task1, 100, 1);  // 每 100ms 执行一次，优先级 1
    os.addTask(task2, 500, 2);  // 每 500ms 执行一次，优先级 2

    // 主循环
    while (1) {
        os.run();  // 运行调度器
    }
}
```

### 2. C 语言接口使用

```c
#include "task/simple_os/scheduler.h"

// 定义任务函数
void task1(void) {
    printf("Task 1 running\r\n");
}

void task2(void) {
    printf("Task 2 running\r\n");
}

int main(void) {
    // 硬件初始化
    HAL_Init();
    SystemClock_Config();

    // 创建调度器句柄
    SchedulerHandle scheduler = scheduler_create();

    // 初始化调度器
    scheduler_init(scheduler);

    // 添加任务
    scheduler_add_task(scheduler, task1, 100, 1);  // 每 100ms 执行，优先级1
    scheduler_add_task(scheduler, task2, 500, 2);  // 每 500ms 执行，优先级2

    // 主循环
    while (1) {
        scheduler_run(scheduler);  // 运行调度器
    }
}
```

---
# DaemonTask

> 守护任务主循环

#函数 #守护 #任务

---

## 函数原型

```c
void DaemonTask(void);
```

---

## 参数

无

---

## 返回值

无

---

## 功能描述

守护模块的主任务函数，在RTOS中周期性调用。功能包括:
1. 遍历所有注册的守护实例
2. 递减每个实例的`temp_count`计数器
3. 当计数器归零时调用对应的离线回调函数

---

## 调用频率

建议在10ms周期的任务中调用，超时时间计算:
```
超时时间(ms) = reload_count × 任务周期(ms)
```

**示例:**
- reload_count = 50, 任务周期 = 10ms → 超时 = 500ms
- reload_count = 100, 任务周期 = 10ms → 超时 = 1000ms

---

## 使用示例

```c
#include "daemon.h"
#include <rtthread.h>

// RT-Thread线程入口
void daemon_thread_entry(void *param) {
    while (1) {
        // 执行守护任务
        DaemonTask();

        // 10ms周期
        rt_thread_mdelay(10);
    }
}

// 创建守护线程
int Daemon_Thread_Init(void) {
    rt_thread_t tid = rt_thread_create(
        "daemon",
        daemon_thread_entry,
        RT_NULL,
        512,
        10,  // 优先级
        10
    );

    if (tid != RT_NULL) {
        rt_thread_startup(tid);
    }
    return 0;
}
INIT_APP_EXPORT(Daemon_Thread_Init);
```

---

## 工作流程

```
┌────────────────────────────────────────────┐
│              DaemonTask()                  │
│                   │                        │
│       ┌───────────┴───────────┐            │
│       ▼                       ▼            │
│   daemon[0]               daemon[n]        │
│       │                       │            │
│   temp_count--            temp_count--     │
│       │                       │            │
│   if(==0)                 if(==0)          │
│       │                       │            │
│   callback()              callback()       │
└────────────────────────────────────────────┘
```

---

## 注意事项

- 应在独立线程中周期性调用
- 调用周期决定超时精度
- 回调函数中不应有阻塞操作

---

## 相关链接

- [[daemon]] - 守护模块
- [[DaemonRegister]] - 注册函数
- [[DaemonReload]] - 喂狗函数
- [[DaemonIsOnline]] - 在线检测
- [[HOME]] - 返回主页

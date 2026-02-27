# RT-Thread RTOS 快速复盘 -- 面试导向

> **适用人群**: 有 RT-Thread 实战经验（RoboMaster 电控级别）、需要面试前快速复盘的同学
> **预估复盘时间**: 4-6 小时（建议分 2-3 次完成）
> **项目背景**: RT-Thread 管理 11 个实时线程，BSP-APP-TASK 三层架构，发布/订阅消息队列，模块级 Daemon 守护，电机控制周期 1ms

---

## 目录

1. [RTOS 基础概念](#1-rtos-基础概念)
2. [线程管理](#2-线程管理)
3. [线程同步](#3-线程同步)
4. [线程通信](#4-线程通信)
5. [内存管理](#5-内存管理)
6. [定时器](#6-定时器)
7. [设备框架](#7-设备框架)
8. [实战架构](#8-实战架构)
9. [与 FreeRTOS 对比](#9-与-freertos-对比)
10. [面试高频题汇总](#10-面试高频题汇总)

---

## 1. RTOS 基础概念

### 裸机 vs RTOS 对比

```
裸机 (Bare-Metal):
  main() ─── while(1) ──┬── task_A()   // 轮询执行
                        ├── task_B()   // 阻塞就卡死
                        ├── task_C()
                        └── delay()    // 空转浪费 CPU

RTOS:
  ┌─────────┐ ┌─────────┐ ┌─────────┐
  │ Thread A │ │ Thread B │ │ Thread C │  ← 独立栈空间
  │ (高优先级) │ │ (中优先级) │ │ (低优先级) │
  └────┬─────┘ └────┬─────┘ └────┬─────┘
       │            │            │
  ─────┴────────────┴────────────┴──── 调度器按优先级切换
```

| 特性 | 裸机 | RTOS |
|------|------|------|
| 实时性 | 依赖轮询顺序，差 | 抢占式调度，强 |
| 代码结构 | 大循环 + 标志位 | 独立线程，解耦 |
| 资源利用 | delay 空转浪费 | 阻塞让出 CPU |
| 复杂度 | 简单场景够用 | 多任务场景必需 |
| 中断延迟 | 取决于最长任务 | 可被高优先级线程打断 |
| 典型应用 | 简单传感器采集 | 电机控制 + 通信 + UI |

### 任务调度原理

RT-Thread 支持三种调度方式：

**1. 抢占式调度（主用）**
- 高优先级线程就绪时，立即抢占低优先级线程
- RT-Thread 默认支持 256 个优先级（0 最高，通常 0 给 idle 之外的最高优先级任务）
- 调度器用位图（bitmap）算法查找最高优先级就绪线程，时间复杂度 O(1)

**2. 时间片轮转（同优先级）**
- 相同优先级的线程按时间片轮流执行
- 时间片耗尽后切换到同优先级下一个就绪线程

**3. 协程（可选组件）**
- RT-Thread Nano 版本不包含
- 适合资源极度受限的场景，共享栈空间

### 上下文切换

```
线程 A 运行中 ──→ 发生调度（中断/系统调用）
                  │
                  ├── 1. 保存线程 A 的 CPU 寄存器到 A 的栈
                  │       (R0-R12, LR, PC, xPSR, 浮点寄存器)
                  │
                  ├── 2. 调度器选出最高优先级就绪线程 B
                  │
                  └── 3. 从线程 B 的栈恢复寄存器
                         线程 B 继续运行
```

在 Cortex-M 上，上下文切换通过 **PendSV** 中断实现（最低中断优先级），保证不会打断其他中断处理。

> **面试要点**:
> - 裸机的核心问题是"实时性不可控"，RTOS 通过抢占式调度解决
> - RT-Thread 调度器是 O(1) 复杂度的位图算法
> - 上下文切换在 Cortex-M 上通过 PendSV 异常完成，典型耗时 < 5us
> - 时间片只在同优先级线程之间生效

---

## 2. 线程管理

### 线程创建

RT-Thread 提供静态和动态两种创建方式：

```c
/* ===== 动态创建（从堆分配栈和 TCB）===== */
rt_thread_t tid = rt_thread_create(
    "motor_ctrl",              // 线程名
    motor_ctrl_entry,          // 入口函数
    RT_NULL,                   // 入口参数
    1024,                      // 栈大小 (bytes)
    5,                         // 优先级 (数值越小越高)
    10                         // 时间片 (同优先级时才有意义)
);
if (tid != RT_NULL)
    rt_thread_startup(tid);    // 启动线程

/* ===== 静态创建（栈和 TCB 编译时分配）===== */
static struct rt_thread motor_thread;
static rt_uint8_t motor_stack[1024];

rt_thread_init(
    &motor_thread,             // 线程控制块
    "motor_ctrl",
    motor_ctrl_entry,
    RT_NULL,
    motor_stack,               // 静态栈
    sizeof(motor_stack),
    5, 10
);
rt_thread_startup(&motor_thread);
```

### 线程操作 API

```c
rt_thread_delete(tid);         // 删除动态线程（线程自己调用或其他线程调用）
rt_thread_detach(&thread);     // 脱离静态线程

rt_thread_suspend(tid);        // 挂起线程（不推荐直接调用，易死锁）
rt_thread_resume(tid);         // 恢复线程

rt_thread_yield();             // 让出 CPU 给同优先级线程
rt_thread_delay(RT_TICK_PER_SECOND);  // 延时 1 秒（让出 CPU）
rt_thread_mdelay(100);         // 延时 100ms（更直观）
```

### 线程状态迁移图

```
                    rt_thread_startup()
    [初始态] ─────────────────────────────→ [就绪态]
                                             │  ↑
                              调度器选中执行   │  │ 时间片到/被抢占/yield
                                             ↓  │
                                           [运行态]
                                             │
                         等待资源（信号量/      │
                         消息队列/延时等）      │
                                             ↓
                                           [阻塞态]
                                             │  ↑
                     rt_thread_suspend()     │  │ rt_thread_resume()
                                             ↓  │
                                           [挂起态]
                                             │
                     rt_thread_delete()       │
                     线程函数 return           ↓
                                           [关闭态]
```

### 优先级设置经验（11 线程 RoboMaster 场景）

```
优先级 0-1:  系统保留（idle 线程 = 最低优先级）
优先级 2-3:  电机控制线程（1ms 周期，实时性最高）
优先级 4-5:  IMU 采集线程、遥控器解析线程
优先级 6-8:  通信线程（CAN 收发、裁判系统）
优先级 9-12: 模式管理、Daemon 守护、UI 显示
优先级 15+:  日志打印、调试线程
```

> **面试要点**:
> - 静态创建不用堆，适合对内存确定性要求高的场景；动态创建更灵活
> - 线程栈大小要根据函数调用深度 + 局部变量 + 中断嵌套来估算
> - `rt_thread_suspend()` 不建议直接使用，应通过 IPC 机制让线程自然阻塞
> - 优先级分配原则：实时性要求越高，优先级数值越小

---

## 3. 线程同步

### 3.1 信号量

#### 二值信号量（Binary Semaphore）

最常用场景：**中断与线程之间的同步**。

```c
/* 创建二值信号量，初始值 0 */
rt_sem_t imu_sem = rt_sem_create("imu_sem", 0, RT_IPC_FLAG_PRIO);

/* ===== ISR 中释放 ===== */
void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin) {
    if (GPIO_Pin == IMU_INT_Pin) {
        rt_sem_release(imu_sem);   // 中断中通知线程
    }
}

/* ===== 线程中等待 ===== */
void imu_thread_entry(void *param) {
    while (1) {
        /* 阻塞等待信号量，直到 ISR 释放 */
        rt_sem_take(imu_sem, RT_WAITING_FOREVER);
        imu_read_data();           // 读取 IMU 数据
        imu_calculate_attitude();  // 姿态解算
    }
}
```

#### 计数信号量（Counting Semaphore）

适用场景：**资源计数**，如缓冲区可用个数。

```c
/* 初始值 = 可用资源数 */
rt_sem_t buf_sem = rt_sem_create("buf_sem", 5, RT_IPC_FLAG_PRIO);

/* 消费者：获取一个资源 */
rt_sem_take(buf_sem, RT_WAITING_FOREVER);   // count--

/* 生产者：归还一个资源 */
rt_sem_release(buf_sem);                     // count++
```

### 3.2 互斥量（Mutex）

互斥量与二值信号量的核心区别：**支持优先级继承，防止优先级反转**。

```c
rt_mutex_t motor_mutex = rt_mutex_create("motor_mtx", RT_IPC_FLAG_PRIO);

void motor_set_current(int16_t current) {
    rt_mutex_take(motor_mutex, RT_WAITING_FOREVER);  // 加锁
    /* ---- 临界区：操作共享的电机数据 ---- */
    motor_data.target_current = current;
    motor_data.updated = RT_TRUE;
    /* ---- 临界区结束 ---- */
    rt_mutex_release(motor_mutex);                    // 解锁
}
```

#### 优先级反转问题

```
场景：高(H)、中(M)、低(L) 三个线程

无优先级继承:
  L 持有 mutex ──→ M 就绪抢占 L ──→ H 就绪，需要 mutex
  结果: H 被 M 间接阻塞（反转！）

  时间 ─→  L运行 | M抢占L | M运行...| H等待（被M阻塞！）

有优先级继承 (RT-Thread mutex 默认支持):
  L 持有 mutex ──→ H 请求 mutex ──→ L 继承 H 的优先级
  结果: L 以高优先级运行，快速释放 mutex，H 立即获得 mutex

  时间 ─→  L运行 | H请求 | L(升为H级)运行 | L释放 | H获得mutex运行
```

### 3.3 事件集（Event）

适用场景：**一个线程等待多个事件的组合触发**。

```c
rt_event_t sys_event = rt_event_create("sys_evt", RT_IPC_FLAG_PRIO);

/* 定义事件标志位 */
#define EVT_IMU_READY    (1 << 0)
#define EVT_RC_READY     (1 << 1)
#define EVT_MOTOR_READY  (1 << 2)

/* ===== 各模块初始化完成后发送事件 ===== */
rt_event_send(sys_event, EVT_IMU_READY);    // IMU 初始化完成
rt_event_send(sys_event, EVT_RC_READY);     // 遥控器初始化完成
rt_event_send(sys_event, EVT_MOTOR_READY);  // 电机初始化完成

/* ===== 主控线程等待所有模块就绪 ===== */
rt_uint32_t recved;
rt_event_recv(
    sys_event,
    EVT_IMU_READY | EVT_RC_READY | EVT_MOTOR_READY,
    RT_EVENT_FLAG_AND | RT_EVENT_FLAG_CLEAR,  // AND: 全部满足才唤醒
    RT_WAITING_FOREVER,
    &recved
);
/* 所有模块就绪，开始控制循环 */

/* ===== OR 模式示例：任一事件触发 ===== */
rt_event_recv(
    sys_event,
    EVT_IMU_READY | EVT_RC_READY,
    RT_EVENT_FLAG_OR | RT_EVENT_FLAG_CLEAR,   // OR: 任一满足即唤醒
    100,   // 超时 100 tick
    &recved
);
```

### 同步机制对比

| 特性 | 信号量 | 互斥量 | 事件集 |
|------|--------|--------|--------|
| 优先级继承 | 不支持 | 支持 | 不支持 |
| 可在 ISR 中使用 | release 可以 | 不可以 | send 可以 |
| 递归持有 | 不支持 | 支持（嵌套锁） | 不适用 |
| 多事件组合 | 不支持 | 不支持 | AND/OR |
| 典型用途 | 中断同步/资源计数 | 互斥访问共享资源 | 多条件同步 |

> **面试要点**:
> - 信号量和互斥量的本质区别：互斥量有"所有权"概念（谁 take 谁 release），信号量没有
> - 优先级反转只用互斥量能解决，信号量不行
> - 事件集的 AND/OR 模式是 RTOS 面试高频考点
> - ISR 中只能用 release/send，不能用 take（会阻塞）

---

## 4. 线程通信

### 4.1 邮箱（Mailbox）

轻量级通信，每条消息固定 4 字节（一个指针大小），适合传递地址或简单数据。

```c
/* 创建邮箱，容量 16 封邮件 */
rt_mailbox_t rc_mb = rt_mb_create("rc_mb", 16, RT_IPC_FLAG_PRIO);

/* ===== 发送端（遥控器解析线程）===== */
static RC_Data_t rc_data;
rc_parse(&rc_data);
rt_mb_send(rc_mb, (rt_ubase_t)&rc_data);      // 发送指针

/* ===== 接收端（控制线程）===== */
rt_ubase_t value;
if (rt_mb_recv(rc_mb, &value, RT_WAITING_FOREVER) == RT_EOK) {
    RC_Data_t *p = (RC_Data_t *)value;         // 取出指针
    process_rc_command(p);
}
```

### 4.2 消息队列（Message Queue）

可传递可变长度的数据副本，比邮箱更通用，是实现发布/订阅模式的核心。

```c
/* 创建消息队列：每条消息最大 sizeof(Motor_Cmd_t) 字节，容量 8 条 */
rt_mq_t motor_mq = rt_mq_create(
    "motor_mq",
    sizeof(Motor_Cmd_t),    // 单条消息最大长度
    8,                       // 消息队列容量
    RT_IPC_FLAG_PRIO
);

/* ===== 发送端 ===== */
Motor_Cmd_t cmd = {
    .motor_id = 1,
    .target_speed = 5000,
    .target_angle = 180.0f
};
rt_mq_send(motor_mq, &cmd, sizeof(cmd));       // 拷贝数据到队列

/* ===== 接收端 ===== */
Motor_Cmd_t recv_cmd;
if (rt_mq_recv(motor_mq, &recv_cmd, sizeof(recv_cmd),
               RT_WAITING_FOREVER) == RT_EOK) {
    motor_execute(&recv_cmd);
}

/* ===== 紧急消息（插到队头）===== */
rt_mq_urgent(motor_mq, &emergency_cmd, sizeof(emergency_cmd));
```

### 通信机制对比表

| 特性 | 邮箱 | 消息队列 | 信号量 |
|------|------|----------|--------|
| 数据传递 | 4 字节（指针/整数） | 可变长度数据副本 | 无数据，仅通知 |
| 内存开销 | 小 | 中等 | 最小 |
| ISR 中发送 | 支持 | 支持 | 支持（release） |
| 数据安全 | 传指针需注意生命周期 | 自动拷贝，安全 | 不适用 |
| 紧急消息 | 不支持 | `rt_mq_urgent()` | 不适用 |
| 适用场景 | 传递指针/简单通知 | 结构化数据传输 | 事件通知/资源计数 |

> **面试要点**:
> - 邮箱传的是值（通常是指针），消息队列传的是数据副本
> - 邮箱传指针时要确保数据在接收方使用时仍然有效（生命周期问题）
> - 消息队列的 `rt_mq_urgent()` 可以插队，适合紧急指令
> - 发布/订阅模式通常基于消息队列实现

---

## 5. 内存管理

### 为什么嵌入式系统要用内存池

```
标准 malloc/free 的问题:
  ┌────┬──────┬────┬──────┬────┐
  │used│ free │used│ free │used│    ← 反复分配释放后产生碎片
  └────┴──────┴────┴──────┴────┘
  虽然总空闲内存够，但找不到连续的大块 → 分配失败！

内存池的解决方案:
  ┌──────┬──────┬──────┬──────┬──────┐
  │ 32B  │ 32B  │ 32B  │ 32B  │ 32B  │  ← 等大小块，无碎片
  └──────┴──────┴──────┴──────┴──────┘
  分配/释放时间确定 O(1)，适合实时系统
```

### RT-Thread 内存管理方式

**1. 小内存管理算法（mem）** -- 适合小于 1MB 的 MCU

```c
/* 系统默认的 malloc/free 封装 */
void *ptr = rt_malloc(128);
if (ptr) {
    rt_memset(ptr, 0, 128);
    /* 使用内存 */
    rt_free(ptr);
}

/* calloc: 分配并清零 */
void *buf = rt_calloc(10, sizeof(int));

/* realloc: 调整大小 */
ptr = rt_realloc(ptr, 256);
```

**2. SLAB 内存管理** -- 适合大内存系统（> 1MB）

**3. 内存池（mempool）** -- 固定大小块，零碎片

```c
/* 创建内存池：20 个块，每块 sizeof(Motor_Data_t) */
rt_mp_t motor_pool = rt_mp_create(
    "motor_mp",
    20,                         // 块数量
    sizeof(Motor_Data_t)        // 每块大小
);

/* 分配一个块（阻塞等待） */
Motor_Data_t *data = rt_mp_alloc(motor_pool, RT_WAITING_FOREVER);
if (data) {
    data->speed = 1000;
    data->angle = 90.0f;
    /* 使用完毕归还 */
    rt_mp_free(data);
}

/* 删除内存池 */
rt_mp_delete(motor_pool);
```

### 对比

| 管理方式 | 块大小 | 碎片 | 分配速度 | 适用场景 |
|----------|--------|------|----------|----------|
| 小内存算法 | 可变 | 有 | 不确定 | 通用分配 |
| SLAB | 可变 | 少 | 较快 | 大内存系统 |
| 内存池 | 固定 | 无 | O(1) 确定 | 实时系统高频分配 |

> **面试要点**:
> - 嵌入式用内存池的核心原因：**零碎片 + 分配时间确定**
> - 实时系统对"确定性"的要求高于对"灵活性"的要求
> - RT-Thread 根据系统资源自动选择内存管理算法
> - 内存池适合频繁分配/释放相同大小数据的场景（如消息结构体）

---

## 6. 定时器

### 软定时器 vs 硬定时器

```
硬定时器 (HARD_TIMER):
  SysTick ISR ──→ 检查定时器链表 ──→ 直接在 ISR 中执行回调
  特点: 精度高，但回调不能阻塞、不能调用阻塞 API

软定时器 (SOFT_TIMER):
  SysTick ISR ──→ 通知 timer 线程 ──→ timer 线程中执行回调
  特点: 可以调用部分系统 API，精度略低
```

### API 使用

```c
/* ===== 动态创建定时器 ===== */
rt_timer_t heartbeat_timer = rt_timer_create(
    "heartbeat",
    heartbeat_callback,             // 超时回调函数
    RT_NULL,                        // 回调参数
    rt_tick_from_millisecond(500),  // 超时时间 500ms
    RT_TIMER_FLAG_PERIODIC |        // 周期模式
    RT_TIMER_FLAG_SOFT_TIMER        // 软定时器
);
rt_timer_start(heartbeat_timer);

/* ===== 回调函数 ===== */
void heartbeat_callback(void *param) {
    /* 注意：硬定时器回调在中断上下文，不能阻塞 */
    rt_kprintf("heartbeat\n");
}

/* ===== 单次定时器 ===== */
rt_timer_t oneshot = rt_timer_create(
    "oneshot",
    oneshot_callback,
    RT_NULL,
    rt_tick_from_millisecond(3000),
    RT_TIMER_FLAG_ONE_SHOT |         // 单次模式
    RT_TIMER_FLAG_HARD_TIMER         // 硬定时器
);
rt_timer_start(oneshot);

/* ===== 其他操作 ===== */
rt_timer_stop(heartbeat_timer);      // 停止
rt_timer_control(heartbeat_timer,    // 修改超时时间
    RT_TIMER_CTRL_SET_TIME,
    &new_tick);
rt_timer_start(heartbeat_timer);     // 重新启动
rt_timer_delete(heartbeat_timer);    // 删除
```

### 对比

| 特性 | 硬定时器 | 软定时器 |
|------|----------|----------|
| 执行上下文 | 中断上下文 | timer 线程上下文 |
| 精度 | 高（SysTick 级） | 略低（受线程调度影响） |
| 回调限制 | 不能阻塞/调用阻塞 API | 可以调用部分阻塞 API |
| 配置宏 | 默认开启 | `RT_USING_TIMER_SOFT` |
| 适用场景 | 硬件看门狗喂狗、LED 闪烁 | 超时检测、心跳包 |

> **面试要点**:
> - 硬定时器在中断上下文执行，回调必须短小且不能阻塞
> - 软定时器在 timer 线程中执行，优先级可配置
> - `rt_tick_from_millisecond()` 将毫秒转换为系统 tick
> - 定时器精度取决于 `RT_TICK_PER_SECOND`（通常配 1000，即 1ms 一个 tick）

---

## 7. 设备框架

### RT-Thread I/O 设备模型

RT-Thread 的设备框架是其区别于 FreeRTOS 的核心特色之一。

```
  ┌─────────────────────────────────┐
  │          应用层 (APP)            │  rt_device_find / read / write
  ├─────────────────────────────────┤
  │        I/O 设备管理层            │  设备注册/查找/统一接口
  ├─────────────────────────────────┤
  │         设备驱动层               │  具体硬件操作 (HAL)
  ├─────────────────────────────────┤
  │         硬件外设                 │  UART, SPI, I2C, CAN...
  └─────────────────────────────────┘
```

### 设备操作统一接口

```c
/* ===== 统一的设备操作 API ===== */
rt_device_t dev;

dev = rt_device_find("uart1");              // 查找设备
rt_device_open(dev, RT_DEVICE_OFLAG_RDWR);  // 打开设备
rt_device_read(dev, 0, buf, size);          // 读数据
rt_device_write(dev, 0, buf, size);         // 写数据
rt_device_control(dev, cmd, arg);           // 控制命令
rt_device_close(dev);                       // 关闭设备

/* ===== 设置接收回调（常用于中断接收）===== */
rt_device_set_rx_indicate(dev, uart_rx_callback);

rt_err_t uart_rx_callback(rt_device_t dev, rt_size_t size) {
    /* 通常在此释放信号量通知接收线程 */
    rt_sem_release(uart_rx_sem);
    return RT_EOK;
}
```

### 设备驱动注册（BSP 层）

```c
/* 驱动开发者需要实现这些操作方法 */
static struct rt_device_ops can_ops = {
    .init    = can_dev_init,
    .open    = can_dev_open,
    .close   = can_dev_close,
    .read    = can_dev_read,
    .write   = can_dev_write,
    .control = can_dev_control,
};

/* 注册设备到系统 */
rt_device_register(&can_device, "can1", RT_DEVICE_FLAG_RDWR);
```

> **面试要点**:
> - RT-Thread 设备框架类似 Linux 的 VFS 思想：一切皆文件/设备
> - 应用层通过统一 API 操作设备，不需要知道底层硬件细节
> - `rt_device_set_rx_indicate()` 设置接收回调是中断驱动接收的标准做法
> - 设备框架是 RT-Thread 相比 FreeRTOS 的核心优势之一

---

## 8. 实战架构

### BSP-APP-TASK 三层架构

```
┌──────────────────────────────────────────────────┐
│                    TASK 层                         │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐          │
│  │ motor_task│ │ imu_task │ │ rc_task  │ ...×11   │
│  │ (1ms)    │ │ (1ms)    │ │ (10ms)   │          │
│  └────┬─────┘ └────┬─────┘ └────┬─────┘          │
│       │            │            │                 │
├───────┼────────────┼────────────┼─────────────────┤
│       │        APP 层（业务逻辑）  │                 │
│  ┌────┴─────┐ ┌────┴─────┐ ┌────┴─────┐          │
│  │ 电机控制  │ │ 姿态解算  │ │ 模式切换  │          │
│  │ PID 计算 │ │ 四元数    │ │ 状态机   │          │
│  └────┬─────┘ └────┬─────┘ └────┬─────┘          │
│       │            │            │                 │
├───────┼────────────┼────────────┼─────────────────┤
│       │        BSP 层（硬件抽象）  │                 │
│  ┌────┴─────┐ ┌────┴─────┐ ┌────┴─────┐          │
│  │ CAN 驱动 │ │ SPI 驱动 │ │ UART驱动 │          │
│  │ PWM 驱动 │ │ DMA 配置 │ │ GPIO    │          │
│  └──────────┘ └──────────┘ └──────────┘          │
└──────────────────────────────────────────────────┘
```

**分层原则**:
- **BSP 层**：只做硬件操作，不含业务逻辑。更换 MCU 只改此层
- **APP 层**：业务算法（PID、滤波、解算），不直接操作寄存器
- **TASK 层**：线程入口函数，负责调度节奏和模块间通信

### 发布/订阅消息队列实现思路

```
发布者不需要知道谁在订阅，订阅者不需要知道谁在发布

  [IMU 线程] ──publish──→ ┌──────────────┐ ──subscribe──→ [底盘控制]
                          │  Topic:       │ ──subscribe──→ [云台控制]
  [遥控器线程] ──publish──→ │  "imu_data"  │
                          │  "rc_data"   │ ──subscribe──→ [模式管理]
                          │  "motor_fb"  │
                          └──────────────┘
```

```c
/* ===== 简化的发布订阅实现 ===== */

/* 话题定义 */
typedef struct {
    const char *name;           // 话题名
    rt_mq_t     mq;            // 底层消息队列
    rt_uint16_t msg_size;      // 单条消息大小
} Topic_t;

/* 订阅者结构 */
typedef struct {
    Topic_t    *topic;          // 订阅的话题
    void       *last_data;      // 最近一次数据缓存
} Subscriber_t;

/* 发布数据 */
void topic_publish(Topic_t *topic, void *data) {
    rt_mq_send(topic->mq, data, topic->msg_size);
}

/* 订阅（阻塞等待新数据） */
rt_err_t topic_subscribe(Subscriber_t *sub, void *buf, rt_int32_t timeout) {
    return rt_mq_recv(sub->topic->mq, buf, sub->topic->msg_size, timeout);
}

/* ===== 使用示例 ===== */

/* IMU 线程发布姿态数据 */
void imu_task_entry(void *param) {
    IMU_Data_t imu;
    while (1) {
        rt_sem_take(imu_sem, RT_WAITING_FOREVER);
        imu_read_and_calc(&imu);
        topic_publish(&imu_topic, &imu);   // 发布
    }
}

/* 底盘控制线程订阅 */
void chassis_task_entry(void *param) {
    IMU_Data_t imu;
    while (1) {
        topic_subscribe(&chassis_imu_sub, &imu, RT_WAITING_FOREVER);
        chassis_pid_calc(&imu);
        motor_set_current(output);
    }
}
```

### Daemon 守护实现思路

```
每个关键模块注册一个 Daemon，定期检查模块是否存活

  ┌──────────┐   喂狗(更新计数)    ┌─────────────┐
  │ motor_task│ ───────────────→ │   Daemon     │
  │ imu_task  │ ───────────────→ │  Monitor     │
  │ rc_task   │ ───────────────→ │  Thread      │
  └──────────┘                   │              │
                                 │ 定期检查:     │
                                 │ 超时? → 报警  │
                                 │      → 重启  │
                                 └─────────────┘
```

```c
/* ===== Daemon 守护结构 ===== */
typedef struct {
    const char  *name;          // 模块名
    rt_uint32_t  reload_count;  // 超时阈值（tick）
    rt_uint32_t  counter;       // 递减计数器
    void       (*callback)(void); // 超时回调（报警/重启）
} Daemon_t;

static Daemon_t daemon_list[DAEMON_MAX_NUM];
static rt_uint8_t daemon_count = 0;

/* 注册守护对象 */
void daemon_register(const char *name, rt_uint32_t timeout_ms,
                     void (*callback)(void)) {
    Daemon_t *d = &daemon_list[daemon_count++];
    d->name = name;
    d->reload_count = rt_tick_from_millisecond(timeout_ms);
    d->counter = d->reload_count;
    d->callback = callback;
}

/* 模块喂狗（在模块线程循环中调用） */
void daemon_reload(const char *name) {
    for (int i = 0; i < daemon_count; i++) {
        if (rt_strcmp(daemon_list[i].name, name) == 0) {
            daemon_list[i].counter = daemon_list[i].reload_count;
            return;
        }
    }
}

/* Daemon 检测线程（低优先级，周期运行） */
void daemon_task_entry(void *param) {
    while (1) {
        for (int i = 0; i < daemon_count; i++) {
            if (daemon_list[i].counter > 0) {
                daemon_list[i].counter--;
            } else {
                /* 超时！执行回调 */
                rt_kprintf("[Daemon] %s timeout!\n", daemon_list[i].name);
                if (daemon_list[i].callback)
                    daemon_list[i].callback();
            }
        }
        rt_thread_mdelay(10);  // 10ms 检查一次
    }
}

/* ===== 使用示例 ===== */
/* 注册 */
daemon_register("motor", 50, motor_error_handler);   // 50ms 超时
daemon_register("imu",   100, imu_error_handler);    // 100ms 超时

/* 在各模块线程循环中喂狗 */
void motor_task_entry(void *param) {
    while (1) {
        motor_control_loop();
        daemon_reload("motor");    // 每次循环喂狗
        rt_thread_mdelay(1);
    }
}
```

> **面试要点**:
> - 三层架构的核心价值：解耦硬件与业务，便于移植和测试
> - 发布订阅的优势：发布者和订阅者完全解耦，新增模块只需订阅话题
> - Daemon 守护本质上是**软件看门狗**，比硬件看门狗粒度更细（模块级 vs 系统级）
> - 1ms 电机控制周期需要：高优先级 + 硬件定时器触发 + 最小化临界区

---

## 9. 与 FreeRTOS 对比

| 对比维度 | RT-Thread | FreeRTOS |
|----------|-----------|----------|
| **定位** | 物联网操作系统（完整版接近 Linux） | 轻量级实时内核 |
| **内核大小** | Nano 版约 3KB RAM；完整版更大 | 约 4-9KB ROM |
| **API 风格** | `rt_xxx_create/delete/take/release` | `xXxxCreate/Delete/Take/Give` |
| **线程/任务命名** | 线程 (Thread) | 任务 (Task) |
| **调度器** | 抢占式 + 时间片，256 优先级 | 抢占式 + 时间片，可配置优先级数 |
| **设备框架** | 完整的 I/O 设备模型 | 无（需自己封装） |
| **组件生态** | 丰富：FinSH, 文件系统, 网络协议栈, OTA | 基础内核 + 第三方库 (如 FreeRTOS+TCP) |
| **FinSH 调试** | 内置命令行终端 | 无（需第三方或自建） |
| **软件包管理** | Env 工具 + 在线软件包 | 无统一包管理 |
| **配置方式** | menuconfig (Kconfig) | FreeRTOSConfig.h 宏定义 |
| **商用许可** | Apache 2.0（完全免费商用） | MIT（完全免费商用） |
| **社区生态** | 中国生态强，文档中文友好 | 全球生态最大，AWS 维护 |
| **学习曲线** | 中等（组件多） | 较低（内核简单） |
| **适合场景** | 需要丰富组件的物联网产品 | 资源受限的纯实时控制 |

### 关键 API 对照

| 功能 | RT-Thread | FreeRTOS |
|------|-----------|----------|
| 创建线程/任务 | `rt_thread_create()` | `xTaskCreate()` |
| 延时 | `rt_thread_mdelay()` | `vTaskDelay()` |
| 信号量创建 | `rt_sem_create()` | `xSemaphoreCreateBinary()` |
| 信号量获取 | `rt_sem_take()` | `xSemaphoreTake()` |
| 互斥量创建 | `rt_mutex_create()` | `xSemaphoreCreateMutex()` |
| 消息队列发送 | `rt_mq_send()` | `xQueueSend()` |
| 消息队列接收 | `rt_mq_recv()` | `xQueueReceive()` |
| 定时器创建 | `rt_timer_create()` | `xTimerCreate()` |

> **面试要点**:
> - RT-Thread 完整版有设备框架、FinSH、文件系统等，是"小型 Linux"的定位
> - FreeRTOS 只是一个内核，组件需要自己集成
> - 选型关键：资源极受限选 FreeRTOS；需要丰富组件和快速开发选 RT-Thread
> - 两者商用都免费，许可证不是选型的核心因素

---

## 10. 面试高频题汇总

### Q1: RTOS 和裸机的核心区别是什么？什么时候该用 RTOS？

**答**: 核心区别是**任务调度方式**。裸机是顺序轮询，一个任务阻塞会影响所有任务；RTOS 通过抢占式调度保证高优先级任务及时响应。当系统有多个实时性要求不同的任务（如电机控制 1ms + 通信 10ms + UI 100ms）时，就应该用 RTOS。

### Q2: 什么是优先级反转？如何解决？

**答**: 低优先级线程持有锁时，被中优先级线程抢占，导致高优先级线程间接被中优先级阻塞。解决方案是**优先级继承**：当高优先级线程等待锁时，持有锁的低优先级线程临时提升到高优先级。RT-Thread 的互斥量（mutex）默认支持优先级继承。

### Q3: 互斥量和信号量有什么区别？

**答**: 三个核心区别：(1) 互斥量有所有权概念，谁 take 谁 release；信号量没有，任何线程都能 release。(2) 互斥量支持优先级继承，信号量不支持。(3) 互斥量支持递归锁（同一线程可多次 take），信号量不支持。互斥量用于"互斥访问"，信号量用于"同步通知"。

### Q4: 如何确定线程栈大小？

**答**: 考虑三个因素：(1) 函数调用链深度（每层约保存 R4-R11 + LR = 36B）；(2) 局部变量大小（特别是大数组）；(3) 中断嵌套时上下文保存（Cortex-M 每层约 64-100B）。实践中先设较大值，用 RT-Thread 的 `list_thread` 命令查看最大栈使用量，再预留 20%-30% 余量。

### Q5: 中断服务程序（ISR）中能调用哪些 RTOS API？

**答**: 只能调用不会阻塞的 API：`rt_sem_release()`、`rt_mq_send()`、`rt_mb_send()`、`rt_event_send()`。绝对不能调用会阻塞的：`rt_sem_take()`、`rt_mutex_take()`、`rt_mq_recv()`、`rt_thread_mdelay()` 等。原则是：**ISR 中只能"发"不能"收"**。

### Q6: 什么是上下文切换？开销有多大？

**答**: 上下文切换是保存当前线程的 CPU 寄存器（R0-R15, xPSR, 浮点寄存器）到其栈中，再从目标线程栈恢复寄存器的过程。Cortex-M4 上典型耗时 3-5us。RT-Thread 通过 PendSV 异常（最低优先级中断）实现，确保不会打断正在处理的硬件中断。

### Q7: 你的 11 个线程是怎么分配优先级的？

**答**（结合项目经验回答）: 电机控制线程最高优先级（1ms 周期，优先级 2-3），IMU 和遥控器解析次之（优先级 4-5），CAN 通信和裁判系统中等（优先级 6-8），模式管理和 Daemon 较低（优先级 9-12），日志打印最低。原则是：**控制回路 > 传感器采集 > 通信 > 管理 > 调试**。

### Q8: 发布/订阅模式相比直接函数调用有什么优势？

**答**: (1) **解耦**：发布者不需要知道有谁订阅，新增模块只需订阅话题，不改原有代码。(2) **一对多**：一份数据可以被多个模块同时使用（如 IMU 数据同时供底盘和云台使用）。(3) **异步**：发布者发完就走，不阻塞等待消费者处理。缺点是增加了消息队列的内存开销和微小延迟。

### Q9: 你的 Daemon 守护和硬件看门狗有什么区别？

**答**: 硬件看门狗只能监控**整个系统是否卡死**，粒度是系统级；Daemon 守护可以监控**每个模块是否正常运行**，粒度是模块级。例如电机控制线程卡死但通信线程正常，硬件看门狗可能不会触发（因为喂狗线程还活着），但 Daemon 能精确定位到电机模块异常并执行针对性恢复。实际项目中两者配合使用。

### Q10: RT-Thread 的设备框架有什么好处？

**答**: 核心好处是**统一接口、分离关注点**。应用层用 `rt_device_read/write` 操作所有设备，不关心底层是 UART/SPI/CAN。(1) 换硬件外设只改驱动层，应用层代码不变。(2) 类似 Linux 的设备模型，便于从 RT-Thread 过渡到 Linux 驱动开发。(3) 支持设备中断回调注册（`rt_device_set_rx_indicate`），方便实现中断驱动接收。

### Q11: 为什么电机控制要用 1ms 周期？如何保证？

**答**: 1ms 周期对应 1kHz 控制频率，满足电机电流环和速度环的带宽需求（PID 调参需要足够高的采样率）。保证方式：(1) 使用**硬件定时器中断**触发（不依赖 RTOS tick）；(2) 电机控制线程设为**最高优先级**；(3) **最小化临界区**，避免长时间关中断；(4) 用信号量做中断-线程同步，保证每次定时器到都能及时响应。

### Q12: 什么是死锁？如何避免？

**答**: 死锁是两个或多个线程互相等待对方持有的资源，导致永远阻塞。经典场景：线程 A 持有锁 1 等锁 2，线程 B 持有锁 2 等锁 1。避免方法：(1) **统一加锁顺序**（所有线程都先锁 1 再锁 2）；(2) **使用超时机制**（`rt_mutex_take` 设置超时而非永久等待）；(3) **尽量减少锁的使用**，用消息队列代替共享变量。

### Q13: 静态创建和动态创建线程有什么区别？分别在什么场景使用？

**答**: 静态创建在编译时分配栈和 TCB（线程控制块），动态创建在运行时从堆上分配。静态创建优点：(1) 不依赖动态内存管理；(2) 内存使用编译期可确定，不会出现运行时分配失败。动态创建优点：灵活，可以运行时决定是否创建。嵌入式实时系统中推荐**静态创建**，因为确定性更强。

### Q14: RT-Thread 的 FinSH 是什么？在项目中怎么用？

**答**: FinSH 是 RT-Thread 内置的命令行组件，通过串口提供交互式调试。可以运行时查看线程状态（`list_thread`）、查看信号量/队列状态（`list_sem`/`list_mq`）、调用导出的函数。在 RoboMaster 项目中，用 FinSH 实时查看 PID 参数、电机反馈数据、修改控制参数，大幅提升调试效率。

### Q15: 如果让你重新设计这个 11 线程架构，有什么可以改进的？

**答**（开放题，展示思考深度）: (1) 考虑将发布订阅改为**零拷贝**模式，用共享内存 + 读写锁替代消息队列拷贝，减少 1ms 控制回路中的数据搬运开销。(2) Daemon 守护增加**分级告警**（警告→降级运行→紧急停车），而非简单的超时报错。(3) 引入**状态机框架**统一管理系统模式切换，减少 if-else 嵌套。(4) 增加运行时性能监控（CPU 占用率、栈使用水位），用于生产环境的故障诊断。

---

> **最后提醒**: 面试中结合自己的 RoboMaster 项目经历回答，比如"在我们的步兵/英雄机器人中..."，这远比背概念有说服力。面试官问 RTOS 不是考你背 API，是看你**理解原理并能解决实际问题**的能力。

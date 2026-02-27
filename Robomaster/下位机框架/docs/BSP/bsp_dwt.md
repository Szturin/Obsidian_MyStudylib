# bsp_dwt

> DWT精确计时模块

#BSP #计时 #性能分析

---

## 概述

| 属性 | 值 |
|------|------|
| 头文件 | `bsp_dwt.h` |
| 源文件 | `bsp_dwt.c` |
| 依赖 | ARM CoreDebug |

DWT (Data Watchpoint and Trace) 是ARM Cortex-M内核提供的调试组件，本模块利用其CYCCNT计数器实现微秒级精确计时。

---

## 数据结构

### [[DWT_Time_t]]

DWT时间结构体

```c
typedef struct {
    uint32_t s;    // 秒
    uint16_t ms;   // 毫秒
    uint16_t us;   // 微秒
} DWT_Time_t;
```

---

## API 函数

### [[DWT_Init]]

初始化DWT计时器

```c
void DWT_Init(uint32_t CPU_Freq_mHz);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `CPU_Freq_mHz` | `uint32_t` | CPU频率(MHz) |

**使用示例**:
```c
// C板 (STM32F407) - 168MHz
DWT_Init(168);

// A板 (STM32F427) - 180MHz
DWT_Init(180);
```

**注意**: 必须在使用其他DWT函数前调用

---

### [[DWT_GetDeltaT]]

获取时间间隔（秒）

```c
float DWT_GetDeltaT(uint32_t *cnt_last);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `cnt_last` | `uint32_t*` | 上次计数值的指针(会被更新) |

**返回值**: `float` - 时间间隔(秒)

**使用示例**:
```c
static uint32_t last_count = 0;
float dt;

// 在控制循环中
dt = DWT_GetDeltaT(&last_count);  // 返回上次调用到现在的时间
// dt ≈ 0.001 (1ms)

// 用于PID计算
output = pid.Kp * error + pid.Ki * error * dt + pid.Kd * (error - last_error) / dt;
```

---

### [[DWT_GetDeltaT64]]

获取高精度时间间隔

```c
double DWT_GetDeltaT64(uint32_t *cnt_last);
```

**参数**: 同 [[DWT_GetDeltaT]]

**返回值**: `double` - 高精度时间间隔(秒)

**使用场景**: 需要更高精度的时间测量

---

### [[DWT_GetTimeline_s]]

获取系统运行时间（秒）

```c
float DWT_GetTimeline_s(void);
```

**返回值**: `float` - 从初始化开始的时间(秒)

**使用示例**:
```c
float uptime = DWT_GetTimeline_s();
LOGINFO("System uptime: %.2f seconds", uptime);
```

---

### [[DWT_GetTimeline_ms]]

获取系统运行时间（毫秒）

```c
float DWT_GetTimeline_ms(void);
```

**返回值**: `float` - 从初始化开始的时间(毫秒)

---

### [[DWT_GetTimeline_us]]

获取系统运行时间（微秒）

```c
uint64_t DWT_GetTimeline_us(void);
```

**返回值**: `uint64_t` - 从初始化开始的时间(微秒)

**使用示例**:
```c
uint64_t timestamp = DWT_GetTimeline_us();
// 用于精确时间戳记录
```

---

### [[DWT_Delay]]

精确延时

```c
void DWT_Delay(float Delay);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `Delay` | `float` | 延时时间(秒) |

**使用示例**:
```c
DWT_Delay(0.001f);  // 延时1ms
DWT_Delay(0.0001f); // 延时100us
```

**特点**:
- 不受中断开关影响
- 可在临界区使用
- 精度高于HAL_Delay

**注意**: 禁止在 `__disable_irq()` 和 `__enable_irq()` 之间使用 `HAL_Delay()`，应使用此函数

---

### [[DWT_SysTimeUpdate]]

更新系统时间轴

```c
void DWT_SysTimeUpdate(void);
```

**说明**:
- 被三个timeline函数自动调用
- 如果长时间不调用timeline函数，需手动调用以防CYCCNT溢出

---

## 宏定义

### TIME_ELAPSE

代码执行时间测量宏

```c
#define TIME_ELAPSE(dt, code)                    \
    do {                                          \
        float tstart = DWT_GetTimeline_s();       \
        code;                                     \
        dt = DWT_GetTimeline_s() - tstart;        \
        LOGINFO("[DWT] " #dt " = %f s\r\n", dt);  \
    } while (0)
```

**使用示例**:
```c
float execution_time;

TIME_ELAPSE(execution_time, {
    // 待测量的代码
    Complex_Calculation();
    Motor_Control();
});

// 输出: [DWT] execution_time = 0.000234 s
```

---

## 应用场景

### 1. PID控制周期计算

```c
static uint32_t pid_cnt = 0;

void PID_Task(void) {
    float dt = DWT_GetDeltaT(&pid_cnt);

    // 积分项
    integral += error * dt;

    // 微分项
    derivative = (error - last_error) / dt;

    output = Kp * error + Ki * integral + Kd * derivative;
}
```

### 2. 性能分析

```c
void Performance_Test(void) {
    float time_cost;

    TIME_ELAPSE(time_cost, {
        FFT_Calculate(data, 1024);
    });

    if (time_cost > 0.001f) {
        LOGWARNING("FFT took too long: %.3f ms", time_cost * 1000);
    }
}
```

### 3. 精确定时

```c
void Sensor_Read(void) {
    // 传感器需要10us稳定时间
    Sensor_Trigger();
    DWT_Delay(0.00001f);  // 10us
    uint16_t value = Sensor_ReadValue();
}
```

---

## 相关链接

- [[BSP层概览]] - BSP层总览
- [[pid]] - PID控制(使用DWT计时)
- [[HOME]] - 返回主页

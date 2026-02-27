# DWT_Init

> DWT计时器初始化

#函数 #DWT #计时 #BSP

---

## 函数原型

```c
void DWT_Init(uint32_t CPU_Freq_mHz);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `CPU_Freq_mHz` | `uint32_t` | 输入 | CPU主频(MHz) |

---

## 返回值

无

---

## 功能描述

初始化DWT(Data Watchpoint and Trace)计时器，使能CYCCNT计数器。DWT是ARM Cortex-M内核提供的精确计时功能。

---

## CPU频率参考

| 开发板 | CPU频率 | 参数值 |
|--------|---------|--------|
| RoboMaster C板 | 168MHz | 168 |
| RoboMaster A板 | 180MHz | 180 |

---

## 使用示例

```c
#include "bsp_dwt.h"

void System_Init(void) {
    // A板初始化，180MHz
    DWT_Init(180);

    LOGINFO("DWT initialized at 180MHz");
}
```

---

## 初始化时机

应在系统启动早期调用，在使用任何DWT相关函数之前：

```c
int main(void) {
    HAL_Init();
    SystemClock_Config();

    // 尽早初始化DWT
    DWT_Init(180);

    // 其他初始化...
}
```

---

## 注意事项

- 必须在使用其他DWT函数前调用
- 频率参数必须与实际CPU频率匹配
- 初始化后CYCCNT开始计数

---

## 相关链接

- [[bsp_dwt]] - DWT模块
- [[DWT_GetDeltaT]] - 获取时间差
- [[DWT_GetTimeline_s]] - 获取时间轴
- [[DWT_Delay]] - 精确延时
- [[DWT_Time_t]] - 时间结构体
- [[HOME]] - 返回主页

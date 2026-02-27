# DWT_GetDeltaT

> 获取时间差

#函数 #DWT #时间

---

## 函数原型

```c
float DWT_GetDeltaT(uint32_t *cnt_last);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `cnt_last` | `uint32_t*` | 输入/输出 | 上次计数值指针 |

---

## 返回值

| 类型 | 说明 |
|------|------|
| `float` | 距上次调用的时间差(秒) |

---

## 功能描述

计算从上次调用到本次调用的时间差，并更新计数值。用于精确测量时间间隔。

---

## 使用示例

```c
#include "bsp_dwt.h"

uint32_t last_count = 0;

// PID控制中使用
void Control_Loop(void) {
    // 获取控制周期
    float dt = DWT_GetDeltaT(&last_count);

    // 使用dt进行积分计算
    integral += error * dt;

    // 使用dt进行微分计算
    derivative = (error - last_error) / dt;
}

// 速度计算中使用
void Speed_Calculate(void) {
    static uint32_t speed_cnt = 0;

    float dt = DWT_GetDeltaT(&speed_cnt);

    // 计算角速度 (度/秒)
    float angular_speed = (current_angle - last_angle) / dt;
}
```

---

## 典型应用

1. **PID控制**: 计算积分和微分项
2. **速度测量**: 角度/位置变化率
3. **任务周期监测**: 检测任务执行周期
4. **性能分析**: 测量代码执行时间

---

## 注意事项

- 首次调用时返回值无意义，应丢弃
- `cnt_last` 需要保持持久化(static或全局)
- 精度取决于CPU频率

---

## 相关链接

- [[bsp_dwt]] - DWT模块
- [[DWT_GetTimeline_s]] - 获取绝对时间
- [[DWT_Delay]] - 精确延时
- [[HOME]] - 返回主页

# math

> 数学工具模块

#APP #数学 #工具

---

## 简介

数学工具模块提供常用的数学计算函数，如数值映射等。

---

## 头文件

```c
#include "math.h"
```

---

## 函数列表

| 函数 | 说明 | 原型 |
|------|------|------|
| [[map_int]] | 整数值线性映射 | `int map_int(int value, int from_min, int from_max, int to_min, int to_max)` |

---

## 函数详解

### map_int

将一个整数值从源范围线性映射到目标范围。

```c
int map_int(int value, int from_min, int from_max, int to_min, int to_max);
```

**参数说明:**

| 参数 | 类型 | 说明 |
|------|------|------|
| `value` | `int` | 输入值 |
| `from_min` | `int` | 源范围最小值 |
| `from_max` | `int` | 源范围最大值 |
| `to_min` | `int` | 目标范围最小值 |
| `to_max` | `int` | 目标范围最大值 |

**返回值:** 映射后的整数值

**计算公式:**
```
result = (value - from_min) * (to_max - to_min) / (from_max - from_min) + to_min
```

---

## 使用示例

```c
#include "math.h"

void Example(void) {
    // 将ADC值(0-4095)映射到角度(0-360)
    int adc_value = 2048;
    int angle = map_int(adc_value, 0, 4095, 0, 360);
    // angle = 180

    // 将遥控器值(-660~660)映射到电机目标速度(-3000~3000)
    int rc_value = 330;
    int motor_speed = map_int(rc_value, -660, 660, -3000, 3000);
    // motor_speed = 1500
}
```

---

## 典型应用场景

1. **遥控器数据转换**: 将遥控器通道值映射到电机控制范围
2. **传感器标定**: 将原始传感器值转换为物理量
3. **PWM占空比计算**: 将百分比转换为定时器计数值

---

## 相关链接

- [[pid]] - PID控制算法
- [[APP层概览]] - APP层概览
- [[HOME]] - 返回主页

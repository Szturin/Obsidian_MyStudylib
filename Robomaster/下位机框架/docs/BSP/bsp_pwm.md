# bsp_pwm

> PWM输出控制模块

#BSP #PWM #定时器

---

## 概述

| 属性 | 值 |
|------|------|
| 头文件 | `bsp_pwm.h` |
| 源文件 | `bsp_pwm.c` |
| 依赖 | STM32 HAL TIM |

PWM模块提供脉宽调制输出功能，主要用于蜂鸣器驱动。

---

## API 函数

### [[pwm_set_duty]]

设置PWM占空比

```c
void pwm_set_duty(float Duty);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `Duty` | `float` | 占空比(0.0 - 1.0) |

**使用示例**:
```c
pwm_set_duty(0.5f);  // 50%占空比
pwm_set_duty(0.0f);  // 关闭输出
pwm_set_duty(1.0f);  // 全开
```

---

### [[pwm_set_frequency]]

设置PWM频率

```c
void pwm_set_frequency(int Frequency);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `Frequency` | `int` | 频率(Hz) |

**使用示例**:
```c
pwm_set_frequency(1000);  // 1kHz
pwm_set_frequency(440);   // 440Hz (标准音A4)
```

---

## 应用：蜂鸣器控制

```c
#include "bsp_pwm.h"

// 播放指定频率的音符
void Buzzer_PlayNote(int frequency, int duration_ms) {
    pwm_set_frequency(frequency);
    pwm_set_duty(0.5f);
    rt_thread_mdelay(duration_ms);
    pwm_set_duty(0.0f);  // 停止
}

// 播放蜂鸣提示
void Buzzer_Beep(void) {
    Buzzer_PlayNote(1000, 100);  // 1kHz, 100ms
}
```

---

## 相关链接

- [[BSP层概览]] - BSP层总览
- [[buzzer_app]] - 蜂鸣器应用
- [[HOME]] - 返回主页

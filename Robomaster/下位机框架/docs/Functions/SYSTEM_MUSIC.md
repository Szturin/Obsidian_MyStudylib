# SYSTEM_MUSIC

> 系统启动音乐

#函数 #蜂鸣器 #音乐

---

## 函数原型

```c
void SYSTEM_MUSIC(void);
```

---

## 参数

无

---

## 返回值

无

---

## 功能描述

播放系统启动音乐，用于指示系统初始化完成。使用PWM驱动蜂鸣器发出音符序列。

---

## 使用示例

```c
#include "buzzer_app.h"

void System_Init_Complete(void) {
    // 初始化完成后播放启动音乐
    SYSTEM_MUSIC();

    LOGINFO("System ready!");
}
```

---

## 实现原理

```
音符序列:
NOTE_C4 → NOTE_E4 → NOTE_G4 → NOTE_C5
  Do        Mi        Sol       Do
 261Hz    329Hz     392Hz     523Hz
```

通过设置PWM频率和占空比产生不同音调。

---

## 依赖

- [[bsp_pwm]] - PWM驱动
- 需要配置蜂鸣器PWM引脚

---

## 相关链接

- [[buzzer_app]] - 蜂鸣器模块
- [[bsp_pwm]] - PWM驱动
- [[HOME]] - 返回主页

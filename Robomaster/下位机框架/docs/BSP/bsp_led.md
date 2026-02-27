# bsp_led

> LED状态指示模块

#BSP #LED #GPIO

---

## 概述

| 属性 | 值 |
|------|------|
| 头文件 | `bsp_led.h` |
| 源文件 | `bsp_led.c` |
| 依赖 | RT-Thread PIN |

LED模块用于系统运行状态指示。

---

## 引脚定义

```c
#define LED0_PIN    GET_PIN(F, 14)  // PF14
#define LED1_PIN    GET_PIN(E, 11)  // PE11
```

---

## API 函数

### [[RUNNING_LED_INIT]]

初始化运行指示灯

```c
void RUNNING_LED_INIT(void);
```

**功能**: 配置LED引脚为输出模式

**使用示例**:
```c
void System_Init(void) {
    RUNNING_LED_INIT();
    // LED就绪
}
```

---

## LED控制示例

```c
#include "bsp_led.h"

// 初始化
RUNNING_LED_INIT();

// 控制LED (RT-Thread API)
rt_pin_write(LED0_PIN, PIN_LOW);   // LED0亮
rt_pin_write(LED0_PIN, PIN_HIGH);  // LED0灭

rt_pin_write(LED1_PIN, PIN_LOW);   // LED1亮
rt_pin_write(LED1_PIN, PIN_HIGH);  // LED1灭

// 闪烁线程示例
void led_thread_entry(void *param) {
    while (1) {
        rt_pin_write(LED0_PIN, PIN_LOW);
        rt_thread_mdelay(80);
        rt_pin_write(LED0_PIN, PIN_HIGH);
        rt_thread_mdelay(80);
    }
}
```

---

## 状态指示约定

| LED状态 | 含义 |
|---------|------|
| LED0 快闪 | 系统正常运行 |
| LED1 快闪 | 通信正常 |
| LED0 常亮 | 系统异常 |
| 全灭 | 系统死机 |

---

## 相关链接

- [[BSP层概览]] - BSP层总览
- [[bsp_board_power]] - 板载电源
- [[HOME]] - 返回主页

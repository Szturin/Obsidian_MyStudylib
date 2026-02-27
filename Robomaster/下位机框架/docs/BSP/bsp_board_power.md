# bsp_board_power

> 板载电源管理模块

#BSP #电源 #GPIO

---

## 概述

| 属性 | 值 |
|------|------|
| 头文件 | `bsp_board_power.h` |
| 源文件 | `bsp_board_power.c` |
| 依赖 | RT-Thread PIN |

板载电源模块控制RoboMaster A板的4路24V输出，用于给电机、传感器等外设供电。

---

## 引脚定义

```c
#define POWER_1    GET_PIN(H, 2)   // PH2 - 24V输出1
#define POWER_2    GET_PIN(H, 3)   // PH3 - 24V输出2
#define POWER_3    GET_PIN(H, 4)   // PH4 - 24V输出3
#define POWER_4    GET_PIN(H, 5)   // PH5 - 24V输出4
```

---

## API 函数

### [[BOARD_POWER_INIT]]

初始化板载24V电源输出

```c
void BOARD_POWER_INIT(void);
```

**功能**:
- 配置电源控制引脚为输出模式
- 默认开启所有电源输出

**使用示例**:
```c
int main(void) {
    // HAL初始化...

    BOARD_POWER_INIT();  // 开启24V输出

    // 应用初始化...
}
```

---

## 电源控制示例

```c
#include "bsp_board_power.h"

// 初始化
BOARD_POWER_INIT();

// 控制单路电源
rt_pin_write(POWER_1, PIN_HIGH);  // 开启电源1
rt_pin_write(POWER_1, PIN_LOW);   // 关闭电源1

// 关闭所有电源（紧急停止）
void Emergency_PowerOff(void) {
    rt_pin_write(POWER_1, PIN_LOW);
    rt_pin_write(POWER_2, PIN_LOW);
    rt_pin_write(POWER_3, PIN_LOW);
    rt_pin_write(POWER_4, PIN_LOW);
}

// 开启所有电源
void Power_Enable_All(void) {
    rt_pin_write(POWER_1, PIN_HIGH);
    rt_pin_write(POWER_2, PIN_HIGH);
    rt_pin_write(POWER_3, PIN_HIGH);
    rt_pin_write(POWER_4, PIN_HIGH);
}
```

---

## 电源分配建议

| 电源通道 | 建议用途 | 典型负载 |
|----------|----------|----------|
| POWER_1 | 底盘电机 | M3508 x4 |
| POWER_2 | 云台电机 | GM6020 x2 |
| POWER_3 | 发射机构 | M2006/M3508 |
| POWER_4 | 传感器/其他 | IMU, 视觉 |

---

## 注意事项

- 上电顺序：先初始化GPIO，再开启电源
- 掉电保护：检测到异常时应立即关闭电源
- 负载限制：单路最大电流参考A板手册

---

## 相关链接

- [[BSP层概览]] - BSP层总览
- [[bsp_led]] - LED指示
- [[HOME]] - 返回主页

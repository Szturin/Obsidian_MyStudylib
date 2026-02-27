# BSP 层概览

> Board Support Package - 板级支持包

#BSP #硬件抽象

---

## 简介

BSP层是硬件抽象层，封装了STM32的底层外设驱动，为上层应用提供统一的硬件接口。

## 模块列表

```dataview
TABLE file.ctime as 创建时间
FROM "docs/BSP"
SORT file.name ASC
```

---

## 模块详情

### [[bsp_can]] - CAN总线通信
- 支持CAN1/CAN2双总线
- 最多16个CAN设备注册
- 回调函数机制
- **核心函数**: [[CANRegister]], [[CANTransmit]], [[CANSetDLC]]

### [[bsp_uart]] - UART串口通信
- 支持阻塞/中断/DMA三种模式
- 格式化打印输出
- 日志分级系统
- **核心函数**: [[USARTSend]], [[my_printf]]

### [[bsp_dwt]] - DWT精确计时
- 微秒级精度
- 支持时间间隔测量
- 代码执行时间分析
- **核心函数**: [[DWT_Init]], [[DWT_GetDeltaT]], [[DWT_Delay]]

### [[bsp_pwm]] - PWM输出控制
- 占空比/频率可调
- 用于蜂鸣器驱动
- **核心函数**: [[pwm_set_duty]], [[pwm_set_frequency]]

### [[bsp_led]] - LED状态指示
- 双LED支持
- RT-Thread GPIO接口
- **核心函数**: [[RUNNING_LED_INIT]]

### [[bsp_board_power]] - 板载电源管理
- 4路24V输出控制
- **核心函数**: [[BOARD_POWER_INIT]]

---

## 依赖关系

```mermaid
graph TD
    A[bsp_can] --> B[STM32 HAL CAN]
    C[bsp_uart] --> D[STM32 HAL UART]
    E[bsp_dwt] --> F[ARM CoreDebug]
    G[bsp_pwm] --> H[STM32 HAL TIM]
    I[bsp_led] --> J[RT-Thread PIN]
    K[bsp_board_power] --> J
```

---

## 使用示例

```c
#include "bsp_system.h"

void BSP_Init(void) {
    // 初始化板载电源
    BOARD_POWER_INIT();

    // 初始化LED
    RUNNING_LED_INIT();

    // 初始化DWT计时器 (180MHz for A板)
    DWT_Init(180);
}
```

---

## 相关链接

- [[APP层概览]] - 上层应用模块
- [[HOME]] - 返回主页

# DWT_Delay

> DWT精确延时

#函数 #DWT #延时

---

## 函数原型

```c
void DWT_Delay(float Delay);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `Delay` | `float` | 输入 | 延时时间(秒) |

---

## 返回值

无

---

## 功能描述

使用DWT计数器实现精确的阻塞延时，精度可达微秒级。

---

## 使用示例

```c
#include "bsp_dwt.h"

void Sensor_Read(void) {
    // 发送读取命令
    Sensor_SendCmd(READ_CMD);

    // 等待100微秒
    DWT_Delay(0.0001f);

    // 读取数据
    uint8_t data = Sensor_ReadData();
}

void Timing_Critical_Operation(void) {
    // 精确等待1毫秒
    DWT_Delay(0.001f);

    // 执行时间敏感操作
    GPIO_Set(HIGH);

    // 等待10微秒
    DWT_Delay(0.00001f);

    GPIO_Set(LOW);
}
```

---

## 延时参数参考

| 时间 | 参数值 |
|------|--------|
| 1微秒 | 0.000001f |
| 10微秒 | 0.00001f |
| 100微秒 | 0.0001f |
| 1毫秒 | 0.001f |
| 10毫秒 | 0.01f |
| 100毫秒 | 0.1f |
| 1秒 | 1.0f |

---

## 与RTOS延时对比

| 特性 | DWT_Delay | rt_thread_mdelay |
|------|-----------|------------------|
| 精度 | 微秒级 | 毫秒级 |
| 类型 | 阻塞/忙等 | 阻塞/释放CPU |
| 适用场景 | 短延时/时序关键 | 长延时/任务间 |
| CPU占用 | 高 | 低 |

---

## 注意事项

- 阻塞方式延时，会占用CPU
- 不适合长时间延时
- 在中断中使用需谨慎
- 优先使用RTOS延时函数

---

## 相关链接

- [[bsp_dwt]] - DWT模块
- [[DWT_GetDeltaT]] - 获取时间差
- [[DWT_GetTimeline_s]] - 获取绝对时间
- [[HOME]] - 返回主页

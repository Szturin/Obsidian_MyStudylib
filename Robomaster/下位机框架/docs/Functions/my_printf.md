# my_printf

> 格式化串口打印

#函数 #UART #调试 #BSP

---

## 函数原型

```c
int my_printf(UART_HandleTypeDef *huart, const char *format, ...);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `huart` | `UART_HandleTypeDef*` | 输入 | UART句柄 |
| `format` | `const char*` | 输入 | 格式化字符串 |
| `...` | 可变参数 | 输入 | 格式化参数 |

---

## 返回值

| 类型 | 说明 |
|------|------|
| `int` | 发送的字符数 |

---

## 功能描述

类似标准库`printf`的串口打印函数，支持格式化输出，内部使用256字节缓冲区。

---

## 日志宏定义

基于`my_printf`封装的便捷日志宏（默认使用huart2）：

```c
#define LOGPRINT(format, ...)   my_printf(&huart2, "" format "\r\n", ##__VA_ARGS__)
#define LOGINFO(format, ...)    my_printf(&huart2, "[INFO] " format "\r\n", ##__VA_ARGS__)
#define LOGERROR(format, ...)   my_printf(&huart2, "[ERROR] " format "\r\n", ##__VA_ARGS__)
#define LOGWARNING(format, ...) my_printf(&huart2, "[WARNING] " format "\r\n", ##__VA_ARGS__)
```

---

## 使用示例

```c
#include "bsp_uart.h"

void Debug_Output(void) {
    // 直接使用my_printf
    my_printf(&huart2, "Motor speed: %d rpm\r\n", motor_speed);

    // 使用日志宏（推荐）
    LOGINFO("System initialized");
    LOGWARNING("Battery low: %.2fV", battery_voltage);
    LOGERROR("Motor %d offline!", motor_id);

    // 打印变量
    float angle = 45.5f;
    int count = 100;
    LOGPRINT("Angle: %.2f, Count: %d", angle, count);
}
```

---

## 格式化说明符

| 说明符 | 类型 | 示例 |
|--------|------|------|
| `%d` | 整数 | `LOGPRINT("%d", 123)` |
| `%f` | 浮点数 | `LOGPRINT("%.2f", 3.14)` |
| `%s` | 字符串 | `LOGPRINT("%s", "hello")` |
| `%x` | 十六进制 | `LOGPRINT("0x%X", 0xFF)` |
| `%u` | 无符号整数 | `LOGPRINT("%u", 255)` |

---

## 注意事项

- 内部缓冲区256字节，超长字符串会截断
- 默认使用huart2，可修改宏定义更改
- 在中断中使用需谨慎

---

## 相关链接

- [[bsp_uart]] - UART模块
- [[USARTSend]] - UART发送
- [[HOME]] - 返回主页

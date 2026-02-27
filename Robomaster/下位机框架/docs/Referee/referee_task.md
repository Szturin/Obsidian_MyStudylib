# referee_task

> 裁判系统任务模块

#TASK #裁判系统 #UI #交互

---

## 简介

裁判系统任务模块负责裁判系统UI绘制和多机通信的任务调度。

---

## 头文件

```c
#include "referee_task.h"
```

---

## 数据结构

### ui_event_e

UI事件结构体。

```c
typedef struct {
    uint8_t refresh_flag;  // 刷新标志
    float pitch;           // Pitch角度
} ui_event_e;
```

| 成员 | 类型 | 说明 |
|------|------|------|
| `refresh_flag` | `uint8_t` | UI需要刷新标志 |
| `pitch` | `float` | 当前Pitch角度值 |

---

## 函数列表

| 函数 | 说明 |
|------|------|
| [[UITaskInit]] | 初始化UI任务 |
| [[MyUIInit]] | 用户UI初始化 |
| [[UITask]] | UI主任务 |
| [[UI_event_callback]] | UI事件回调 |
| [[UI_CMD]] | 获取UI命令 |

---

## 函数详解

### UITaskInit

初始化裁判系统交互任务。

```c
referee_info_t *UITaskInit(UART_HandleTypeDef *referee_usart_handle,
                            Referee_Interactive_info_t *UI_data);
```

**参数:**

| 参数 | 类型 | 说明 |
|------|------|------|
| `referee_usart_handle` | `UART_HandleTypeDef*` | 裁判系统UART句柄 |
| `UI_data` | `Referee_Interactive_info_t*` | UI交互数据指针 |

**返回值:** [[referee_info_t]] 裁判系统信息指针

---

### MyUIInit

用户自定义UI初始化，在referee task之前调用。

```c
void MyUIInit(void);
```

**说明:** 应在freertos.c中添加调用

---

### UITask

裁判系统交互主任务。

```c
void UITask(void);
```

**功能:**
- UI图形绘制刷新
- 多机通信数据发送

---

### UI_event_callback

UI事件回调函数。

```c
void UI_event_callback(void);
```

**说明:** 用于触发UI刷新事件

---

### UI_CMD

获取UI命令数据。

```c
Referee_Interactive_info_t *UI_CMD(void);
```

**返回值:** UI交互信息指针

---

## 使用示例

```c
#include "referee_task.h"

// 系统初始化
void System_Init(void) {
    // 初始化UI
    MyUIInit();

    // 初始化UI任务
    referee_info_t *ref = UITaskInit(&huart3, &ui_data);
}

// RT-Thread线程入口
void referee_thread_entry(void *param) {
    while (1) {
        UITask();
        rt_thread_mdelay(10);
    }
}
```

---

## 任务流程

```
MyUIInit() ──> UITaskInit() ──> UITask()循环
                                    │
                    ┌───────────────┼───────────────┐
                    ▼               ▼               ▼
              静态UI绘制      动态UI刷新      多机通信
             (初始化时)       (周期性)        (按需)
```

---

## 相关链接

- [[rm_referee]] - 裁判系统主模块
- [[referee_UI]] - UI绘制模块
- [[referee_protocol]] - 裁判系统协议
- [[裁判系统概览]] - 裁判系统概览
- [[HOME]] - 返回主页

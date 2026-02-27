# CMD_Publish

> 发布消息到消息队列

#函数 #消息队列 #通信

---

## 函数原型

```c
rt_err_t CMD_Publish(const char *mq_name, const void *msg, size_t msg_size);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `mq_name` | `const char*` | 输入 | 消息队列名称 |
| `msg` | `const void*` | 输入 | 消息数据指针 |
| `msg_size` | `size_t` | 输入 | 消息大小(字节) |

---

## 返回值

| 值 | 说明 |
|------|------|
| `RT_EOK` | 发布成功 |
| 其他 | 发布失败 |

---

## 功能描述

将消息数据发布到指定名称的消息队列，供订阅者接收。

---

## 使用示例

```c
#include "message_queue.h"
#include "chassis_task.h"

void CMD_Task(void) {
    // 准备底盘命令
    Chassis_Command_s cmd = {
        .vx = 1.0f,
        .vy = 0.0f,
        .wz = 0.0f,
        .mode = CHASSIS_FREE,
    };

    // 发布到消息队列
    rt_err_t ret = CMD_Publish("chassis_cmd", &cmd, sizeof(cmd));

    if (ret != RT_EOK) {
        LOGERROR("Publish failed!");
    }
}
```

---

## 前置条件

消息队列必须先通过 [[CMD_RegisterTopicQueue]] 注册：

```c
// 初始化时注册
CMD_RegisterTopicQueue("chassis_cmd", sizeof(Chassis_Command_s), 10);
```

---

## 注意事项

- 消息大小必须与注册时一致
- 队列满时会覆盖旧消息
- 非阻塞操作

---

## 相关链接

- [[message_queue]] - 消息队列模块
- [[CMD_Subscribe]] - 订阅函数
- [[CMD_RegisterTopicQueue]] - 注册函数
- [[HOME]] - 返回主页

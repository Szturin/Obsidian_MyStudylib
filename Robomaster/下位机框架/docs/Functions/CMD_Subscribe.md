# CMD_Subscribe

> 从消息队列订阅消息

#函数 #消息队列 #通信

---

## 函数原型

```c
rt_err_t CMD_Subscribe(const char *mq_name, void *msg, uint32_t timeout);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `mq_name` | `const char*` | 输入 | 消息队列名称 |
| `msg` | `void*` | 输出 | 接收缓存指针 |
| `timeout` | `uint32_t` | 输入 | 超时时间(ms) |

---

## 返回值

| 值 | 说明 |
|------|------|
| `RT_EOK` | 接收成功 |
| `RT_ETIMEOUT` | 超时无消息 |
| 其他 | 错误 |

---

## 功能描述

从指定消息队列接收消息，支持超时等待。

---

## 使用示例

```c
#include "message_queue.h"
#include "chassis_task.h"

void Chassis_Task(void) {
    Chassis_Command_s cmd;

    while (1) {
        // 订阅消息，超时100ms
        rt_err_t ret = CMD_Subscribe("chassis_cmd", &cmd, 100);

        if (ret == RT_EOK) {
            // 收到消息，执行控制
            Chassis_SetSpeed(cmd.vx, cmd.vy, cmd.wz);
            Chassis_SetMode(cmd.mode);
        } else if (ret == RT_ETIMEOUT) {
            // 超时，安全处理
            LOGWARNING("Chassis cmd timeout!");
            Chassis_Stop();
        }

        rt_thread_mdelay(5);
    }
}
```

---

## 超时参数

| 值 | 行为 |
|------|------|
| 0 | 非阻塞，立即返回 |
| >0 | 等待指定毫秒 |
| RT_WAITING_FOREVER | 永久等待 |

---

## 注意事项

- 超时时间应小于控制周期
- 超时时应有安全处理
- 消息大小必须与注册时一致

---

## 相关链接

- [[message_queue]] - 消息队列模块
- [[CMD_Publish]] - 发布函数
- [[CMD_RegisterTopicQueue]] - 注册函数
- [[HOME]] - 返回主页

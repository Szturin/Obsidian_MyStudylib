# CMD_RegisterTopicQueue

> 注册消息队列主题

#函数 #消息队列 #通信

---

## 函数原型

```c
rt_err_t CMD_RegisterTopicQueue(const char *mq_name, uint16_t msg_size, uint8_t msg_num);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `mq_name` | `const char*` | 输入 | 消息队列名称 |
| `msg_size` | `uint16_t` | 输入 | 单条消息大小(字节) |
| `msg_num` | `uint8_t` | 输入 | 消息队列容量(条数) |

---

## 返回值

| 值 | 说明 |
|------|------|
| `RT_EOK` | 注册成功 |
| 其他 | 错误码 |

---

## 功能描述

创建并注册一个命名消息队列，用于任务间的发布-订阅通信。

---

## 使用示例

```c
#include "message_queue.h"

// 定义命令结构体
typedef struct {
    float vx, vy, wz;
    uint8_t mode;
} Chassis_Command_s;

typedef struct {
    float yaw, pitch;
    uint8_t mode;
} Gimbal_Command_s;

void Message_Queue_Init(void) {
    // 注册底盘命令队列
    CMD_RegisterTopicQueue("chassis_cmd",
                           sizeof(Chassis_Command_s),
                           5);  // 缓存5条消息

    // 注册云台命令队列
    CMD_RegisterTopicQueue("gimbal_cmd",
                           sizeof(Gimbal_Command_s),
                           5);

    // 注册发射命令队列
    CMD_RegisterTopicQueue("shoot_cmd",
                           sizeof(Shoot_Command_s),
                           3);
}
```

---

## 命名规范建议

| 队列名称 | 用途 |
|----------|------|
| `chassis_cmd` | 底盘控制命令 |
| `gimbal_cmd` | 云台控制命令 |
| `shoot_cmd` | 发射控制命令 |
| `robot_status` | 机器人状态 |
| `vision_data` | 视觉数据 |

---

## 注意事项

- 队列名称必须唯一
- `msg_size` 应与后续发布/订阅的数据大小一致
- `msg_num` 根据发布频率和订阅处理速度确定
- 应在系统初始化阶段调用

---

## 相关链接

- [[message_queue]] - 消息队列模块
- [[CMD_Publish]] - 发布函数
- [[CMD_Subscribe]] - 订阅函数
- [[HOME]] - 返回主页

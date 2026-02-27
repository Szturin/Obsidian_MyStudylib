# message_queue

> 消息队列模块

#APP #通信 #RTOS #发布订阅

---

## 概述

| 属性 | 值 |
|------|------|
| 头文件 | `message_queue.h` |
| 源文件 | `message_queue.c` |
| 位置 | `RM_APP/message_queue/` |
| 依赖 | RT-Thread |

消息队列模块实现了基于RT-Thread的发布-订阅通信机制，用于任务间解耦通信。

---

## 设计模式

```mermaid
graph LR
    subgraph 发布者
        CMD[cmd_task]
        RC[remote]
    end

    subgraph 消息队列
        Q1[chassis_cmd]
        Q2[gimbal_cmd]
        Q3[shoot_cmd]
    end

    subgraph 订阅者
        CHS[chassis_task]
        GMB[gimbal_task]
        SHT[shoot_task]
    end

    CMD --> Q1
    CMD --> Q2
    CMD --> Q3
    RC --> Q1
    Q1 --> CHS
    Q2 --> GMB
    Q3 --> SHT
```

---

## 数据结构

### [[MsgQueueManager_t]]

消息队列管理结构

```c
typedef struct {
    rt_mq_t mq;                          // RT-Thread消息队列句柄
    size_t msg_size;                     // 单条消息大小
    size_t queue_size;                   // 队列容量
    char mq_name[MAX_MSG_NAME_LENGTH];   // 队列名称
    int is_subscribed;                   // 订阅状态
} MsgQueueManager_t;
```

---

## 常量定义

```c
#define MAX_MQ_COUNT 50           // 最大消息队列数量
#define MAX_MSG_NAME_LENGTH 100   // 队列名称最大长度
```

---

## API 函数

### [[CMD_Init]]

初始化消息队列系统

```c
void CMD_Init(void);
```

**功能**: 初始化消息队列管理器

**调用时机**: 系统初始化阶段，其他模块之前

---

### [[CMD_RegisterTopicQueue]]

注册消息主题

```c
rt_err_t CMD_RegisterTopicQueue(const char *mq_name,
                                 size_t msg_size,
                                 size_t queue_size);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `mq_name` | `const char*` | 队列名称(唯一标识) |
| `msg_size` | `size_t` | 单条消息大小(字节) |
| `queue_size` | `size_t` | 队列容量(消息数) |

**返回值**: `rt_err_t` - RT_EOK成功，其他失败

**示例**:
```c
// 注册底盘命令队列
CMD_RegisterTopicQueue("chassis_cmd",
                       sizeof(Chassis_Command_s),
                       10);

// 注册云台命令队列
CMD_RegisterTopicQueue("gimbal_cmd",
                       sizeof(Gimbal_Command_s),
                       10);
```

---

### [[CMD_Publish]]

发布消息到指定主题

```c
rt_err_t CMD_Publish(const char *mq_name,
                     const void *msg,
                     size_t msg_size);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `mq_name` | `const char*` | 队列名称 |
| `msg` | `const void*` | 消息数据指针 |
| `msg_size` | `size_t` | 消息大小 |

**返回值**: `rt_err_t` - RT_EOK成功

**示例**:
```c
void CMD_Task(void) {
    Chassis_Command_s cmd = {
        .vx = rc->ch1 * 0.001f,
        .vy = rc->ch2 * 0.001f,
        .wz = rc->ch4 * 0.01f,
        .mode = CHASSIS_FREE,
    };

    CMD_Publish("chassis_cmd", &cmd, sizeof(cmd));
}
```

---

### [[CMD_Subscribe]]

从指定主题订阅消息

```c
rt_err_t CMD_Subscribe(const char *mq_name,
                       void *msg,
                       uint32_t timeout);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `mq_name` | `const char*` | 队列名称 |
| `msg` | `void*` | 接收缓存指针 |
| `timeout` | `uint32_t` | 超时时间(ms) |

**返回值**: `rt_err_t` - RT_EOK成功，RT_ETIMEOUT超时

**示例**:
```c
void Chassis_Task(void) {
    Chassis_Command_s cmd;

    // 阻塞等待消息，超时100ms
    if (CMD_Subscribe("chassis_cmd", &cmd, 100) == RT_EOK) {
        // 处理命令
        Chassis_Control(&cmd);
    } else {
        // 超时处理
        Chassis_Stop();
    }
}
```

---

## 使用流程

```mermaid
graph TD
    A[CMD_Init] --> B[CMD_RegisterTopicQueue]
    B --> C[发布者/订阅者就绪]

    subgraph 发布者线程
        D[准备消息] --> E[CMD_Publish]
    end

    subgraph 订阅者线程
        F[CMD_Subscribe] --> G{收到消息?}
        G -->|是| H[处理消息]
        G -->|否| I[超时处理]
        H --> F
        I --> F
    end

    C --> D
    C --> F
```

---

## 完整示例

### 系统初始化

```c
void System_Init(void) {
    // 初始化消息队列系统
    CMD_Init();

    // 注册所有主题
    CMD_RegisterTopicQueue("chassis_cmd", sizeof(Chassis_Command_s), 10);
    CMD_RegisterTopicQueue("gimbal_cmd", sizeof(Gimbal_Command_s), 10);
    CMD_RegisterTopicQueue("shoot_cmd", sizeof(Shoot_Command_s), 10);
}
```

### 命令发布（cmd_task）

```c
void CMD_Task_Entry(void *param) {
    Chassis_Command_s chassis_cmd;
    Gimbal_Command_s gimbal_cmd;
    Shoot_Command_s shoot_cmd;

    while (1) {
        // 解析遥控器数据
        Parse_RC_Data(&chassis_cmd, &gimbal_cmd, &shoot_cmd);

        // 发布到各主题
        CMD_Publish("chassis_cmd", &chassis_cmd, sizeof(chassis_cmd));
        CMD_Publish("gimbal_cmd", &gimbal_cmd, sizeof(gimbal_cmd));
        CMD_Publish("shoot_cmd", &shoot_cmd, sizeof(shoot_cmd));

        rt_thread_mdelay(5);
    }
}
```

### 命令订阅（chassis_task）

```c
void Chassis_Task_Entry(void *param) {
    Chassis_Command_s cmd;

    while (1) {
        // 订阅底盘命令
        rt_err_t ret = CMD_Subscribe("chassis_cmd", &cmd, 100);

        if (ret == RT_EOK) {
            // 执行控制
            Chassis_SetSpeed(cmd.vx, cmd.vy, cmd.wz);
            Chassis_SetMode(cmd.mode);
        } else {
            // 通信超时，安全处理
            LOGWARNING("Chassis cmd timeout!");
            Chassis_Stop();
        }

        rt_thread_mdelay(5);
    }
}
```

---

## 主题命名约定

| 主题名 | 消息类型 | 说明 |
|--------|----------|------|
| `chassis_cmd` | `Chassis_Command_s` | 底盘控制命令 |
| `gimbal_cmd` | `Gimbal_Command_s` | 云台控制命令 |
| `shoot_cmd` | `Shoot_Command_s` | 发射控制命令 |

---

## 优势

1. **解耦**: 发布者和订阅者不直接依赖
2. **异步**: 非阻塞通信
3. **缓冲**: 队列提供数据缓冲
4. **多对多**: 支持多个发布者和订阅者

---

## 注意事项

- 消息大小应与注册时一致
- 超时时间应小于控制周期
- 队列满时发布会丢弃旧消息

---

## 相关链接

- [[APP层概览]] - APP层总览
- [[cmd_task]] - 命令任务(发布者)
- [[chassis_task]] - 底盘任务(订阅者)
- [[gimbal_task]] - 云台任务(订阅者)
- [[shoot_task]] - 发射任务(订阅者)
- [[HOME]] - 返回主页

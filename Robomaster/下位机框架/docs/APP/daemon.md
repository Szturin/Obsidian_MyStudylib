# daemon

> 守护/看门狗模块

#APP #系统服务 #可靠性

---

## 概述

| 属性 | 值 |
|------|------|
| 头文件 | `daemon.h` |
| 源文件 | `daemon.c` |
| 位置 | `RM_APP/daemon/` |

Daemon模块实现软件看门狗功能，用于监控各模块的运行状态。当模块长时间未响应时，触发离线回调进行错误处理。

---

## 工作原理

```mermaid
sequenceDiagram
    participant M as 模块
    participant D as Daemon
    participant CB as 回调函数

    M->>D: DaemonRegister(config)
    D-->>M: DaemonInstance*

    loop 正常运行
        M->>D: DaemonReload(instance)
        Note over D: 重置计数器
    end

    loop DaemonTask (10ms)
        D->>D: temp_count--
        alt temp_count == 0
            D->>CB: callback()
            Note over CB: 离线处理
        end
    end
```

---

## 数据结构

### [[DaemonInstance]]

守护实例结构

```c
typedef struct daemon_ins {
    uint16_t reload_count;     // 重载值(超时周期数)
    offline_callback callback; // 离线回调函数
    uint16_t temp_count;       // 当前计数器
    void *owner_id;            // 所属模块指针
} DaemonInstance;
```

**成员说明**:

| 成员 | 说明 |
|------|------|
| `reload_count` | 超时阈值，每次喂狗后计数器重置为此值 |
| `callback` | 超时时调用的回调函数 |
| `temp_count` | 递减计数器，为0时触发回调 |
| `owner_id` | 用于在回调中识别是哪个模块离线 |

---

### [[Daemon_Init_Config_s]]

守护初始化配置

```c
typedef struct {
    uint16_t reload_count;     // 重载值
    uint16_t init_count;       // 初始等待时间
    offline_callback callback; // 离线回调
    void *owner_id;            // 所属模块地址
} Daemon_Init_Config_s;
```

**参数说明**:

| 参数 | 说明 | 建议值 |
|------|------|--------|
| `reload_count` | 超时周期(x10ms) | 50-200 |
| `init_count` | 启动时的额外等待 | 100-500 |
| `callback` | 离线处理函数 | - |
| `owner_id` | 模块实例指针 | - |

---

### 回调函数类型

```c
typedef void (*offline_callback)(void *);
```

回调函数接收 `owner_id` 作为参数，用于识别离线模块。

---

## 常量定义

```c
#define DAEMON_MX_CNT 64  // 最大守护实例数量
```

---

## API 函数

### [[DaemonRegister]]

注册守护实例

```c
DaemonInstance* DaemonRegister(Daemon_Init_Config_s *config);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `config` | `Daemon_Init_Config_s*` | 初始化配置 |

**返回值**: `DaemonInstance*` - 守护实例指针

**示例**:
```c
void Motor_Offline_Callback(void *owner) {
    DJIMotorInstance *motor = (DJIMotorInstance *)owner;
    LOGERROR("Motor offline!");
    DJIMotorStop(motor);
}

DaemonInstance* Motor_Daemon_Init(DJIMotorInstance *motor) {
    Daemon_Init_Config_s config = {
        .reload_count = 100,   // 100 * 10ms = 1s 超时
        .init_count = 200,     // 启动时2s宽限
        .callback = Motor_Offline_Callback,
        .owner_id = motor,
    };
    return DaemonRegister(&config);
}
```

---

### [[DaemonReload]]

喂狗/重载计数器

```c
void DaemonReload(DaemonInstance *instance);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `instance` | `DaemonInstance*` | 守护实例 |

**功能**: 将 `temp_count` 重置为 `reload_count`

**调用时机**:
- 收到新数据时
- 成功执行操作后
- 任何表明模块正常工作的时刻

**示例**:
```c
void Motor_CAN_Callback(CANInstance *can) {
    // 解析电机数据...

    // 喂狗，表明电机在线
    DaemonReload(motor->daemon);
}
```

---

### [[DaemonIsOnline]]

检查模块是否在线

```c
uint8_t DaemonIsOnline(DaemonInstance *instance);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `instance` | `DaemonInstance*` | 守护实例 |

**返回值**: `uint8_t` - 1=在线，0=离线

**示例**:
```c
void Control_Task(void) {
    if (!DaemonIsOnline(motor->daemon)) {
        // 电机离线，进入安全模式
        Enter_Safe_Mode();
        return;
    }

    // 正常控制...
}
```

---

### [[DaemonTask]]

守护任务（需周期调用）

```c
void DaemonTask(void);
```

**功能**:
- 遍历所有守护实例
- 递减 `temp_count`
- 触发超时回调

**调用频率**: 10ms

**示例**:
```c
void WDG_Thread_Entry(void *param) {
    while (1) {
        DaemonTask();
        rt_thread_mdelay(10);
    }
}
```

---

## 使用流程

```mermaid
graph TD
    A[定义回调函数] --> B[配置Daemon_Init_Config_s]
    B --> C[DaemonRegister]
    C --> D[正常运行]
    D --> E{收到数据?}
    E -->|是| F[DaemonReload]
    F --> D
    E -->|否| G{超时?}
    G -->|否| D
    G -->|是| H[触发callback]
    H --> I[错误处理]
```

---

## 完整示例

```c
#include "daemon.h"
#include "dji_motor.h"

// 电机离线回调
void Motor_Offline_Handler(void *owner) {
    DJIMotorInstance *motor = (DJIMotorInstance *)owner;

    LOGERROR("Motor %p offline!", motor);

    // 停止电机
    DJIMotorStop(motor);

    // 可选：切换到安全模式
    // Enter_Safe_Mode();
}

// 遥控器离线回调
void RC_Offline_Handler(void *owner) {
    LOGERROR("Remote control offline!");

    // 停止所有运动
    Chassis_Stop();
    Gimbal_Stop();
    Shoot_Stop();
}

// 初始化
void Daemon_Init(void) {
    // 电机守护
    Daemon_Init_Config_s motor_daemon_config = {
        .reload_count = 50,    // 500ms超时
        .init_count = 100,     // 1s启动宽限
        .callback = Motor_Offline_Handler,
        .owner_id = chassis_motor,
    };
    motor_daemon = DaemonRegister(&motor_daemon_config);

    // 遥控器守护
    Daemon_Init_Config_s rc_daemon_config = {
        .reload_count = 30,    // 300ms超时
        .init_count = 200,     // 2s启动宽限(等待连接)
        .callback = RC_Offline_Handler,
        .owner_id = NULL,
    };
    rc_daemon = DaemonRegister(&rc_daemon_config);
}

// 在数据接收回调中喂狗
void Motor_CAN_RX_Callback(CANInstance *can) {
    // 解析数据...
    DaemonReload(motor_daemon);
}

void RC_UART_RX_Callback(void) {
    // 解析遥控器数据...
    DaemonReload(rc_daemon);
}
```

---

## 超时时间计算

超时时间 = `reload_count` × DaemonTask周期

| reload_count | 超时时间(DaemonTask 10ms) |
|--------------|---------------------------|
| 10 | 100ms |
| 50 | 500ms |
| 100 | 1s |
| 200 | 2s |

---

## 应用场景

| 模块 | 建议超时 | 说明 |
|------|----------|------|
| 电机 | 500ms | CAN通信故障检测 |
| 遥控器 | 300ms | 信号丢失检测 |
| IMU | 200ms | 传感器故障检测 |
| 裁判系统 | 1s | 比赛中断检测 |
| 视觉 | 500ms | 自瞄掉线检测 |

---

## 相关链接

- [[APP层概览]] - APP层总览
- [[dji_motor]] - DJI电机(使用Daemon)
- [[remoter_uart]] - 遥控器(使用Daemon)
- [[HOME]] - 返回主页

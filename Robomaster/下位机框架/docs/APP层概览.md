# APP 层概览

> Application Layer - 应用层模块

#APP #应用层

---

## 简介

APP层封装了机器人控制所需的各种功能模块，包括电机驱动、传感器接口、控制算法等。

---

## 模块列表

### 控制算法
| 模块 | 说明 | 核心函数 |
|------|------|----------|
| [[pid]] | PID控制器 | [[Position_PID]], [[Incremental_PID]] |
| [[math]] | 数学工具 | map_int |

### 电机驱动
| 模块 | 说明 | 核心函数 |
|------|------|----------|
| [[dji_motor]] | DJI智能电机 | [[DJIMotorInit]], [[DJIMotorControl]] |
| [[motor_def]] | 电机定义 | - |

### 传感器接口
| 模块 | 说明 | 核心函数 |
|------|------|----------|
| [[JY901]] | 九轴IMU | [[JY901_Init]], [[JY901_Process]] |
| [[remoter_uart]] | 遥控器 | [[RemoteInit]], [[parse_wbus_data]] |

### 系统服务
| 模块 | 说明 | 核心函数 |
|------|------|----------|
| [[daemon]] | 守护模块 | [[DaemonRegister]], [[DaemonTask]] |
| [[message_queue]] | 消息队列 | [[CMD_Publish]], [[CMD_Subscribe]] |
| [[ringbuffer]] | 环形缓冲区 | [[ringbuffer_init]], [[ringbuffer_write]], [[ringbuffer_read]] |
| [[buzzer_app]] | 蜂鸣器 | [[SYSTEM_MUSIC]] |

---

## 模块关系图

```mermaid
graph LR
    subgraph 控制算法
        PID[pid]
        MATH[math_utils]
    end

    subgraph 电机驱动
        MOTOR[dji_motor]
        MOTOR_DEF[motor_def]
    end

    subgraph 传感器
        IMU[JY901]
        RC[remoter_uart]
    end

    subgraph 系统服务
        DAEMON[daemon]
        MQ[message_queue]
        RB[ringbuffer]
    end

    MOTOR --> PID
    MOTOR --> DAEMON
    IMU --> RB
    RC --> RB
    MQ --> RB
```

---

## 核心数据流

```
遥控器数据流:
[[remoter_uart]] --> [[ringbuffer]] --> [[cmd_task]] --> [[message_queue]]
                                                              │
                    ┌─────────────────┬─────────────────┬────┘
                    ▼                 ▼                 ▼
              [[chassis_task]]  [[gimbal_task]]  [[shoot_task]]
                    │                 │                 │
                    ▼                 ▼                 ▼
              [[dji_motor]] ────── [[pid]] ────── [[CANTransmit]]
```

---

## 相关链接

- [[BSP层概览]] - 底层硬件抽象
- [[TASK层概览]] - 上层任务调度
- [[HOME]] - 返回主页

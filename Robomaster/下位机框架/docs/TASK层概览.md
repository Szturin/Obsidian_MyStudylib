# TASK 层概览

> Task Layer - 任务层

#TASK #任务调度 #RT-Thread

---

## 简介

TASK层是机器人控制的最顶层，基于RT-Thread实现多线程调度，包含底盘、云台、发射等核心控制任务。

---

## 任务列表

| 任务                  | 优先级 | 周期   | 栈大小  | 说明   |
| ------------------- | --- | ---- | ---- | ---- |
| [[motor_task]]      | 10  | 1ms  | 2048 | 电机控制 |
| [[uart_task]]       | 11  | -    | 4096 | 串口处理 |
| [[gimbal_task]]     | 12  | 5ms  | 2048 | 云台控制 |
| [[chassis_task]]    | 13  | 5ms  | 1536 | 底盘控制 |
| [[shoot_task]]      | 14  | 5ms  | 1536 | 发射控制 |
| [[cmd_task]]        | 15  | 5ms  | 4096 | 命令解析 |
| [[daemon_task]]     | 16  | 10ms | 1536 | 守护任务 |
| [[referee_ui_task]] | 17  | 10ms | 2048 | UI绘制 |

---

## 任务详情

### [[chassis_task]] - 底盘控制
控制四轮麦克纳姆轮底盘运动

**模式**:
- `CHASSIS_FREE` - 自由模式
- `CHASSIS_ROTATE` - 小陀螺模式
- `CHASSIS_FOLLOW_GIMBAL_YAW` - 跟随云台
- `CHASSIS_ZERO_FORCE` - 零力矩

**核心函数**: [[ChassisInit]], [[ChassisTask]]

---

### [[gimbal_task]] - 云台控制
控制Yaw/Pitch双轴云台

**输入**: IMU角度/角速度、遥控器指令
**输出**: GM6020电机电流

**核心函数**: [[GimbalInit]], [[GimbalTask]]

---

### [[shoot_task]] - 发射控制
控制摩擦轮和拨弹机构

**模式**:
- `FRICTION_OFF/ON` - 摩擦轮开关
- `ONCE/AUTO` - 单发/连发
- `FREE_MODE/VISION_MODE` - 手动/视觉

**核心函数**: [[ShootInit]], [[ShootTask]]

---

### [[cmd_task]] - 命令解析
解析遥控器/键鼠指令并分发

**数据来源**:
- 遥控器 (WBUS)
- 键鼠 (图传链路)
- 视觉 (自瞄)

**核心函数**: [[CMD_InitQueues]], [[CMD_TASK]]

---

## 任务调度图

```mermaid
sequenceDiagram
    participant RC as 遥控器
    participant UART as uart_task
    participant CMD as cmd_task
    participant CHS as chassis_task
    participant GMB as gimbal_task
    participant SHT as shoot_task
    participant MTR as motor_task

    RC->>UART: WBUS数据
    UART->>CMD: 解析后数据
    CMD->>CHS: Chassis_Command_s
    CMD->>GMB: Gimbal_Command_s
    CMD->>SHT: Shoot_Command_s
    CHS->>MTR: 电机电流
    GMB->>MTR: 电机电流
    SHT->>MTR: 电机电流
    MTR->>MTR: CANTransmit
```

---

## 消息通信

任务间通过 [[message_queue]] 进行通信：

```c
// 注册的消息主题
"chassis_cmd"  // Chassis_Command_s
"gimbal_cmd"   // Gimbal_Command_s
"shoot_cmd"    // Shoot_Command_s
```

---

## 初始化模块

| 模块 | 说明 | 核心函数 |
|------|------|----------|
| [[robot_init]] | 机器人初始化 | [[Robot_Init]] |

---

## 相关链接

- [[APP层概览]] - 底层模块
- [[裁判系统概览]] - 裁判系统任务
- [[HOME]] - 返回主页

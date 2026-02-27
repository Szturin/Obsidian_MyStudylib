# TEFControl_BaseLib 知识库

> RoboMaster 机器人控制基础库文档中心

---

## 快速导航

### 按层级浏览
- [[BSP层概览]] - 板级支持包
- [[APP层概览]] - 应用层模块
- [[TASK层概览]] - 任务层
- [[裁判系统概览]] - 裁判系统通信与UI

### 按功能浏览
- [[电机控制]] - DJI电机驱动与控制
- [[通信机制]] - CAN/UART/消息队列

---

## 核心模块索引

### BSP 层 (Board Support Package)
| 模块                  | 文件                  | 说明       |
| ------------------- | ------------------- | -------- |
| [[bsp_can]]         | `bsp_can.h`         | CAN总线通信  |
| [[bsp_uart]]        | `bsp_uart.h`        | UART串口通信 |
| [[bsp_dwt]]         | `bsp_dwt.h`         | DWT精确计时  |
| [[bsp_pwm]]         | `bsp_pwm.h`         | PWM输出控制  |
| [[bsp_led]]         | `bsp_led.h`         | LED状态指示  |
| [[bsp_board_power]] | `bsp_board_power.h` | 板载电源管理   |

### APP 层 (Application)
| 模块                | 文件                | 说明      |
| ----------------- | ----------------- | ------- |
| [[pid]]           | `pid.h`           | PID控制器  |
| [[dji_motor]]     | `dji_motor.h`     | DJI智能电机 |
| [[motor_def]]     | `motor_def.h`     | 电机定义    |
| [[remoter_uart]]  | `remoter_uart.h`  | 遥控器驱动   |
| [[JY901]]         | `JY901.h`         | IMU传感器  |
| [[daemon]]        | `daemon.h`        | 守护/看门狗  |
| [[message_queue]] | `message_queue.h` | 消息队列    |
| [[ringbuffer]]    | `ringbuffer.h`    | 环形缓冲区   |
| [[buzzer_app]]    | `buzzer_app.h`    | 蜂鸣器     |
| [[math]]          | `math.h`          | 数学工具    |

### TASK 层 (Tasks)
| 模块               | 文件               | 说明      |
| ---------------- | ---------------- | ------- |
| [[robot_init]]   | `robot_init.c`   | 机器人初始化  |
| [[chassis_task]] | `chassis_task.h` | 底盘控制任务  |
| [[gimbal_task]]  | `gimbal_task.h`  | 云台控制任务  |
| [[shoot_task]]   | `shoot_task.h`   | 发射控制任务  |
| [[cmd_task]]     | `cmd_task.h`     | 命令解析任务  |
| [[uart_task]]    | `uart_task.h`    | 串口任务    |
| [[tef_protocol]] | `tef_protocol.h` | TEF通信协议 |

### 裁判系统
| 模块 | 文件 | 说明 |
|------|------|------|
| [[rm_referee]] | `rm_referee.h` | 裁判系统核心 |
| [[referee_UI]] | `referee_UI.h` | UI绘制接口 |
| [[referee_task]] | `referee_task.h` | 裁判系统任务 |
| [[referee_protocol]] | `referee_protocol.h` | 通信协议 |
| [[crc_ref]] | `crc_ref.h` | CRC校验 |

---

## 函数速查

### CAN通信
- [[CANRegister]] - 注册CAN设备
- [[CANTransmit]] - CAN发送
- [[CANSetDLC]] - 设置数据长度

### 电机控制
- [[DJIMotorInit]] - 电机初始化
- [[DJIMotorControl]] - 电机控制循环
- [[DJIMotorSetRef_Current]] - 设置电流
- [[DJIMotorStop]] - 停止电机
- [[DJIMotorEnable]] - 使能电机

### PID控制
- [[Position_PID]] - 位置式PID
- [[Incremental_PID]] - 增量式PID
- [[PID_Reset]] - 重置PID
- [[feedforward_control_angle]] - 前馈控制

### 守护模块
- [[DaemonRegister]] - 注册守护
- [[DaemonReload]] - 喂狗
- [[DaemonIsOnline]] - 在线检测
- [[DaemonTask]] - 守护任务

### 消息队列
- [[CMD_RegisterTopicQueue]] - 注册队列
- [[CMD_Publish]] - 发布消息
- [[CMD_Subscribe]] - 订阅消息

### DWT时间
- [[DWT_Init]] - DWT初始化
- [[DWT_GetDeltaT]] - 获取时间差
- [[DWT_Delay]] - 精确延时

### UART通信
- [[USARTSend]] - UART发送
- [[my_printf]] - 格式化打印

### 任务初始化
- [[Robot_Init]] - 机器人初始化
- [[ChassisInit]] - 底盘初始化
- [[GimbalInit]] - 云台初始化
- [[ShootInit]] - 发射初始化
- [[ChassisTask]] - 底盘控制
- [[GimbalTask]] - 云台控制
- [[ShootTask]] - 发射控制

### 传感器
- [[JY901_Init]] - IMU初始化
- [[JY901_Process]] - IMU处理
- [[RemoteInit]] - 遥控器初始化
- [[parse_wbus_data]] - WBUS解析

### 环形缓冲区
- [[ringbuffer_init]] - 初始化
- [[ringbuffer_write]] - 写入
- [[ringbuffer_read]] - 读取

### 裁判系统UI
- [[RefereeInit]] - 裁判系统初始化
- [[RefereeSend]] - 发送数据
- [[RefereeRxCallback]] - 接收回调
- [[UILineDraw]] - 绘制直线
- [[UICircleDraw]] - 绘制圆形
- [[UIRectangleDraw]] - 绘制矩形
- [[UIFloatDraw]] - 绘制浮点数
- [[UIIntDraw]] - 绘制整数
- [[UICharDraw]] - 绘制字符串
- [[UIGraphRefresh]] - 图形刷新
- [[UICharRefresh]] - 字符刷新
- [[UIDelete]] - 删除图形

### 其他
- [[SYSTEM_MUSIC]] - 系统音乐

---

## 数据结构速查

### BSP层
- [[CANInstance]] - CAN实例
- [[CAN_Init_Config_s]] - CAN配置

### APP层
- [[DJIMotorInstance]] - 电机实例
- [[Motor_Init_Config_s]] - 电机初始化配置
- [[DJI_Motor_Measure_s]] - 电机测量数据
- [[PID_TypeDef]] - PID结构体
- [[DaemonInstance]] - 守护实例
- [[Daemon_Init_Config_s]] - 守护配置
- [[wbus_rc_info_t]] - 遥控器数据
- [[AutoAimData]] - 自动瞄准数据
- [[ringbuffer_t]] - 环形缓冲区

### TASK层
- [[Chassis_Command_s]] - 底盘命令
- [[Gimbal_Command_s]] - 云台命令
- [[Shoot_Command_s]] - 发射命令
- [[chassis_mode_e]] - 底盘模式
- [[imudata_t]] - IMU数据
- [[Gimbal_UploadData_s]] - 云台反馈

### 裁判系统
- [[referee_info_t]] - 裁判系统数据
- [[Graph_Data_t]] - 图形数据
- [[ext_game_robot_state_t]] - 机器人状态
- [[ext_power_heat_data_t]] - 功率热量

---

## 系统架构

```
┌─────────────────────────────────────────────────────┐
│                    TASK 层                           │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌────────┐ │
│  │ Chassis  │ │  Gimbal  │ │  Shoot   │ │  CMD   │ │
│  └────┬─────┘ └────┬─────┘ └────┬─────┘ └───┬────┘ │
├───────┼────────────┼────────────┼───────────┼──────┤
│       │            │            │           │       │
│       ▼            ▼            ▼           ▼       │
│                    APP 层                           │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌──────────┐ │
│  │   PID   │ │  Motor  │ │   IMU   │ │  Remote  │ │
│  └────┬────┘ └────┬────┘ └────┬────┘ └────┬─────┘ │
├───────┼───────────┼───────────┼───────────┼───────┤
│       │           │           │           │        │
│       ▼           ▼           ▼           ▼        │
│                    BSP 层                          │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ │
│  │   CAN   │ │  UART   │ │   DWT   │ │   PWM   │ │
│  └─────────┘ └─────────┘ └─────────┘ └─────────┘ │
└─────────────────────────────────────────────────────┘
                         │
                         ▼
              ┌─────────────────────┐
              │    STM32F427 HAL    │
              └─────────────────────┘
```

---

## 线程优先级

| 优先级 | 线程 | 周期 | 功能 |
|--------|------|------|------|
| 10 | motor | 1ms | [[DJIMotorControl]] |
| 11 | uart | - | [[uart_task]] |
| 12 | gimbal | 5ms | [[gimbal_task]] |
| 13 | chassis | 5ms | [[chassis_task]] |
| 14 | shoot | 5ms | [[shoot_task]] |
| 15 | cmd | 5ms | [[cmd_task]] |
| 16 | WDG | 10ms | [[DaemonTask]] |
| 17 | referee_ui | 10ms | [[referee_task]] |

---

## 标签索引

#BSP #APP #TASK #电机 #PID #CAN #UART #IMU #遥控器 #裁判系统 #消息队列 #守护 #视觉

---

## 文档统计

| 类别 | 数量 |
|------|------|
| 模块文档 | 28 |
| 函数文档 | 45 |
| 数据结构文档 | 22 |
| 导航页面 | 6 |
| **总计** | **101** |

---

## 更新日志

- **2025-01** 初始版本创建
- **2025-12** 完善函数与数据结构文档

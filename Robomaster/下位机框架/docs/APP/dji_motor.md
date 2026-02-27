# dji_motor

> DJI智能电机驱动模块

#APP #电机 #CAN #控制

---

## 概述

| 属性 | 值 |
|------|------|
| 头文件 | `dji_motor.h` |
| 源文件 | `dji_motor.c` |
| 位置 | `RM_APP/motor/DJImotor/` |
| 依赖 | [[bsp_can]], [[daemon]] |

DJI电机模块封装了对DJI智能电机（M3508、M2006、GM6020等）的驱动和控制，提供统一的初始化、控制和反馈接口。

---

## 支持的电机类型

### [[Motor_Type_e]]

```c
typedef enum {
    MOTOR_TYPE_NONE = 0,
    GM6020,   // 云台电机，电压控制
    M3508,    // 底盘电机，电流控制
    M2006,    // 拨弹电机，电流控制
    LK9025,   // 瓴控电机
    HT04,     // 海泰电机
} Motor_Type_e;
```

### 电机参数对比

| 型号 | 用途 | 控制方式 | CAN ID | 反馈ID |
|------|------|----------|--------|--------|
| M3508 | 底盘 | 电流 | 0x200 | 0x201-0x204 |
| M2006 | 拨弹 | 电流 | 0x200 | 0x205-0x208 |
| GM6020 | 云台 | 电压 | 0x1FF | 0x205-0x208 |

---

## 数据结构

### [[DJI_Motor_Measure_s]]

电机测量数据结构

```c
typedef struct {
    uint16_t last_ecd;        // 上次编码器值
    uint16_t ecd;             // 当前编码器值(0-8191)
    float angle_single_round; // 单圈角度(度)
    int16_t speed_rpm;        // 转速(RPM)
    int16_t real_current;     // 实际电流
    uint8_t temperature;      // 温度(°C)
    float total_angle;        // 累计角度
    int32_t total_round;      // 累计圈数
} DJI_Motor_Measure_s;
```

**成员详解**:

| 成员 | 说明 | 单位 |
|------|------|------|
| `ecd` | 编码器原始值，一圈8192个刻度 | - |
| `angle_single_round` | 单圈角度 = ecd * 360 / 8192 | 度 |
| `speed_rpm` | 电机输出轴转速 | RPM |
| `real_current` | 实际转矩电流 | mA |
| `temperature` | 电机温度 | °C |
| `total_angle` | 多圈累计角度 | 度 |
| `total_round` | 累计圈数 | 圈 |

---

### [[DJIMotorInstance]]

DJI电机实例结构

```c
typedef struct {
    DJI_Motor_Measure_s measure;     // 测量数据
    int16_t output_set;              // 输出设定值
    float power_output;              // 功率输出

    CANInstance *motor_can_instance; // CAN实例
    uint8_t sender_group;            // 发送组
    uint8_t message_num;             // 消息编号

    Motor_Type_e motor_type;         // 电机类型
    Motor_Working_Type_e stop_flag;  // 停止标志

    DaemonInstance* daemon;          // 守护实例
} DJIMotorInstance;
```

---

### [[Motor_Init_Config_s]]

电机初始化配置

```c
typedef struct {
    Motor_Type_e motor_type;         // 电机类型
    CAN_Init_Config_s can_init_config; // CAN配置
} Motor_Init_Config_s;
```

---

## 常量定义

```c
#define DJI_MOTOR_CNT 12                    // 最大电机数量
#define SPEED_SMOOTH_COEF 0.95f             // 速度滤波系数
#define CURRENT_SMOOTH_COEF 0.9f            // 电流滤波系数
#define ECD_ANGLE_COEF_DJI 0.043945f        // 编码器转角度 (360/8192)
```

---

## API 函数

### [[DJIMotorInit]]

初始化/注册DJI电机

```c
DJIMotorInstance* DJIMotorInit(Motor_Init_Config_s *config);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `config` | `Motor_Init_Config_s*` | 初始化配置 |

**返回值**: `DJIMotorInstance*` - 电机实例指针

**使用示例**:
```c
Motor_Init_Config_s config = {
    .motor_type = M3508,
    .can_init_config = {
        .can_handle = &hcan1,
        .tx_id = 0x200,
        .rx_id = 0x201,  // 电机ID=1
    }
};

DJIMotorInstance *motor = DJIMotorInit(&config);
```

**CAN ID 映射**:

| 电机类型 | 发送ID | 接收ID |
|----------|--------|--------|
| M3508/M2006 ID1-4 | 0x200 | 0x201-0x204 |
| M3508/M2006 ID5-8 | 0x1FF | 0x205-0x208 |
| GM6020 ID1-4 | 0x1FF | 0x205-0x208 |
| GM6020 ID5-7 | 0x2FF | 0x209-0x20B |

---

### [[DJIMotorSetRef_Current]]

设置电机电流/电压参考值

```c
void DJIMotorSetRef_Current(DJIMotorInstance *motor, int16_t current);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `motor` | `DJIMotorInstance*` | 电机实例 |
| `current` | `int16_t` | 电流/电压设定值 |

**数值范围**:

| 电机类型 | 范围 | 单位 |
|----------|------|------|
| M3508 | -16384 ~ 16384 | 电流 |
| M2006 | -10000 ~ 10000 | 电流 |
| GM6020 | -30000 ~ 30000 | 电压 |

**示例**:
```c
// PID计算后设置电流
float pid_output = Position_PID(&pid, feedback, target);
DJIMotorSetRef_Current(motor, (int16_t)pid_output);
```

---

### [[DJIMotorControl]]

电机控制任务（需周期调用）

```c
void DJIMotorControl(void);
```

**功能**:
- 汇总所有电机的控制量
- 打包CAN报文
- 发送到电机

**调用频率**: 1ms (1kHz)

**使用示例**:
```c
// 在电机控制线程中
void motor_thread_entry(void *param) {
    while (1) {
        DJIMotorControl();
        rt_thread_mdelay(1);
    }
}
```

---

### [[DJIMotorStop]]

停止电机

```c
void DJIMotorStop(DJIMotorInstance *motor);
```

**功能**: 立即将电机输出设为0

**使用场景**:
- 紧急停止
- 切换模式
- 检测到异常

---

### [[DJIMotorEnable]]

使能电机

```c
void DJIMotorEnable(DJIMotorInstance *motor);
```

**功能**: 恢复电机控制

**注意**: 初始化后默认使能，无需手动调用

---

## 使用流程

```mermaid
graph TD
    A[配置Motor_Init_Config_s] --> B[DJIMotorInit]
    B --> C[电机初始化完成]
    C --> D[控制循环]
    D --> E[计算PID输出]
    E --> F[DJIMotorSetRef_Current]
    F --> G[DJIMotorControl]
    G --> H[CAN发送]
    H --> I[接收反馈]
    I --> D
```

---

## 完整示例

```c
#include "dji_motor.h"
#include "pid.h"

// 电机实例
DJIMotorInstance *chassis_motor[4];

// 速度PID
PID_TypeDef speed_pid[4] = {
    {.Kp = 20, .Ki = 1, .Kd = 0, .Output_Max = 16000},
    {.Kp = 20, .Ki = 1, .Kd = 0, .Output_Max = 16000},
    {.Kp = 20, .Ki = 1, .Kd = 0, .Output_Max = 16000},
    {.Kp = 20, .Ki = 1, .Kd = 0, .Output_Max = 16000},
};

// 初始化
void Chassis_Motor_Init(void) {
    for (int i = 0; i < 4; i++) {
        Motor_Init_Config_s config = {
            .motor_type = M3508,
            .can_init_config = {
                .can_handle = &hcan1,
                .tx_id = 0x200,
                .rx_id = 0x201 + i,
            }
        };
        chassis_motor[i] = DJIMotorInit(&config);
    }
}

// 速度控制
void Chassis_Speed_Control(float speed_ref[4]) {
    for (int i = 0; i < 4; i++) {
        float feedback = chassis_motor[i]->measure.speed_rpm;
        float output = Position_PID(&speed_pid[i], feedback, speed_ref[i]);
        DJIMotorSetRef_Current(chassis_motor[i], (int16_t)output);
    }
}

// 获取电机状态
void Print_Motor_Status(void) {
    for (int i = 0; i < 4; i++) {
        LOGINFO("Motor%d: speed=%d rpm, temp=%d C",
                i,
                chassis_motor[i]->measure.speed_rpm,
                chassis_motor[i]->measure.temperature);
    }
}
```

---

## 常见问题

### 1. 电机无反应
- 检查CAN接线
- 检查CAN ID配置
- 检查电机供电

### 2. 电机抖动
- 检查PID参数（Kp过大）
- 检查反馈数据

### 3. 电机过热
- 降低负载
- 检查PID输出是否持续满幅

---

## 相关链接

- [[APP层概览]] - APP层总览
- [[bsp_can]] - CAN通信
- [[pid]] - PID控制器
- [[daemon]] - 守护模块
- [[chassis_task]] - 底盘任务
- [[gimbal_task]] - 云台任务
- [[HOME]] - 返回主页

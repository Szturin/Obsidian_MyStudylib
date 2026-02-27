# motor_def

> 电机通用定义模块

#模块 #电机 #APP层

---

## 模块概述

`motor_def.h` 定义了电机控制的通用数据结构和枚举类型，供各类电机驱动使用。

---

## 文件位置

```
applications/RM_APP/motor/motor_def.h
```

---

## 电机类型枚举

```c
typedef enum {
    MOTOR_TYPE_NONE = 0,
    GM6020,    // 大疆GM6020无刷电机
    M3508,     // 大疆M3508减速电机
    M2006,     // 大疆M2006减速电机
    LK9025,    // 瓴控LK9025电机
    HT04,      // 海泰HT04电机
} Motor_Type_e;
```

---

## 电机工作状态枚举

```c
typedef enum {
    MOTOR_STOP = 0,     // 电机停止
    MOTOR_ENALBED = 1,  // 电机使能
} Motor_Working_Type_e;
```

---

## 电机初始化配置结构

```c
typedef struct {
    Motor_Type_e motor_type;          // 电机类型
    CAN_Init_Config_s can_init_config; // CAN配置
} Motor_Init_Config_s;
```

---

## 电机参数对比

| 电机型号 | 类型 | 减速比 | 额定扭矩 | 用途 |
|----------|------|--------|----------|------|
| GM6020 | 无刷 | 1:1 | 1.2 N·m | 云台 |
| M3508 | 减速 | 1:19 | 3.0 N·m | 底盘/发射 |
| M2006 | 减速 | 1:36 | 1.0 N·m | 拨弹/夹爪 |

---

## 使用示例

```c
#include "motor_def.h"
#include "dji_motor.h"

// 底盘电机初始化
void Init_Chassis_Motor(void) {
    Motor_Init_Config_s config = {
        .motor_type = M3508,
        .can_init_config = {
            .can_handle = &hcan1,
            .tx_id = 0x201,
            .rx_id = 0x201,
        },
    };

    DJIMotorInit(&config);
}

// 云台电机初始化
void Init_Gimbal_Motor(void) {
    Motor_Init_Config_s config = {
        .motor_type = GM6020,
        .can_init_config = {
            .can_handle = &hcan1,
            .tx_id = 0x1FF,
            .rx_id = 0x205,
        },
    };

    DJIMotorInit(&config);
}
```

---

## 相关链接

- [[dji_motor]] - DJI电机驱动
- [[Motor_Init_Config_s]] - 初始化配置结构体
- [[Motor_Type_e]] - 电机类型枚举
- [[DJI_Motor_Measure_s]] - 电机测量数据
- [[DJIMotorInit]] - 电机初始化函数
- [[APP层概览]] - APP层模块列表
- [[HOME]] - 返回主页

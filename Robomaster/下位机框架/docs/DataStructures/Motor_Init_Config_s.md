# Motor_Init_Config_s

> 电机初始化配置结构体

#数据结构 #电机 #配置

---

## 定义

```c
typedef struct {
    Motor_Type_e motor_type;        // 电机类型
    CAN_Init_Config_s can_init_config;  // CAN配置
} Motor_Init_Config_s;
```

---

## 成员说明

| 成员 | 类型 | 说明 |
|------|------|------|
| `motor_type` | [[Motor_Type_e]] | 电机型号 |
| `can_init_config` | [[CAN_Init_Config_s]] | CAN通信配置 |

---

## 电机类型枚举

```c
typedef enum {
    MOTOR_TYPE_NONE = 0,
    GM6020,   // 云台电机
    M3508,    // 底盘/摩擦轮电机
    M2006,    // 拨弹电机
    LK9025,   // 轮毂电机
    HT04,     // 海泰电机
} Motor_Type_e;
```

---

## 使用示例

```c
#include "motor_def.h"
#include "dji_motor.h"

void Init_Chassis_Motor(void) {
    Motor_Init_Config_s config = {
        .motor_type = M3508,
        .can_init_config = {
            .can_handle = &hcan1,
            .tx_id = 0x200,
            .rx_id = 0x201,
        },
    };

    DJIMotorInstance *motor = DJIMotorInit(&config);
}

void Init_Gimbal_Motor(void) {
    Motor_Init_Config_s config = {
        .motor_type = GM6020,
        .can_init_config = {
            .can_handle = &hcan1,
            .tx_id = 0x1FF,
            .rx_id = 0x205,
        },
    };

    DJIMotorInstance *motor = DJIMotorInit(&config);
}
```

---

## 电机参数参考

| 型号 | 减速比 | 控制方式 | 电流范围 |
|------|--------|----------|----------|
| M3508 | 19:1 | 电流 | -16384~16384 |
| M2006 | 36:1 | 电流 | -10000~10000 |
| GM6020 | 1:1 | 电压 | -30000~30000 |

---

## 相关链接

- [[motor_def]] - 电机定义模块
- [[dji_motor]] - DJI电机驱动
- [[DJIMotorInit]] - 电机初始化函数
- [[CAN_Init_Config_s]] - CAN配置结构体
- [[Motor_Type_e]] - 电机类型枚举
- [[HOME]] - 返回主页

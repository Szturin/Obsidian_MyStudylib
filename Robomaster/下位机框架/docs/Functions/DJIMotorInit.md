# DJIMotorInit

> 初始化DJI电机

#函数 #电机 #APP

---

## 函数原型

```c
DJIMotorInstance* DJIMotorInit(Motor_Init_Config_s *config);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `config` | `Motor_Init_Config_s*` | 输入 | 电机初始化配置 |

### 配置结构体

```c
typedef struct {
    Motor_Type_e motor_type;         // 电机类型
    CAN_Init_Config_s can_init_config; // CAN配置
} Motor_Init_Config_s;
```

### 电机类型

```c
typedef enum {
    MOTOR_TYPE_NONE = 0,
    GM6020,   // 云台电机
    M3508,    // 底盘电机
    M2006,    // 拨弹电机
    LK9025,
    HT04,
} Motor_Type_e;
```

---

## 返回值

| 类型 | 说明 |
|------|------|
| `DJIMotorInstance*` | 电机实例指针 |

---

## 功能描述

1. 分配电机实例内存
2. 配置电机类型
3. 注册CAN通信
4. 注册守护(离线检测)
5. 初始化测量数据
6. 返回实例指针

---

## 使用示例

```c
#include "dji_motor.h"

DJIMotorInstance *chassis_motor[4];

void Chassis_Motor_Init(void) {
    for (int i = 0; i < 4; i++) {
        Motor_Init_Config_s config = {
            .motor_type = M3508,
            .can_init_config = {
                .can_handle = &hcan1,
                .tx_id = 0x200,
                .rx_id = 0x201 + i,  // 0x201, 0x202, 0x203, 0x204
            }
        };

        chassis_motor[i] = DJIMotorInit(&config);
    }
}
```

---

## CAN ID对照表

### M3508/M2006

| 电机ID | 发送ID | 接收ID |
|--------|--------|--------|
| 1-4 | 0x200 | 0x201-0x204 |
| 5-8 | 0x1FF | 0x205-0x208 |

### GM6020

| 电机ID | 发送ID | 接收ID |
|--------|--------|--------|
| 1-4 | 0x1FF | 0x205-0x208 |
| 5-7 | 0x2FF | 0x209-0x20B |

---

## 注意事项

- M3508和GM6020的ID可能冲突
- 单CAN总线最多6个电机(建议)
- 最多支持12个电机

---

## 相关链接

- [[dji_motor]] - DJI电机模块
- [[DJIMotorInstance]] - 电机实例结构
- [[DJIMotorControl]] - 控制函数
- [[HOME]] - 返回主页

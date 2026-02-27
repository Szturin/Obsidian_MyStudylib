# DJI_Motor_Measure_s

> DJI电机CAN反馈测量数据结构体

#数据结构 #电机 #CAN

---

## 定义

```c
typedef struct {
    uint16_t last_ecd;        // 上一次读取的编码器值
    uint16_t ecd;             // 当前编码器值 0-8191
    float angle_single_round; // 单圈角度
    int16_t speed_rpm;        // 转速 转/min
    int16_t real_current;     // 实际电流
    uint8_t temperature;      // 温度 Celsius

    float total_angle;        // 总角度
    int32_t total_round;      // 总圈数
} DJI_Motor_Measure_s;
```

---

## 成员说明

| 成员 | 类型 | 单位 | 说明 |
|------|------|------|------|
| `last_ecd` | `uint16_t` | - | 上一次编码器值，用于计算圈数变化 |
| `ecd` | `uint16_t` | - | 当前编码器原始值 (0-8191) |
| `angle_single_round` | `float` | degree | 单圈角度 (0-360°) |
| `speed_rpm` | `int16_t` | rpm | 电机转速 |
| `real_current` | `int16_t` | mA | 实际电流反馈 |
| `temperature` | `uint8_t` | ℃ | 电机温度 |
| `total_angle` | `float` | degree | 累计总角度（跨圈） |
| `total_round` | `int32_t` | - | 累计圈数 |

---

## 编码器说明

```
编码器分辨率: 8192 (13位)
角度转换系数: 360/8192 ≈ 0.0439°/count

        0
        │
   7168 ┼───┼ 1024
        │   │
   6144 ┼   ┼ 2048
        │   │
   5120 ┼───┼ 3072
        │
      4096
```

---

## 数据来源

CAN接收帧格式（8字节）:

```
Byte[0-1]: 编码器值 (高位在前)
Byte[2-3]: 转速 rpm
Byte[4-5]: 实际电流
Byte[6]:   温度
Byte[7]:   保留
```

---

## 角度计算

```c
// 单圈角度计算
#define ECD_ANGLE_COEF_DJI 0.043945f  // 360/8192

angle_single_round = ecd * ECD_ANGLE_COEF_DJI;

// 多圈角度计算
if (ecd - last_ecd > 4096) {
    total_round--;  // 反向过零
} else if (ecd - last_ecd < -4096) {
    total_round++;  // 正向过零
}
total_angle = total_round * 360 + angle_single_round;
```

---

## 使用示例

```c
#include "dji_motor.h"

extern DJIMotorInstance *chassis_motor[4];

// 获取电机角度
float Get_Motor_Angle(uint8_t motor_id) {
    return chassis_motor[motor_id]->measure.angle_single_round;
}

// 获取电机速度
int16_t Get_Motor_Speed(uint8_t motor_id) {
    return chassis_motor[motor_id]->measure.speed_rpm;
}

// 获取电机温度
uint8_t Get_Motor_Temp(uint8_t motor_id) {
    return chassis_motor[motor_id]->measure.temperature;
}

// 获取总角度（多圈）
float Get_Total_Angle(uint8_t motor_id) {
    return chassis_motor[motor_id]->measure.total_angle;
}

// 温度保护检测
uint8_t Is_Motor_Overheat(uint8_t motor_id) {
    return chassis_motor[motor_id]->measure.temperature > 80;
}
```

---

## 数据流

```
DJI电机 ──CAN帧──> CAN接收中断 ──> 解析回调函数
                                      │
                                      ▼
                              DJI_Motor_Measure_s
                                      │
              ┌───────────────────────┼───────────────────────┐
              ▼                       ▼                       ▼
         速度环控制              位置环控制              状态监控
```

---

## 不同电机参数

| 电机型号 | 编码器分辨率 | 电流范围 | 最大转速 |
|----------|--------------|----------|----------|
| M3508 | 8192 | ±16384 | 469 rpm |
| M2006 | 8192 | ±10000 | 500 rpm |
| GM6020 | 8192 | ±30000 | 320 rpm |

---

## 相关链接

- [[dji_motor]] - DJI电机模块
- [[DJIMotorInit]] - 电机初始化
- [[Motor_Init_Config_s]] - 电机初始化配置
- [[bsp_can]] - CAN底层驱动
- [[HOME]] - 返回主页

# DJIMotorControl

> DJI电机统一控制

#函数 #电机 #控制

---

## 函数原型

```c
void DJIMotorControl(void);
```

---

## 参数

无

---

## 返回值

无

---

## 功能描述

遍历所有已注册的DJI电机实例，将控制量打包并通过CAN总线发送。应在控制任务中周期性调用。

---

## 工作流程

```
DJIMotorControl()
       │
       ▼
遍历所有电机实例
       │
       ├──> 检查电机使能状态
       │
       ├──> 读取设定的控制量
       │
       ├──> 按CAN ID分组打包
       │         │
       │    ┌────┴────┐
       │    ▼         ▼
       │  0x200     0x1FF
       │  (ID1-4)  (ID5-8)
       │
       └──> CANTransmit() 发送
```

---

## 使用示例

```c
#include "dji_motor.h"

// 电机控制任务
void Motor_Task_Entry(void *param) {
    while (1) {
        // 更新各电机的控制量
        Update_Chassis_Motors();
        Update_Gimbal_Motors();
        Update_Shoot_Motors();

        // 统一发送控制命令
        DJIMotorControl();

        // 1ms周期
        rt_thread_mdelay(1);
    }
}

void Update_Chassis_Motors(void) {
    // 计算PID输出
    float output = Position_PID(&chassis_pid, feedback, target);

    // 设置电机控制量
    DJIMotorSetRef_Current(chassis_motor, (int16_t)output);
}
```

---

## CAN发送分组

### M3508/M2006

| 发送ID | 控制电机 | 数据格式 |
|--------|----------|----------|
| 0x200 | ID 1-4 | 4×int16电流 |
| 0x1FF | ID 5-8 | 4×int16电流 |

### GM6020

| 发送ID | 控制电机 | 数据格式 |
|--------|----------|----------|
| 0x1FF | ID 1-4 | 4×int16电压 |
| 0x2FF | ID 5-7 | 3×int16电压 |

---

## 注意事项

- 必须周期性调用(建议1ms)
- 调用前应已设置各电机控制量
- 未使能的电机发送0
- 离线的电机不发送

---

## 相关链接

- [[dji_motor]] - DJI电机模块
- [[DJIMotorInit]] - 电机初始化
- [[DJIMotorSetRef_Current]] - 设置电流
- [[CANTransmit]] - CAN发送
- [[HOME]] - 返回主页

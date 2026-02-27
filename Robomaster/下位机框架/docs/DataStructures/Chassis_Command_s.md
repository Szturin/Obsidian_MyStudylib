# Chassis_Command_s

> 底盘控制命令结构体

#数据结构 #底盘 #命令

---

## 定义

```c
typedef struct {
    float vx;              // X方向速度
    float vy;              // Y方向速度
    float wz;              // 旋转速度
    float offset_angel;    // 偏移角度
    chassis_mode_e mode;   // 底盘模式
} Chassis_Command_s;
```

---

## 成员说明

| 成员 | 类型 | 单位 | 说明 |
|------|------|------|------|
| `vx` | `float` | m/s | X方向线速度(前进正) |
| `vy` | `float` | m/s | Y方向线速度(左移正) |
| `wz` | `float` | rad/s | 旋转角速度(逆时针正) |
| `offset_angel` | `float` | rad | 云台偏移角度 |
| `mode` | `chassis_mode_e` | - | 底盘运动模式 |

---

## 底盘模式

```c
typedef enum {
    CHASSIS_FREE = 0,           // 自由模式
    CHASSIS_ROTATE,             // 小陀螺模式
    CHASSIS_FOLLOW_GIMBAL_YAW,  // 跟随云台模式
    CHASSIS_ZERO_FORCE,         // 零力矩模式
} chassis_mode_e;
```

| 模式 | 说明 |
|------|------|
| `CHASSIS_FREE` | 底盘独立运动，不跟随云台 |
| `CHASSIS_ROTATE` | 底盘持续旋转(小陀螺) |
| `CHASSIS_FOLLOW_GIMBAL_YAW` | 底盘跟随云台朝向 |
| `CHASSIS_ZERO_FORCE` | 电机输出为0，自由滑行 |

---

## 使用示例

```c
#include "chassis_task.h"
#include "message_queue.h"

// 发送底盘命令
void Control_Chassis(float vx, float vy, float wz, chassis_mode_e mode) {
    Chassis_Command_s cmd = {
        .vx = vx,
        .vy = vy,
        .wz = wz,
        .offset_angel = 0,
        .mode = mode,
    };

    CMD_Publish("chassis_cmd", &cmd, sizeof(cmd));
}

// 前进
void Move_Forward(float speed) {
    Control_Chassis(speed, 0, 0, CHASSIS_FREE);
}

// 小陀螺模式
void Spin_Mode(float vx, float vy, float spin_speed) {
    Chassis_Command_s cmd = {
        .vx = vx,
        .vy = vy,
        .wz = spin_speed,
        .mode = CHASSIS_ROTATE,
    };
    CMD_Publish("chassis_cmd", &cmd, sizeof(cmd));
}

// 停止
void Stop_Chassis(void) {
    Control_Chassis(0, 0, 0, CHASSIS_ZERO_FORCE);
}
```

---

## 数据流

```
cmd_task ──发布──> "chassis_cmd"队列 ──订阅──> chassis_task
                        │
              Chassis_Command_s
```

---

## 相关链接

- [[chassis_task]] - 底盘任务模块
- [[ChassisTask]] - 底盘控制函数
- [[chassis_mode_e]] - 底盘模式枚举
- [[CMD_Publish]] - 消息发布
- [[CMD_Subscribe]] - 消息订阅
- [[HOME]] - 返回主页

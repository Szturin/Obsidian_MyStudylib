# Gimbal_Command_s

> 云台控制命令结构体

#数据结构 #云台 #命令

---

## 定义

```c
typedef struct {
    float yaw_set;    // Yaw轴目标角度
    float pitch_set;  // Pitch轴目标角度
} Gimbal_Command_s;
```

---

## 成员说明

| 成员 | 类型 | 单位 | 说明 |
|------|------|------|------|
| `yaw_set` | `float` | degree | Yaw轴目标角度 |
| `pitch_set` | `float` | degree | Pitch轴目标角度 |

---

## 角度范围

| 轴 | 范围 | 说明 |
|------|------|------|
| Yaw | -180~180 | 可连续旋转 |
| Pitch | -30~25 | 受机械限位 |

---

## 使用示例

```c
#include "gimbal_task.h"
#include "message_queue.h"

// 发送云台命令
void Control_Gimbal(float yaw, float pitch) {
    Gimbal_Command_s cmd = {
        .yaw_set = yaw,
        .pitch_set = pitch,
    };

    CMD_Publish("gimbal_cmd", &cmd, sizeof(cmd));
}

// 云台归中
void Gimbal_Center(void) {
    Control_Gimbal(0, 0);
}

// 抬头
void Gimbal_LookUp(float angle) {
    // 获取当前yaw
    float current_yaw = Get_Gimbal_Yaw();
    Control_Gimbal(current_yaw, angle);
}

// 自瞄跟踪
void Gimbal_Track_Target(AutoAimData *aim) {
    if (aim->auto_aim_enabled) {
        float current_yaw = Get_Gimbal_Yaw();
        float current_pitch = Get_Gimbal_Pitch();

        Control_Gimbal(
            current_yaw + aim->yaw_offset,
            current_pitch + aim->pitch_offset
        );
    }
}
```

---

## 数据流

```
cmd_task ──发布──> "gimbal_cmd"队列 ──订阅──> gimbal_task
                        │
              Gimbal_Command_s
                        │
                ┌───────┴───────┐
                ▼               ▼
           Yaw轴控制      Pitch轴控制
```

---

## 相关链接

- [[gimbal_task]] - 云台任务模块
- [[GimbalTask]] - 云台控制函数
- [[imudata_t]] - IMU数据结构体
- [[Gimbal_UploadData_s]] - 云台反馈数据
- [[CMD_Publish]] - 消息发布
- [[HOME]] - 返回主页

# Gimbal_UploadData_s

> 云台反馈数据结构体

#数据结构 #云台 #反馈

---

## 定义

```c
typedef struct {
    imudata_t imuData;        // IMU姿态数据
    float yaw_target_last;    // 上一次Yaw目标值
    float pitch_target_last;  // 上一次Pitch目标值
} Gimbal_UploadData_s;
```

---

## 成员说明

| 成员 | 类型 | 说明 |
|------|------|------|
| `imuData` | `imudata_t` | 当前IMU姿态数据 |
| `yaw_target_last` | `float` | 上一次Yaw轴目标角度 |
| `pitch_target_last` | `float` | 上一次Pitch轴目标角度 |

---

## imudata_t 子结构

```c
typedef struct {
    float yaw_angle;    // Yaw轴角度
    float yaw_speed;    // Yaw轴角速度
    float pitch_angle;  // Pitch轴角度
    float pitch_speed;  // Pitch轴角速度
} imudata_t;
```

---

## 使用场景

### 1. 获取云台当前姿态
```c
extern Gimbal_UploadData_s gimbal_upload;

float current_yaw = gimbal_upload.imuData.yaw_angle;
float current_pitch = gimbal_upload.imuData.pitch_angle;
```

### 2. 平滑控制（使用上次目标）
```c
// 增量式控制
float yaw_delta = new_target - gimbal_upload.yaw_target_last;
float smooth_target = gimbal_upload.yaw_target_last + yaw_delta * 0.1f;
```

### 3. 与底盘坐标转换
```c
// 获取云台相对底盘的偏移角度
float gimbal_offset = gimbal_upload.imuData.yaw_angle - chassis_yaw;
```

---

## 数据流

```
IMU传感器 ──> imudata_t ──┐
                          │
控制目标 ──> target_last ─┼──> Gimbal_UploadData_s
                          │
                          ▼
              ┌───────────────────────┐
              │   订阅者读取反馈数据    │
              ├───────────────────────┤
              │ • cmd_task (命令解析)  │
              │ • vision_task (自瞄)   │
              │ • chassis_task (跟随)  │
              └───────────────────────┘
```

---

## 使用示例

```c
#include "gimbal_task.h"
#include "message_queue.h"

// 订阅云台反馈数据
static Gimbal_UploadData_s gimbal_feedback;
CMD_Subscribe("gimbal_upload", &gimbal_feedback, sizeof(gimbal_feedback));

// 自瞄时获取当前姿态
void Vision_Track(AutoAimData *aim) {
    // 读取当前云台姿态
    float yaw = gimbal_feedback.imuData.yaw_angle;
    float pitch = gimbal_feedback.imuData.pitch_angle;

    // 计算目标偏差
    float yaw_err = aim->target_yaw - yaw;
    float pitch_err = aim->target_pitch - pitch;

    // 发送新目标
    Gimbal_Command_s cmd = {
        .yaw_set = yaw + yaw_err * 0.5f,
        .pitch_set = pitch + pitch_err * 0.5f,
    };
    CMD_Publish("gimbal_cmd", &cmd, sizeof(cmd));
}

// 底盘跟随云台
void Chassis_Follow_Gimbal(void) {
    // 获取云台偏移角
    float offset = gimbal_feedback.imuData.yaw_angle;

    Chassis_Command_s cmd = {
        .offset_angel = offset,
        .mode = CHASSIS_FOLLOW_GIMBAL_YAW,
    };
    CMD_Publish("chassis_cmd", &cmd, sizeof(cmd));
}
```

---

## 相关链接

- [[gimbal_task]] - 云台任务模块
- [[GimbalTask]] - 云台控制函数
- [[Gimbal_Command_s]] - 云台命令结构体
- [[imudata_t]] - IMU数据结构体
- [[CMD_Subscribe]] - 消息订阅
- [[HOME]] - 返回主页

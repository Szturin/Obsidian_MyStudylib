# imudata_t

> IMU姿态数据结构体

#数据结构 #IMU #云台

---

## 定义

```c
typedef struct {
    float yaw_angle;    // Yaw轴角度
    float yaw_speed;    // Yaw轴角速度
    float pitch_angle;  // Pitch轴角度
    float pitch_speed;  // Pitch轴角速度
} imudata_t;
```

---

## 成员说明

| 成员 | 类型 | 单位 | 说明 |
|------|------|------|------|
| `yaw_angle` | `float` | degree | Yaw轴当前角度 |
| `yaw_speed` | `float` | deg/s | Yaw轴角速度 |
| `pitch_angle` | `float` | degree | Pitch轴当前角度 |
| `pitch_speed` | `float` | deg/s | Pitch轴角速度 |

---

## 坐标系定义

```
        Z (Yaw)
        │
        │    Y (Pitch)
        │   /
        │  /
        │ /
        └──────── X (Roll)

Yaw:   绕Z轴旋转 (-180° ~ 180°)
Pitch: 绕Y轴旋转 (受机械限位)
Roll:  绕X轴旋转 (一般不使用)
```

---

## 数据来源

IMU数据来自JY901模块或板载陀螺仪:

```
JY901模块 ──UART──> 解析函数 ──> imudata_t
    │
    ├── 角度数据 (0x53)
    └── 角速度数据 (0x52)
```

---

## 使用示例

```c
#include "gimbal_task.h"

extern Gimbal_UploadData_s gimbal_data;

// 获取当前Yaw角度
float Get_Gimbal_Yaw(void) {
    return gimbal_data.imuData.yaw_angle;
}

// 获取当前Pitch角度
float Get_Gimbal_Pitch(void) {
    return gimbal_data.imuData.pitch_angle;
}

// 获取Yaw角速度
float Get_Yaw_Speed(void) {
    return gimbal_data.imuData.yaw_speed;
}

// 云台控制使用IMU数据
void Gimbal_PID_Control(float yaw_target, float pitch_target) {
    // 位置环
    float yaw_err = yaw_target - gimbal_data.imuData.yaw_angle;
    float pitch_err = pitch_target - gimbal_data.imuData.pitch_angle;

    // 速度环使用角速度
    float yaw_speed_ref = PID_Calculate(&yaw_pos_pid, yaw_err);
    float yaw_out = PID_Calculate(&yaw_speed_pid,
                                   yaw_speed_ref - gimbal_data.imuData.yaw_speed);
}
```

---

## 在云台控制中的应用

```
目标角度 ──> 位置环PID ──> 速度参考值
                              │
                              ▼
              imudata_t.yaw_speed ──> 速度环PID ──> 电机输出
```

---

## 数据更新频率

| 数据源 | 更新频率 | 延迟 |
|--------|----------|------|
| JY901 | 100Hz | ~10ms |
| 板载IMU | 1000Hz | <1ms |

---

## 相关链接

- [[gimbal_task]] - 云台任务模块
- [[GimbalTask]] - 云台控制函数
- [[Gimbal_UploadData_s]] - 云台反馈数据
- [[JY901_Init]] - JY901初始化
- [[JY901_Process]] - JY901数据处理
- [[HOME]] - 返回主页

# gimbal_task

> 云台控制任务

#TASK #云台 #串级PID #IMU

---

## 概述

| 属性 | 值 |
|------|------|
| 头文件 | `gimbal_task.h` |
| 源文件 | `gimbal_task.c` |
| 位置 | `RM_TASK/gimbal/` |
| 周期 | 5ms |
| 优先级 | 12 |

云台任务控制Yaw（偏航）和Pitch（俯仰）双轴云台，使用GM6020电机和串级PID控制。

---

## 数据结构

### [[imudata_t]]

IMU数据结构

```c
typedef struct {
    float yaw_angle;    // Yaw角度(度)
    float yaw_speed;    // Yaw角速度(度/s)
    float pitch_angle;  // Pitch角度(度)
    float pitch_speed;  // Pitch角速度(度/s)
} imudata_t;
```

---

### [[Gimbal_UploadData_s]]

云台上传数据

```c
typedef struct {
    imudata_t imuData;       // IMU数据
    float yaw_target_last;   // 上次Yaw目标
    float pitch_target_last; // 上次Pitch目标
} Gimbal_UploadData_s;
```

---

### [[Gimbal_Command_s]]

云台命令结构

```c
typedef struct {
    float yaw_set;    // Yaw目标角度
    float pitch_set;  // Pitch目标角度
} Gimbal_Command_s;
```

---

## API 函数

### [[GimbalInit]]

云台初始化

```c
void GimbalInit(void);
```

**功能**:
- 初始化Yaw/Pitch电机(GM6020)
- 初始化角度环、速度环PID
- 注册消息队列

---

### [[GimbalTask]]

云台控制任务

```c
void GimbalTask(void);
```

**调用周期**: 5ms

**控制框图**:

```
                     ┌─────────────┐
目标角度 ──┬──────▶│  角度环PID  │──▶ 速度目标
           │        └─────────────┘
           │              │
           │              ▼
           │        ┌─────────────┐
IMU角度 ◀──┘        │  速度环PID  │──▶ 电机电流
                    └─────────────┘
                          ▲
                          │
IMU角速度 ────────────────┘
```

---

## 串级PID控制

### 外环：角度环

- **输入**: 目标角度、IMU实际角度
- **输出**: 目标角速度
- **特点**: 响应慢但稳定

### 内环：速度环

- **输入**: 目标角速度、IMU实际角速度
- **输出**: 电机电流/电压
- **特点**: 响应快，抑制扰动

### 代码示例

```c
void Gimbal_Control(float target_yaw, float target_pitch) {
    // 获取IMU数据
    float yaw_angle = JY901_data.angle.angle[2];
    float yaw_speed = JY901_data.w.w[2];
    float pitch_angle = JY901_data.angle.angle[1];
    float pitch_speed = JY901_data.w.w[1];

    // Yaw轴串级PID
    float yaw_angle_out = Position_PID(&yaw_angle_pid, yaw_angle, target_yaw);
    float yaw_current = Position_PID(&yaw_speed_pid, yaw_speed, yaw_angle_out);

    // Pitch轴串级PID
    float pitch_angle_out = Position_PID(&pitch_angle_pid, pitch_angle, target_pitch);
    float pitch_current = Position_PID(&pitch_speed_pid, pitch_speed, pitch_angle_out);

    // 输出到电机
    DJIMotorSetRef_Current(yaw_motor, (int16_t)yaw_current);
    DJIMotorSetRef_Current(pitch_motor, (int16_t)pitch_current);
}
```

---

## PID参数参考

### Yaw轴

| 环路 | Kp | Ki | Kd | Output_Max |
|------|----|----|----|----|
| 角度环 | 50-100 | 0 | 5-20 | 500 |
| 速度环 | 200-400 | 20-50 | 0 | 30000 |

### Pitch轴

| 环路 | Kp | Ki | Kd | Output_Max |
|------|----|----|----|----|
| 角度环 | 50-80 | 0 | 5-15 | 300 |
| 速度环 | 150-300 | 10-30 | 0 | 30000 |

---

## 使用示例

### 初始化

```c
void Robot_Init(void) {
    GimbalInit();
    JY901_Init();
}
```

### 发送控制命令

```c
void CMD_Task(void) {
    static float yaw_target = 0;
    static float pitch_target = 0;

    // 遥控器增量控制
    yaw_target += rc->ch4 * GIMBAL_YAW_RC_SEN;
    pitch_target += rc->ch3 * GIMBAL_PIT_RC_SEN;

    // 限幅
    pitch_target = LIMIT(pitch_target, -30, 30);

    Gimbal_Command_s cmd = {
        .yaw_set = yaw_target,
        .pitch_set = pitch_target,
    };

    CMD_Publish("gimbal_cmd", &cmd, sizeof(cmd));
}
```

---

## 角度处理

### 角度跨越处理

Yaw角度在±180°时存在跨越问题，需要特殊处理：

```c
float Angle_Error_Calc(float target, float current) {
    float error = target - current;

    // 处理跨越
    if (error > 180) {
        error -= 360;
    } else if (error < -180) {
        error += 360;
    }

    return error;
}
```

---

## 相关链接

- [[TASK层概览]] - TASK层总览
- [[dji_motor]] - DJI电机(GM6020)
- [[pid]] - PID控制器
- [[JY901]] - IMU传感器
- [[message_queue]] - 消息队列
- [[HOME]] - 返回主页

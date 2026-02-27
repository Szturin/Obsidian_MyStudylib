# chassis_task

> 底盘控制任务

#TASK #底盘 #麦轮 #控制

---

## 概述

| 属性 | 值 |
|------|------|
| 头文件 | `chassis_task.h` |
| 源文件 | `chassis_task.c` |
| 位置 | `RM_TASK/chassic/` |
| 周期 | 5ms |
| 优先级 | 13 |

底盘任务控制四轮麦克纳姆轮底盘的运动，支持多种运动模式。

---

## 数据结构

### [[Chassis_Ctrl_Parm_s]]

底盘控制参数

```c
typedef struct {
    float vx_set;        // X方向速度设定(m/s)
    float vy_set;        // Y方向速度设定(m/s)
    float wz_set;        // 旋转角速度设定(rad/s)

    float speed_lf_set;  // 左前轮速度设定
    float speed_lb_set;  // 左后轮速度设定
    float speed_rb_set;  // 右后轮速度设定
    float speed_rf_set;  // 右前轮速度设定
} Chassis_Ctrl_Parm_s;
```

---

### [[Chassis_UploadData_s]]

底盘上传数据（反馈）

```c
typedef struct {
    float speed_lf;  // 左前轮实际速度
    float speed_lb;  // 左后轮实际速度
    float speed_rb;  // 右后轮实际速度
    float speed_rf;  // 右前轮实际速度
} Chassis_UploadData_s;
```

---

### [[chassis_mode_e]]

底盘运动模式

```c
typedef enum {
    CHASSIS_FREE = 0,           // 自由模式
    CHASSIS_ROTATE,             // 小陀螺模式
    CHASSIS_FOLLOW_GIMBAL_YAW,  // 跟随云台模式
    CHASSIS_ZERO_FORCE,         // 零力矩模式
} chassis_mode_e;
```

**模式说明**:

| 模式 | 说明 | 使用场景 |
|------|------|----------|
| `CHASSIS_FREE` | 底盘自由运动，不跟随云台 | 调试、步兵 |
| `CHASSIS_ROTATE` | 底盘持续旋转（小陀螺） | 防御、英雄 |
| `CHASSIS_FOLLOW_GIMBAL_YAW` | 底盘跟随云台方向 | 正常战斗 |
| `CHASSIS_ZERO_FORCE` | 电机零输出 | 停止、安全 |

---

### [[Chassis_Command_s]]

底盘命令结构（消息队列传输）

```c
typedef struct {
    float vx;              // X方向速度
    float vy;              // Y方向速度
    float wz;              // 旋转角速度
    float offset_angel;    // 云台偏移角度
    chassis_mode_e mode;   // 运动模式
} Chassis_Command_s;
```

---

### [[Chassis_Power_Data_s]]

功率控制数据

```c
typedef struct {
    float chassis_power_mx;      // 最大功率限制
    float chassis_buffer_energy; // 缓冲能量
} Chassis_Power_Data_s;
```

---

## API 函数

### [[ChassisInit]]

底盘初始化

```c
void ChassisInit(void);
```

**功能**:
- 初始化4个底盘电机
- 初始化速度PID
- 注册消息队列

---

### [[ChassisTask]]

底盘控制任务

```c
void ChassisTask(void);
```

**调用周期**: 5ms

**执行流程**:
1. 订阅底盘命令
2. 运动学解算
3. PID速度控制
4. 功率限制
5. 输出到电机

---

## 麦轮运动学

### 轮子布局

```
    前
  ┌─────┐
  │LF RF│  LF: 左前  RF: 右前
  │     │
  │LB RB│  LB: 左后  RB: 右后
  └─────┘
```

### 运动学方程

```c
// 逆运动学：速度 -> 轮速
speed_lf = vx - vy - wz * (a + b);
speed_rf = vx + vy + wz * (a + b);
speed_lb = vx + vy - wz * (a + b);
speed_rb = vx - vy + wz * (a + b);

// 其中 a+b = 轮子到中心的距离
```

---

## 使用示例

### 初始化

```c
void Robot_Init(void) {
    ChassisInit();
    // ...
}
```

### 发送控制命令

```c
void CMD_Task(void) {
    Chassis_Command_s cmd = {
        .vx = rc->ch2 * 0.002f,  // 前后
        .vy = rc->ch1 * 0.002f,  // 左右
        .wz = rc->ch4 * 0.01f,   // 旋转
        .mode = CHASSIS_FREE,
    };

    CMD_Publish("chassis_cmd", &cmd, sizeof(cmd));
}
```

### 控制循环

```c
void Chassis_Thread_Entry(void *param) {
    while (1) {
        ChassisTask();
        rt_thread_mdelay(5);
    }
}
```

---

## 功率限制

底盘任务内置功率限制功能，防止超功率：

```c
// 功率限制逻辑
if (total_power > chassis_power_mx) {
    float scale = chassis_power_mx / total_power;
    for (int i = 0; i < 4; i++) {
        wheel_current[i] *= scale;
    }
}
```

---

## 相关链接

- [[TASK层概览]] - TASK层总览
- [[dji_motor]] - DJI电机
- [[pid]] - PID控制
- [[message_queue]] - 消息队列
- [[cmd_task]] - 命令解析
- [[HOME]] - 返回主页

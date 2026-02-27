# shoot_task

> 发射控制任务

#TASK #发射 #摩擦轮 #拨弹

---

## 概述

| 属性 | 值 |
|------|------|
| 头文件 | `shoot_task.h` |
| 源文件 | `shoot_task.c` |
| 位置 | `RM_TASK/shoot/` |
| 周期 | 5ms |
| 优先级 | 14 |

发射任务控制摩擦轮和拨弹机构，实现弹丸的发射功能。

---

## 数据结构

### [[Shoot_UploadData_s]]

发射系统上传数据

```c
typedef struct {
    float speed_friction_l;  // 左摩擦轮速度
    float speed_friction_r;  // 右摩擦轮速度
    float speed_loader;      // 拨弹轮速度
    float angel_loader;      // 拨弹轮角度
} Shoot_UploadData_s;
```

---

### [[friction_mode_e]]

摩擦轮模式

```c
typedef enum {
    FRICTION_OFF = 0,  // 摩擦轮关闭
    FRICTION_ON,       // 摩擦轮开启
} friction_mode_e;
```

---

### [[shoot_mode_e]]

发射模式

```c
typedef enum {
    OFF = 0,        // 关闭
    FREE_MODE,      // 手动模式
    VISION_MODE,    // 视觉模式
} shoot_mode_e;
```

---

### [[Fire_mode_e]]

射击模式

```c
typedef enum {
    ONCE = 0,  // 单发模式
    AUTO,      // 连发模式
} Fire_mode_e;
```

---

### [[shoot_heat_limit_e]]

热量限制状态

```c
typedef enum {
    UNDER_LIMIT = 0,  // 未超热量
    OVER_LIMIT,       // 超热量
} shoot_heat_limit_e;
```

---

### [[Shoot_Command_s]]

发射命令结构

```c
typedef struct {
    friction_mode_e friction_mode;  // 摩擦轮模式
    Fire_mode_e FIRE_mode_rc;       // 射击模式
    shoot_mode_e mode_rc;           // 瞄准模式
    shoot_heat_limit_e heat_limit;  // 热量限制状态
    uint8_t FIRE_AUTO_FLAG;         // 全自动标志
    uint8_t FIRE_FLAG;              // 射击触发标志
    uint8_t RELOAD_FLAG;            // 装弹标志
} Shoot_Command_s;
```

---

## API 函数

### [[ShootInit]]

发射系统初始化

```c
void ShootInit(void);
```

**功能**:
- 初始化摩擦轮电机(M3508)
- 初始化拨弹电机(M2006)
- 初始化速度PID

---

### [[ShootTask]]

发射控制任务

```c
void ShootTask(void);
```

**调用周期**: 5ms

**控制逻辑**:

```mermaid
graph TD
    A[接收命令] --> B{摩擦轮模式?}
    B -->|OFF| C[摩擦轮停止]
    B -->|ON| D[摩擦轮启动]
    D --> E{热量检查}
    E -->|超热量| F[禁止发射]
    E -->|正常| G{射击标志?}
    G -->|是| H[拨弹发射]
    G -->|否| I[等待]
```

---

## 使用示例

### 初始化

```c
void Robot_Init(void) {
    ShootInit();
}
```

### 发送控制命令

```c
void CMD_Task(void) {
    Shoot_Command_s cmd = {
        .friction_mode = FRICTION_OFF,
        .FIRE_mode_rc = ONCE,
        .mode_rc = FREE_MODE,
        .heat_limit = UNDER_LIMIT,
        .FIRE_FLAG = 0,
    };

    // 拨片控制摩擦轮
    if (rc->remote.SE == 2) {
        cmd.friction_mode = FRICTION_ON;
    }

    // 鼠标左键射击
    if (mouse_left_click) {
        cmd.FIRE_FLAG = 1;
    }

    CMD_Publish("shoot_cmd", &cmd, sizeof(cmd));
}
```

---

## 摩擦轮控制

### 速度控制

```c
// 摩擦轮目标速度 (RPM)
#define FRICTION_SPEED_17MM  5000   // 17mm弹丸
#define FRICTION_SPEED_42MM  4000   // 42mm弹丸

void Friction_Control(friction_mode_e mode) {
    if (mode == FRICTION_ON) {
        DJIMotorSetRef_Current(friction_l, pid_calc(FRICTION_SPEED_17MM));
        DJIMotorSetRef_Current(friction_r, pid_calc(-FRICTION_SPEED_17MM));
    } else {
        DJIMotorSetRef_Current(friction_l, 0);
        DJIMotorSetRef_Current(friction_r, 0);
    }
}
```

---

## 拨弹控制

### 单发模式

```c
void Loader_Single_Fire(void) {
    static float target_angle = 0;

    if (FIRE_FLAG) {
        target_angle += 45;  // 每发转45度(8发弹鼓)
        FIRE_FLAG = 0;
    }

    float output = Position_PID(&loader_pid, loader_angle, target_angle);
    DJIMotorSetRef_Current(loader_motor, output);
}
```

### 连发模式

```c
void Loader_Auto_Fire(void) {
    if (FIRE_AUTO_FLAG) {
        // 持续转动
        DJIMotorSetRef_Current(loader_motor, LOADER_SPEED);
    } else {
        DJIMotorSetRef_Current(loader_motor, 0);
    }
}
```

---

## 热量管理

从裁判系统获取热量数据，防止超热量扣血：

```c
void Heat_Limit_Check(Shoot_Command_s *cmd) {
    // 获取裁判系统数据
    uint16_t heat = referee->PowerHeatData.shooter_17mm_1_barrel_heat;
    uint16_t heat_limit = referee->GameRobotState.shooter_barrel_heat_limit;

    // 预留安全余量
    if (heat > heat_limit - 20) {
        cmd->heat_limit = OVER_LIMIT;
    } else {
        cmd->heat_limit = UNDER_LIMIT;
    }
}
```

---

## 相关链接

- [[TASK层概览]] - TASK层总览
- [[dji_motor]] - DJI电机
- [[pid]] - PID控制
- [[rm_referee]] - 裁判系统(热量数据)
- [[HOME]] - 返回主页

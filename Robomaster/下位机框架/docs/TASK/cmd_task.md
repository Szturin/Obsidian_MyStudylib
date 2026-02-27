# cmd_task

> 命令解析任务

#TASK #命令 #遥控器 #消息队列

---

## 概述

| 属性 | 值 |
|------|------|
| 头文件 | `cmd_task.h` |
| 源文件 | `cmd_task.c` |
| 位置 | `RM_TASK/cmd_parse/` |
| 周期 | 5ms |
| 优先级 | 15 |

命令任务负责解析遥控器、键鼠、视觉等输入，生成控制命令并发布到消息队列。

---

## 数据结构

### [[RefereeCtrlData]]

图传链路控制数据

```c
typedef struct {
    float rc_fb_value;       // 前后值
    float rc_lr_value;       // 左右值
    int16_t mouse_x_value;   // 鼠标X偏移
    int16_t mouse_y_value;   // 鼠标Y偏移
} RefereeCtrlData;
```

---

## 全局变量

```c
extern uint16_t keyboard_value;  // 键盘值
```

---

## API 函数

### [[CMD_InitQueues]]

初始化命令队列

```c
void CMD_InitQueues(void);
```

**功能**: 注册所有控制命令的消息队列

```c
void CMD_InitQueues(void) {
    CMD_RegisterTopicQueue("chassis_cmd", sizeof(Chassis_Command_s), 10);
    CMD_RegisterTopicQueue("gimbal_cmd", sizeof(Gimbal_Command_s), 10);
    CMD_RegisterTopicQueue("shoot_cmd", sizeof(Shoot_Command_s), 10);
}
```

---

### [[CMD_TASK]]

命令解析任务

```c
void CMD_TASK(void);
```

**调用周期**: 5ms

**执行流程**:

```mermaid
graph TD
    A[读取遥控器数据] --> B[读取键鼠数据]
    B --> C[读取视觉数据]
    C --> D[模式判断]
    D --> E[生成底盘命令]
    D --> F[生成云台命令]
    D --> G[生成发射命令]
    E --> H[发布到消息队列]
    F --> H
    G --> H
```

---

### [[Keyboard_Down_detect]]

键盘按键检测

```c
void Keyboard_Down_detect(void);
```

**功能**: 检测键盘按键的按下和释放事件

---

## 键盘映射

### 键值定义

```c
#define KEY_W       0x0001
#define KEY_S       0x0002
#define KEY_A       0x0004
#define KEY_D       0x0008
#define KEY_SHIFT   0x0010
#define KEY_CTRL    0x0020
#define KEY_Q       0x0040
#define KEY_E       0x0080
#define KEY_R       0x0100
#define KEY_F       0x0200
#define KEY_G       0x0400
#define KEY_Z       0x0800
#define KEY_X       0x1000
#define KEY_C       0x2000
#define KEY_V       0x4000
#define KEY_B       0x8000
```

### 按键检测示例

```c
void Keyboard_Control(void) {
    // 检测W键
    if (keyboard_value & KEY_W) {
        chassis_cmd.vx = MAX_SPEED;
    }

    // 检测Shift加速
    if (keyboard_value & KEY_SHIFT) {
        speed_scale = 1.5f;
    }

    // 检测Q键切换模式
    if (KEY_PRESSED(KEY_Q)) {
        mode = (mode + 1) % MODE_COUNT;
    }
}
```

---

## 完整示例

```c
void CMD_TASK(void) {
    // 获取遥控器数据
    wbus_rc_info_t *rc = &wbus_rc;

    // ========== 底盘命令 ==========
    Chassis_Command_s chassis_cmd = {0};

    // 遥控器控制
    chassis_cmd.vx = rc->remote.ch2 * CHASSIS_VX_RC_SEN;
    chassis_cmd.vy = rc->remote.ch1 * CHASSIS_VY_RC_SEN;
    chassis_cmd.wz = rc->remote.ch4 * CHASSIS_WZ_RC_SEN;

    // 模式选择
    switch (rc->remote.SB) {
        case 0: chassis_cmd.mode = CHASSIS_ZERO_FORCE; break;
        case 1: chassis_cmd.mode = CHASSIS_FREE; break;
        case 2: chassis_cmd.mode = CHASSIS_ROTATE; break;
    }

    CMD_Publish("chassis_cmd", &chassis_cmd, sizeof(chassis_cmd));

    // ========== 云台命令 ==========
    static float yaw_target = 0, pitch_target = 0;

    yaw_target += rc->remote.ch4 * GIMBAL_YAW_RC_SEN;
    pitch_target += rc->remote.ch3 * GIMBAL_PIT_RC_SEN;

    Gimbal_Command_s gimbal_cmd = {
        .yaw_set = yaw_target,
        .pitch_set = LIMIT(pitch_target, -30, 30),
    };

    CMD_Publish("gimbal_cmd", &gimbal_cmd, sizeof(gimbal_cmd));

    // ========== 发射命令 ==========
    Shoot_Command_s shoot_cmd = {
        .friction_mode = (rc->remote.SE == 2) ? FRICTION_ON : FRICTION_OFF,
        .FIRE_FLAG = (rc->remote.SF == 2) ? 1 : 0,
    };

    CMD_Publish("shoot_cmd", &shoot_cmd, sizeof(shoot_cmd));
}
```

---

## 输入源优先级

| 优先级 | 输入源 | 说明 |
|--------|--------|------|
| 1 | 安全开关 | SA拨片，最高优先级 |
| 2 | 视觉数据 | 自瞄模式下 |
| 3 | 键鼠 | 图传链路 |
| 4 | 遥控器 | 默认输入 |

---

## 相关链接

- [[TASK层概览]] - TASK层总览
- [[remoter_uart]] - 遥控器
- [[message_queue]] - 消息队列
- [[chassis_task]] - 底盘任务
- [[gimbal_task]] - 云台任务
- [[shoot_task]] - 发射任务
- [[HOME]] - 返回主页

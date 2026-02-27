# chassis_mode_e

> 底盘运动模式枚举

#数据结构 #底盘 #枚举

---

## 定义

```c
typedef enum {
    CHASSIS_FREE = 0,           // 自由模式
    CHASSIS_ROTATE,             // 小陀螺模式
    CHASSIS_FOLLOW_GIMBAL_YAW,  // 跟随云台模式
    CHASSIS_ZERO_FORCE,         // 零力矩模式
} chassis_mode_e;
```

---

## 成员说明

| 枚举值 | 值 | 说明 |
|--------|------|------|
| `CHASSIS_FREE` | 0 | 底盘独立运动，不跟随云台朝向 |
| `CHASSIS_ROTATE` | 1 | 底盘持续旋转（小陀螺模式） |
| `CHASSIS_FOLLOW_GIMBAL_YAW` | 2 | 底盘跟随云台Yaw轴朝向 |
| `CHASSIS_ZERO_FORCE` | 3 | 电机零输出，自由滑行 |

---

## 模式详解

### CHASSIS_FREE - 自由模式
底盘与云台解耦，底盘朝向固定，云台可独立旋转。

```
底盘朝向固定
    │
    │    ┌───┐
    └───►│ 云台可360°旋转
         └───┘
```

### CHASSIS_ROTATE - 小陀螺模式
底盘持续旋转，增加被击中难度。

```
底盘持续旋转
    ┌─────┐
    │  ⟳  │ 旋转速度由wz控制
    └─────┘
```

### CHASSIS_FOLLOW_GIMBAL_YAW - 跟随模式
底盘跟随云台朝向，实现"枪口指哪打哪"。

```
底盘朝向 = 云台朝向
    │
    │    ┌───┐
    └═══►│───┼──► 两者同步
         └───┘
```

### CHASSIS_ZERO_FORCE - 零力矩模式
电机输出为0，底盘可被外力推动。

---

## 使用示例

```c
#include "chassis_task.h"

// 切换到小陀螺模式
void Enable_Spin(void) {
    Chassis_Command_s cmd = {
        .vx = 0,
        .vy = 0,
        .wz = 5.0f,  // 旋转速度
        .mode = CHASSIS_ROTATE,
    };
    CMD_Publish("chassis_cmd", &cmd, sizeof(cmd));
}

// 切换到跟随模式
void Enable_Follow(void) {
    Chassis_Command_s cmd = {
        .mode = CHASSIS_FOLLOW_GIMBAL_YAW,
    };
    CMD_Publish("chassis_cmd", &cmd, sizeof(cmd));
}

// 紧急停止
void Emergency_Stop(void) {
    Chassis_Command_s cmd = {
        .mode = CHASSIS_ZERO_FORCE,
    };
    CMD_Publish("chassis_cmd", &cmd, sizeof(cmd));
}
```

---

## 模式切换条件

| 当前模式 | 目标模式 | 触发条件 |
|----------|----------|----------|
| 任意 | ZERO_FORCE | 遥控器离线/急停 |
| FREE | ROTATE | 开关切换 |
| FREE | FOLLOW | 开关切换 |
| ROTATE | FREE | 开关切换 |

---

## 相关链接

- [[chassis_task]] - 底盘任务模块
- [[Chassis_Command_s]] - 底盘命令结构体
- [[ChassisTask]] - 底盘控制函数
- [[HOME]] - 返回主页

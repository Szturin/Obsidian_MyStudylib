# Shoot_Command_s

> 发射控制命令结构体

#数据结构 #发射 #命令

---

## 定义

```c
typedef struct {
    friction_mode_e friction_mode;   // 摩擦轮模式
    Fire_mode_e FIRE_mode_rc;        // 射击模式
    shoot_mode_e mode_rc;            // 瞄准模式
    shoot_heat_limit_e heat_limit;   // 热量限制状态
    uint8_t FIRE_AUTO_FLAG;          // 全自动标志
    uint8_t FIRE_FLAG;               // 射击标志
    uint8_t RELOAD_FLAG;             // 装弹标志
} Shoot_Command_s;
```

---

## 成员说明

| 成员 | 类型 | 说明 |
|------|------|------|
| `friction_mode` | `friction_mode_e` | 摩擦轮开关 |
| `FIRE_mode_rc` | `Fire_mode_e` | 单发/连发模式 |
| `mode_rc` | `shoot_mode_e` | 瞄准模式 |
| `heat_limit` | `shoot_heat_limit_e` | 热量限制状态 |
| `FIRE_AUTO_FLAG` | `uint8_t` | 全自动射击标志 |
| `FIRE_FLAG` | `uint8_t` | 射击触发标志 |
| `RELOAD_FLAG` | `uint8_t` | 装弹触发标志 |

---

## 相关枚举

### friction_mode_e
```c
typedef enum {
    FRICTION_OFF = 0,  // 摩擦轮关闭
    FRICTION_ON,       // 摩擦轮开启
} friction_mode_e;
```

### Fire_mode_e
```c
typedef enum {
    ONCE = 0,  // 单发模式
    AUTO,      // 连发模式
} Fire_mode_e;
```

### shoot_mode_e
```c
typedef enum {
    OFF = 0,       // 关闭
    FREE_MODE,     // 遥控模式
    VISION_MODE,   // 视觉模式
} shoot_mode_e;
```

### shoot_heat_limit_e
```c
typedef enum {
    UNDER_LIMIT = 0,  // 热量正常
    OVER_LIMIT,       // 热量超限
} shoot_heat_limit_e;
```

---

## 使用示例

```c
#include "shoot_task.h"
#include "message_queue.h"

// 开启摩擦轮
void Friction_On(void) {
    Shoot_Command_s cmd = {
        .friction_mode = FRICTION_ON,
        .FIRE_mode_rc = ONCE,
        .mode_rc = FREE_MODE,
        .FIRE_FLAG = 0,
    };
    CMD_Publish("shoot_cmd", &cmd, sizeof(cmd));
}

// 单发射击
void Fire_Single(void) {
    Shoot_Command_s cmd = {
        .friction_mode = FRICTION_ON,
        .FIRE_mode_rc = ONCE,
        .mode_rc = FREE_MODE,
        .FIRE_FLAG = 1,  // 触发射击
    };
    CMD_Publish("shoot_cmd", &cmd, sizeof(cmd));
}

// 连发射击
void Fire_Burst(void) {
    Shoot_Command_s cmd = {
        .friction_mode = FRICTION_ON,
        .FIRE_mode_rc = AUTO,
        .mode_rc = FREE_MODE,
        .FIRE_FLAG = 1,
        .FIRE_AUTO_FLAG = 1,
    };
    CMD_Publish("shoot_cmd", &cmd, sizeof(cmd));
}

// 停止射击
void Stop_Fire(void) {
    Shoot_Command_s cmd = {
        .friction_mode = FRICTION_OFF,
        .FIRE_FLAG = 0,
    };
    CMD_Publish("shoot_cmd", &cmd, sizeof(cmd));
}
```

---

## 数据流

```
cmd_task ──发布──> "shoot_cmd"队列 ──订阅──> shoot_task
                        │
              Shoot_Command_s
                        │
          ┌─────────────┼─────────────┐
          ▼             ▼             ▼
      摩擦轮控制    拨弹控制     热量管理
```

---

## 相关链接

- [[shoot_task]] - 发射任务模块
- [[ShootTask]] - 发射控制函数
- [[friction_mode_e]] - 摩擦轮模式枚举
- [[shoot_mode_e]] - 发射模式枚举
- [[ext_power_heat_data_t]] - 热量数据
- [[HOME]] - 返回主页

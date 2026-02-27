# ShootTask

> 发射控制任务

#函数 #TASK #发射 #控制

---

## 函数原型

```c
void ShootTask(void);
```

---

## 参数

无

---

## 返回值

无

---

## 功能描述

发射控制主循环，在RT-Thread线程中周期性调用。功能包括：
1. 订阅发射命令消息
2. 控制摩擦轮启停和转速
3. 控制拨弹电机(单发/连发)
4. 热量管理

---

## 调用方式

```c
// RT-Thread线程入口
void shoot_entry(void *param) {
    while (1) {
        ShootTask();
        rt_thread_mdelay(5);  // 5ms周期
    }
}
```

---

## 控制流程

```
┌─────────────────────────────────────────────┐
│              ShootTask()                     │
│                   │                          │
│     ┌─────────────┴─────────────┐           │
│     ▼                           ▼           │
│  订阅命令                    热量检测       │
│  Shoot_Command_s             heat_limit     │
│     │                           │           │
│     └─────────────┬─────────────┘           │
│                   ▼                          │
│          检查摩擦轮模式                      │
│     ┌─────────────┴─────────────┐           │
│     ▼                           ▼           │
│ FRICTION_ON               FRICTION_OFF     │
│ 设置目标转速               输出为0          │
│     │                           │           │
│     └─────────────┬─────────────┘           │
│                   ▼                          │
│          检查射击模式                        │
│     ┌─────────────┴─────────────┐           │
│     ▼                           ▼           │
│  ONCE(单发)                AUTO(连发)      │
│  位置环控制               速度环控制        │
│     │                           │           │
│     └─────────────┬─────────────┘           │
│                   ▼                          │
│       DJIMotorSetRef_Current                │
└─────────────────────────────────────────────┘
```

---

## 发射模式

| 模式 | 枚举值 | 说明 |
|------|--------|------|
| 关闭 | `OFF` | 停止发射 |
| 自由模式 | `FREE_MODE` | 遥控器控制 |
| 视觉模式 | `VISION_MODE` | 自瞄控制 |

| 射击模式 | 枚举值 | 说明 |
|----------|--------|------|
| 单发 | `ONCE` | 每次发射一发 |
| 连发 | `AUTO` | 持续发射 |

---

## 使用示例

```c
#include "shoot_task.h"

// 开启摩擦轮并单发
void Fire_Once(void) {
    Shoot_Command_s cmd = {
        .friction_mode = FRICTION_ON,
        .FIRE_mode_rc = ONCE,
        .mode_rc = FREE_MODE,
        .FIRE_FLAG = 1,
    };
    CMD_Publish("shoot_cmd", &cmd, sizeof(cmd));
}

// 连发模式
void Fire_Auto(void) {
    Shoot_Command_s cmd = {
        .friction_mode = FRICTION_ON,
        .FIRE_mode_rc = AUTO,
        .mode_rc = FREE_MODE,
        .FIRE_FLAG = 1,
    };
    CMD_Publish("shoot_cmd", &cmd, sizeof(cmd));
}
```

---

## 热量管理

```c
// 检查热量限制
if (current_heat > heat_limit - HEAT_MARGIN) {
    // 停止射击
    shoot_cmd.heat_limit = OVER_LIMIT;
} else {
    shoot_cmd.heat_limit = UNDER_LIMIT;
}
```

---

## 相关链接

- [[shoot_task]] - 发射任务模块
- [[ShootInit]] - 发射初始化
- [[Shoot_Command_s]] - 发射命令结构体
- [[friction_mode_e]] - 摩擦轮模式枚举
- [[shoot_mode_e]] - 发射模式枚举
- [[ext_power_heat_data_t]] - 热量数据
- [[HOME]] - 返回主页

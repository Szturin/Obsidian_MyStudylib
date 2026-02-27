# Daemon_Init_Config_s

> 守护实例初始化配置结构体

#数据结构 #守护 #配置

---

## 定义

```c
typedef struct {
    uint16_t reload_count;     // 超时周期数
    uint16_t init_count;       // 初始等待周期数
    offline_callback callback; // 离线回调函数
    void *owner_id;            // 所属模块指针
} Daemon_Init_Config_s;
```

---

## 成员说明

| 成员 | 类型 | 说明 |
|------|------|------|
| `reload_count` | `uint16_t` | 喂狗后重置的计数值 |
| `init_count` | `uint16_t` | 初始计数值(启动延迟) |
| `callback` | `offline_callback` | 离线时调用的回调函数 |
| `owner_id` | `void*` | 所属模块的指针 |

---

## 回调函数类型

```c
typedef void (*offline_callback)(void *);
```

回调函数接收`owner_id`作为参数。

---

## 超时时间计算

```
超时时间 = reload_count × DaemonTask调用周期
```

**示例:** DaemonTask周期10ms
| reload_count | 超时时间 |
|--------------|----------|
| 50 | 500ms |
| 100 | 1000ms |
| 200 | 2000ms |

---

## 使用示例

```c
#include "daemon.h"

DaemonInstance *motor_daemon;
DJIMotorInstance *motor;

void Motor_Offline_Handler(void *owner) {
    DJIMotorInstance *m = (DJIMotorInstance *)owner;
    LOGERROR("Motor offline!");
    DJIMotorStop(m);
}

void Motor_Daemon_Init(void) {
    Daemon_Init_Config_s config = {
        .reload_count = 50,  // 500ms超时(假设10ms周期)
        .init_count = 100,   // 启动时等待1000ms
        .callback = Motor_Offline_Handler,
        .owner_id = motor,
    };

    motor_daemon = DaemonRegister(&config);
}
```

---

## 典型配置参考

| 设备类型 | reload_count | init_count | 说明 |
|----------|--------------|------------|------|
| 电机 | 50 | 100 | 500ms超时 |
| 遥控器 | 100 | 200 | 1s超时 |
| IMU | 30 | 50 | 300ms超时 |
| 视觉 | 100 | 300 | 需要启动时间 |

---

## 注意事项

- `init_count` 用于设备启动时的等待
- `reload_count` 不宜过小，避免误报
- `callback` 中应快速执行安全操作

---

## 相关链接

- [[daemon]] - 守护模块
- [[DaemonRegister]] - 注册函数
- [[DaemonInstance]] - 守护实例结构体
- [[HOME]] - 返回主页

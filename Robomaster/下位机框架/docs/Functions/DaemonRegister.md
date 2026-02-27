# DaemonRegister

> 注册守护实例

#函数 #守护 #离线检测

---

## 函数原型

```c
DaemonInstance *DaemonRegister(Daemon_Init_Config_s *config);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `config` | `Daemon_Init_Config_s*` | 输入 | 初始化配置结构体 |

---

## 返回值

| 类型 | 说明 |
|------|------|
| `DaemonInstance*` | 守护实例指针 |

---

## 配置结构体

```c
typedef struct {
    uint16_t reload_count;     // 超时周期数
    uint16_t init_count;       // 初始等待周期数
    offline_callback callback; // 离线回调函数
    void *owner_id;            // 所属模块指针
} Daemon_Init_Config_s;
```

| 成员 | 说明 |
|------|------|
| `reload_count` | 喂狗后重置的计数值，决定超时时间 |
| `init_count` | 初始计数值，用于启动延迟 |
| `callback` | 模块离线时调用的回调函数 |
| `owner_id` | 所属模块的指针，用于回调时识别 |

---

## 功能描述

注册一个守护(看门狗)实例，用于监测模块在线状态。如果模块在规定时间内未"喂狗"，将触发离线回调。

**超时时间计算:**
```
超时时间 = reload_count × DaemonTask调用周期
```

---

## 使用示例

```c
#include "daemon.h"

DaemonInstance *motor_daemon;
DJIMotorInstance *motor;

// 离线回调函数
void Motor_Offline_Callback(void *owner) {
    DJIMotorInstance *m = (DJIMotorInstance *)owner;
    LOGERROR("Motor %d offline!", m->motor_id);
    DJIMotorStop(m);
}

void Motor_Init(void) {
    // 配置守护参数
    Daemon_Init_Config_s daemon_config = {
        .reload_count = 50,                    // 50个周期超时
        .init_count = 100,                     // 初始等待100个周期
        .callback = Motor_Offline_Callback,
        .owner_id = motor,                     // 电机实例指针
    };

    // 注册守护
    motor_daemon = DaemonRegister(&daemon_config);
}

// 在CAN接收回调中喂狗
void CAN_Rx_Callback(CANInstance *can) {
    // 解析电机数据...

    // 喂狗
    DaemonReload(motor_daemon);
}
```

---

## 注意事项

- 系统最多支持 `DAEMON_MX_CNT`(64) 个守护实例
- `init_count` 用于设备启动时的等待时间
- 回调函数中应进行安全处理(如停止电机)

---

## 相关链接

- [[daemon]] - 守护模块
- [[DaemonReload]] - 喂狗函数
- [[DaemonIsOnline]] - 在线检测
- [[DaemonTask]] - 守护任务
- [[DaemonInstance]] - 守护实例结构体
- [[Daemon_Init_Config_s]] - 配置结构体
- [[HOME]] - 返回主页

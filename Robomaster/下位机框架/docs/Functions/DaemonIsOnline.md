# DaemonIsOnline

> 检查模块在线状态

#函数 #守护 #离线检测

---

## 函数原型

```c
uint8_t DaemonIsOnline(DaemonInstance *instance);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `instance` | `DaemonInstance*` | 输入 | 守护实例指针 |

---

## 返回值

| 值 | 说明 |
|------|------|
| 1 | 模块在线且工作正常 |
| 0 | 模块离线或异常 |

---

## 功能描述

查询指定守护实例对应的模块是否在线。可用于:
- 控制逻辑中的安全检查
- 状态显示
- 降级策略决策

---

## 使用示例

```c
#include "daemon.h"

DaemonInstance *imu_daemon;
DaemonInstance *motor_daemon;
DaemonInstance *remote_daemon;

void Control_Task(void) {
    // 检查关键设备在线状态
    if (!DaemonIsOnline(remote_daemon)) {
        // 遥控器离线，进入安全模式
        Enter_Safe_Mode();
        return;
    }

    if (!DaemonIsOnline(imu_daemon)) {
        // IMU离线，禁用云台自稳
        Gimbal_SetStabilize(0);
    }

    if (!DaemonIsOnline(motor_daemon)) {
        // 电机离线，停止底盘
        Chassis_Stop();
        return;
    }

    // 正常控制逻辑
    Normal_Control();
}

// 状态监控
void Status_Display(void) {
    LOGINFO("Remote: %s", DaemonIsOnline(remote_daemon) ? "Online" : "Offline");
    LOGINFO("IMU: %s", DaemonIsOnline(imu_daemon) ? "Online" : "Offline");
    LOGINFO("Motor: %s", DaemonIsOnline(motor_daemon) ? "Online" : "Offline");
}
```

---

## 典型应用模式

```c
// 模式1: 快速检查
if (DaemonIsOnline(motor_daemon)) {
    Motor_Run();
}

// 模式2: 多设备检查
uint8_t all_online = DaemonIsOnline(daemon1) &&
                     DaemonIsOnline(daemon2) &&
                     DaemonIsOnline(daemon3);

// 模式3: 降级控制
if (DaemonIsOnline(primary_sensor)) {
    Use_Primary_Control();
} else if (DaemonIsOnline(backup_sensor)) {
    Use_Backup_Control();
} else {
    Enter_Emergency_Mode();
}
```

---

## 注意事项

- 返回值仅反映计数器状态
- 刚注册时可能未收到数据，需等待init_count
- 建议与控制逻辑结合使用

---

## 相关链接

- [[daemon]] - 守护模块
- [[DaemonRegister]] - 注册函数
- [[DaemonReload]] - 喂狗函数
- [[DaemonTask]] - 守护任务
- [[HOME]] - 返回主页

# DaemonReload

> 守护喂狗函数

#函数 #守护 #离线检测

---

## 函数原型

```c
void DaemonReload(DaemonInstance *instance);
```

---

## 参数

| 参数 | 类型 | 方向 | 说明 |
|------|------|------|------|
| `instance` | `DaemonInstance*` | 输入 | 守护实例指针 |

---

## 返回值

无

---

## 功能描述

重置守护实例的计数器为`reload_count`值，相当于"喂狗"操作。应在模块正常接收数据或完成操作时调用。

---

## 调用时机

1. **接收到有效数据时**: CAN/UART接收回调中
2. **完成心跳通信时**: 与设备通信正常时
3. **传感器数据更新时**: 传感器读取成功时

---

## 使用示例

```c
#include "daemon.h"

DaemonInstance *imu_daemon;
DaemonInstance *motor_daemon;
DaemonInstance *remote_daemon;

// CAN接收回调 - 电机数据
void Motor_CAN_Callback(CANInstance *can) {
    // 解析电机数据
    Parse_Motor_Data(can->rx_buff);

    // 喂狗
    DaemonReload(motor_daemon);
}

// UART接收回调 - IMU数据
void IMU_UART_Callback(uint8_t *data, uint16_t len) {
    // 解析IMU数据
    Parse_IMU_Data(data, len);

    // 喂狗
    DaemonReload(imu_daemon);
}

// 遥控器数据处理
void Remote_Process(wbus_rc_info_t *rc) {
    if (rc->valid) {
        // 处理遥控器数据
        Process_RC_Data(rc);

        // 喂狗
        DaemonReload(remote_daemon);
    }
}
```

---

## 工作流程

```
正常流程:
┌──────────────────────────────────────────┐
│ 数据接收 ──> DaemonReload() ──> 计数重置 │
└──────────────────────────────────────────┘
                    ↑
                    │ 周期性
                    │
┌──────────────────────────────────────────┐
│ DaemonTask() ──> 计数递减 ──> 检查超时   │
└──────────────────────────────────────────┘

超时流程:
DaemonTask() ──> 计数=0 ──> 调用callback() ──> 离线处理
```

---

## 注意事项

- 应在接收有效数据后立即调用
- 不应在控制循环中无条件调用
- 与[[DaemonTask]]配合使用

---

## 相关链接

- [[daemon]] - 守护模块
- [[DaemonRegister]] - 注册函数
- [[DaemonIsOnline]] - 在线检测
- [[DaemonTask]] - 守护任务
- [[DaemonInstance]] - 守护实例
- [[HOME]] - 返回主页

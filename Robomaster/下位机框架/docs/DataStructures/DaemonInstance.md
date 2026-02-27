# DaemonInstance

> 守护实例数据结构

#数据结构 #守护 #看门狗

---

## 定义

```c
typedef struct daemon_ins {
    uint16_t reload_count;     // 重载值(超时周期数)
    offline_callback callback; // 离线回调函数
    uint16_t temp_count;       // 当前计数器
    void *owner_id;            // 所属模块指针
} DaemonInstance;
```

---

## 成员说明

| 成员 | 类型 | 说明 |
|------|------|------|
| `reload_count` | `uint16_t` | 超时阈值，喂狗后重置为此值 |
| `callback` | `offline_callback` | 超时时调用的回调函数 |
| `temp_count` | `uint16_t` | 递减计数器，为0时触发回调 |
| `owner_id` | `void*` | 用于识别所属模块 |

---

## 回调函数类型

```c
typedef void (*offline_callback)(void *);
```

回调接收 `owner_id` 作为参数。

---

## 使用示例

```c
DaemonInstance *motor_daemon;

void Motor_Offline_Handler(void *owner) {
    DJIMotorInstance *motor = (DJIMotorInstance *)owner;
    LOGERROR("Motor offline!");
    DJIMotorStop(motor);
}

void Init(void) {
    Daemon_Init_Config_s config = {
        .reload_count = 50,  // 500ms超时
        .callback = Motor_Offline_Handler,
        .owner_id = motor,
    };
    motor_daemon = DaemonRegister(&config);
}

// 收到数据时喂狗
void CAN_Callback(void) {
    DaemonReload(motor_daemon);
}
```

---

## 相关链接

- [[daemon]] - 守护模块
- [[DaemonRegister]] - 注册函数
- [[DaemonReload]] - 喂狗函数
- [[HOME]] - 返回主页

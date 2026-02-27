# DJIMotorInstance

> DJI电机实例数据结构

#数据结构 #电机

---

## 定义

```c
typedef struct {
    DJI_Motor_Measure_s measure;     // 测量数据
    int16_t output_set;              // 输出设定值
    float power_output;              // 功率输出

    CANInstance *motor_can_instance; // CAN实例
    uint8_t sender_group;            // 发送组
    uint8_t message_num;             // 消息编号

    Motor_Type_e motor_type;         // 电机类型
    Motor_Working_Type_e stop_flag;  // 停止标志

    DaemonInstance* daemon;          // 守护实例
} DJIMotorInstance;
```

---

## 成员说明

| 成员 | 类型 | 说明 |
|------|------|------|
| `measure` | [[DJI_Motor_Measure_s]] | 电机反馈数据 |
| `output_set` | `int16_t` | 输出设定(电流/电压) |
| `power_output` | `float` | 功率输出值 |
| `motor_can_instance` | [[CANInstance]]* | CAN通信实例 |
| `sender_group` | `uint8_t` | 发送分组(同组电机一起发) |
| `message_num` | `uint8_t` | 在组内的编号(0-3) |
| `motor_type` | [[Motor_Type_e]] | 电机类型 |
| `stop_flag` | `Motor_Working_Type_e` | 运行/停止状态 |
| `daemon` | [[DaemonInstance]]* | 离线检测 |

---

## 测量数据结构

```c
typedef struct {
    uint16_t last_ecd;        // 上次编码器值
    uint16_t ecd;             // 当前编码器(0-8191)
    float angle_single_round; // 单圈角度(度)
    int16_t speed_rpm;        // 转速(RPM)
    int16_t real_current;     // 实际电流
    uint8_t temperature;      // 温度(°C)
    float total_angle;        // 累计角度
    int32_t total_round;      // 累计圈数
} DJI_Motor_Measure_s;
```

---

## 使用示例

```c
DJIMotorInstance *motor;

// 读取速度
int16_t speed = motor->measure.speed_rpm;

// 读取角度
float angle = motor->measure.total_angle;

// 设置输出
DJIMotorSetRef_Current(motor, 5000);

// 检查在线
if (DaemonIsOnline(motor->daemon)) {
    // 电机在线
}
```

---

## 相关链接

- [[dji_motor]] - DJI电机模块
- [[DJIMotorInit]] - 初始化函数
- [[CANInstance]] - CAN实例
- [[HOME]] - 返回主页

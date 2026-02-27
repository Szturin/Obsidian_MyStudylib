# TEFControl_BaseLib API 手册

## 项目概述

**TEFControl_BaseLib** 是一个基于 **RT-Thread RTOS** 和 **STM32F427** 的 RoboMaster 机器人控制基础库。该项目采用分层架构设计，支持 DJI 电机控制、遥控器通信、裁判系统交互、IMU 姿态解算等功能。

### 技术栈
- **MCU**: STM32F427 (RoboMaster A板)
- **RTOS**: RT-Thread
- **通信**: CAN总线、UART、DMA
- **DSP**: ARM CMSIS-DSP

---

## 架构层次

```
├── RM_BSP/          # 板级支持包 (Board Support Package)
├── RM_APP/          # 应用层模块 (算法、电机、传感器)
└── RM_TASK/         # 任务层 (底盘、云台、发射任务)
```

---

## 一、BSP 层 API

### 1.1 CAN 总线模块 (`bsp_can.h`)

#### 数据结构

```c
// CAN 实例结构体
typedef struct {
    CAN_HandleTypeDef *can_handle;  // CAN句柄
    CAN_TxHeaderTypeDef txconf;     // 发送配置
    uint32_t tx_id;                 // 发送ID
    uint32_t tx_mailbox;            // 邮箱号
    uint8_t tx_buff[8];             // 发送缓存
    uint8_t rx_buff[8];             // 接收缓存
    uint32_t rx_id;                 // 接收ID
    uint8_t rx_len;                 // 接收长度
    void (*can_module_callback)(struct _*);  // 回调函数
    void *id;                       // 模块指针
} CANInstance;

// CAN 初始化配置
typedef struct {
    CAN_HandleTypeDef *can_handle;
    uint32_t tx_id;
    uint32_t rx_id;
    void (*can_module_callback)(CANInstance*);
    void *id;
} CAN_Init_Config_s;
```

#### API 函数

| 函数 | 原型 | 说明 |
|------|------|------|
| `CANRegister` | `CANInstance* CANRegister(CAN_Init_Config_s *config)` | 注册CAN实例，返回实例指针 |
| `CANSetDLC` | `void CANSetDLC(CANInstance *_instance, uint8_t length)` | 设置发送数据帧长度(最大8) |
| `CANTransmit` | `uint8_t CANTransmit(CANInstance *_instance, float timeout)` | 发送CAN消息，timeout单位ms |

#### 常量定义
```c
#define CAN_MX_REGISTER_CNT 16      // 最大CAN设备数
#define MX_CAN_FILTER_CNT (2 * 14)  // 最大过滤器数量
#define DEVICE_CAN_CNT 2            // CAN控制器数量
```

---

### 1.2 UART 模块 (`bsp_uart.h`)

#### 枚举类型
```c
typedef enum {
    USART_TRANSFER_NONE = 0,    // 无传输
    USART_TRANSFER_BLOCKING,    // 阻塞模式
    USART_TRANSFER_IT,          // 中断模式
    USART_TRANSFER_DMA,         // DMA模式
} USART_TRANSFER_MODE;
```

#### API 函数

| 函数 | 原型 | 说明 |
|------|------|------|
| `my_printf` | `int my_printf(UART_HandleTypeDef *huart, const char *format, ...)` | 格式化串口输出 |
| `USARTSend` | `void USARTSend(UART_HandleTypeDef *huart, uint8_t *send_buf, uint16_t send_size, USART_TRANSFER_MODE mode)` | 串口发送数据 |

#### 日志宏
```c
#define LOGPRINT(format, ...)    // 普通打印
#define LOGINFO(format, ...)     // [INFO] 级别
#define LOGERROR(format, ...)    // [ERROR] 级别
#define LOGWARNING(format, ...)  // [WARNING] 级别
```

---

### 1.3 DWT 计时模块 (`bsp_dwt.h`)

#### 数据结构
```c
typedef struct {
    uint32_t s;    // 秒
    uint16_t ms;   // 毫秒
    uint16_t us;   // 微秒
} DWT_Time_t;
```

#### API 函数

| 函数                   | 原型                                           | 说明                   |
| -------------------- | -------------------------------------------- | -------------------- |
| `DWT_Init`           | `void DWT_Init(uint32_t CPU_Freq_mHz)`       | 初始化DWT，参数为CPU频率(MHz) |
| `DWT_GetDeltaT`      | `float DWT_GetDeltaT(uint32_t *cnt_last)`    | 获取时间间隔(秒)            |
| `DWT_GetDeltaT64`    | `double DWT_GetDeltaT64(uint32_t *cnt_last)` | 高精度获取时间间隔            |
| `DWT_GetTimeline_s`  | `float DWT_GetTimeline_s(void)`              | 获取当前时间(秒)            |
| `DWT_GetTimeline_ms` | `float DWT_GetTimeline_ms(void)`             | 获取当前时间(毫秒)           |
| `DWT_GetTimeline_us` | `uint64_t DWT_GetTimeline_us(void)`          | 获取当前时间(微秒)           |
| `DWT_Delay`          | `void DWT_Delay(float Delay)`                | 精确延时(秒)              |
| `DWT_SysTimeUpdate`  | `void DWT_SysTimeUpdate(void)`               | 更新时间轴                |

#### 宏定义
```c
// 代码执行时间测量宏
#define TIME_ELAPSE(dt, code)  // dt为float变量，code为待测代码
```

---

### 1.4 PWM 模块 (`bsp_pwm.h`)

| 函数 | 原型 | 说明 |
|------|------|------|
| `pwm_set_duty` | `void pwm_set_duty(float Duty)` | 设置PWM占空比 |
| `pwm_set_frequency` | `void pwm_set_frequency(int Frequency)` | 设置PWM频率 |

---

### 1.5 板载电源模块 (`bsp_board_power.h`)

```c
#define POWER_1  GET_PIN(H, 2)  // 24V输出1
#define POWER_2  GET_PIN(H, 3)  // 24V输出2
#define POWER_3  GET_PIN(H, 4)  // 24V输出3
#define POWER_4  GET_PIN(H, 5)  // 24V输出4

void BOARD_POWER_INIT(void);    // 初始化板载24V输出
```

---

### 1.6 LED 模块 (`bsp_led.h`)

```c
#define LED0_PIN  GET_PIN(F, 14)
#define LED1_PIN  GET_PIN(E, 11)

void RUNNING_LED_INIT(void);    // 初始化状态指示灯
```

---

## 二、APP 层 API

### 2.1 PID 控制器 (`pid.h`)

#### 数据结构
```c
typedef struct __PID_TypeDef {
    // PID 参数
    float Kp;              // 比例系数
    float Ki;              // 积分系数
    float Kd;              // 微分系数

    float Output_Max;      // 输出上限
    float DeadZone;        // 死区(为0时取消)

    float EIS_Max;         // 积分分离偏差上限
    float EAIS_Max;        // 变积分偏差上限
    float Integral_Max;    // 积分上限

    float Error[3];        // [0]当前,[1]上次,[2]上上次偏差
    float Integral;        // 积分项

    float Output;          // 当前输出
    float Output_Last;     // 上次输出
    float SpeedStep;
    float TargetValue;     // 目标值

    // 函数指针
    float (*Calc)(struct __PID_TypeDef *pid, float Input, float Setpoint);
    void (*RST)(struct __PID_TypeDef *pid);
} PID_TypeDef;
```

#### API 函数

| 函数 | 原型 | 说明 |
|------|------|------|
| `PID_Reset` | `void PID_Reset(PID_TypeDef *PID)` | 重置PID状态 |
| `Position_PID` | `float Position_PID(PID_TypeDef *PID, float Input, float Setpoint)` | 位置式PID计算 |
| `Incremental_PID` | `float Incremental_PID(PID_TypeDef *PID, float Input, float Setpoint)` | 增量式PID计算 |
| `feedforward_control_angle` | `float feedforward_control_angle(float target, float target_last, float K)` | 前馈控制(角度) |

---

### 2.2 DJI 电机模块 (`dji_motor.h`)

#### 数据结构
```c
// 电机测量数据
typedef struct {
    uint16_t last_ecd;           // 上次编码器值
    uint16_t ecd;                // 当前编码器值(0-8191)
    float angle_single_round;    // 单圈角度
    int16_t speed_rpm;           // 转速(RPM)
    int16_t real_current;        // 实际电流
    uint8_t temperature;         // 温度(°C)
    float total_angle;           // 总角度
    int32_t total_round;         // 总圈数
} DJI_Motor_Measure_s;

// 电机实例
typedef struct {
    DJI_Motor_Measure_s measure;     // 测量值
    int16_t output_set;              // 输出设定值
    float power_output;              // 功率输出
    CANInstance *motor_can_instance; // CAN实例
    uint8_t sender_group;            // 发送组
    uint8_t message_num;             // 消息号
    Motor_Type_e motor_type;         // 电机类型
    Motor_Working_Type_e stop_flag;  // 停止标志
    DaemonInstance* daemon;          // 守护实例
} DJIMotorInstance;
```

#### 电机类型枚举
```c
typedef enum {
    MOTOR_TYPE_NONE = 0,
    GM6020,   // 云台电机
    M3508,    // 底盘电机
    M2006,    // 拨弹电机
    LK9025,
    HT04,
} Motor_Type_e;
```

#### API 函数

| 函数 | 原型 | 说明 |
|------|------|------|
| `DJIMotorInit` | `DJIMotorInstance* DJIMotorInit(Motor_Init_Config_s *config)` | 注册DJI电机，返回实例指针 |
| `DJIMotorSetRef_Current` | `void DJIMotorSetRef_Current(DJIMotorInstance *motor, int16_t current)` | 设置电机电流参考值 |
| `DJIMotorControl` | `void DJIMotorControl()` | 电机控制任务(需周期调用) |
| `DJIMotorStop` | `void DJIMotorStop(DJIMotorInstance *motor)` | 停止电机 |
| `DJIMotorEnable` | `void DJIMotorEnable(DJIMotorInstance *motor)` | 使能电机 |

#### 常量定义
```c
#define DJI_MOTOR_CNT 12                    // 最大电机数量
#define SPEED_SMOOTH_COEF 0.95f             // 速度滤波系数
#define CURRENT_SMOOTH_COEF 0.9f            // 电流滤波系数
#define ECD_ANGLE_COEF_DJI 0.043945f        // 编码器转角度系数(360/8192)
```

---

### 2.3 遥控器模块 (`remoter_uart.h`)

#### 数据结构
```c
typedef struct {
    struct {
        int16_t ch1, ch2, ch3, ch4;  // 摇杆通道1-4
        int16_t SA, SB, SC, SD;      // 拨片通道1-4
        int16_t SE, SF, SG, SH;      // 拨片通道5-8
        int16_t LD, RD;              // 旋钮通道1-2
        int16_t LS, RS;              // 滑块通道1-2
    } remote;
} wbus_rc_info_t;
```

#### API 函数

| 函数 | 原型 | 说明 |
|------|------|------|
| `RemoteInit` | `wbus_rc_info_t* RemoteInit(void)` | 初始化遥控器，返回数据指针 |
| `parse_wbus_data` | `void parse_wbus_data(wbus_rc_info_t *rc_wbus, uint8_t *buff)` | 解析WBUS协议数据 |

#### 常量
```c
#define WBUS_BUFLEN 25  // WBUS数据长度
```

---

### 2.4 JY901 IMU 模块 (`JY901.h`)

#### 数据结构
```c
typedef struct {
    float angle[3];  // [0]Roll, [1]Pitch, [2]Yaw
} Angle;

typedef struct {
    float a[3];      // 加速度 X/Y/Z
} Acc;

typedef struct {
    float w[3];      // 角速度 X/Y/Z
} SGyro;

typedef struct User_USART {
    uint8_t Rx_flag;
    uint8_t Rx_len;
    uint8_t frame_head;
    uint8_t RxBuffer[RXBUFFER_LEN];
    Angle angle;
    Acc acc;
    SGyro w;
} User_USART;

extern User_USART JY901_data;  // 全局IMU数据
```

#### API 函数

| 函数 | 原型 | 说明 |
|------|------|------|
| `JY901_Init` | `void JY901_Init(void)` | 初始化JY901 |
| `imu_uart_init` | `void imu_uart_init(void)` | 初始化IMU串口 |
| `JY901_Process` | `void JY901_Process(size_t size)` | 处理IMU数据 |
| `User_USART_Init` | `void User_USART_Init(User_USART *Data)` | 初始化用户串口数据结构 |
| `error_angle_calc` | `float error_angle_calc(float target_angle, float now_angle)` | 计算角度误差 |
| `Serial_JY61P_Zero_Yaw` | `void Serial_JY61P_Zero_Yaw(void)` | Yaw轴归零 |

---

### 2.5 Daemon 守护模块 (`daemon.h`)

#### 数据结构
```c
typedef void (*offline_callback)(void *);  // 离线回调函数类型

typedef struct daemon_ins {
    uint16_t reload_count;      // 重载值
    offline_callback callback;  // 异常处理回调
    uint16_t temp_count;        // 当前计数
    void *owner_id;             // 所属模块ID
} DaemonInstance;

typedef struct {
    uint16_t reload_count;      // 重载值
    uint16_t init_count;        // 初始等待时间
    offline_callback callback;  // 异常回调
    void *owner_id;             // 所属模块地址
} Daemon_Init_Config_s;
```

#### API 函数

| 函数 | 原型 | 说明 |
|------|------|------|
| `DaemonRegister` | `DaemonInstance* DaemonRegister(Daemon_Init_Config_s *config)` | 注册守护实例 |
| `DaemonReload` | `void DaemonReload(DaemonInstance *instance)` | 喂狗/重载计数器 |
| `DaemonIsOnline` | `uint8_t DaemonIsOnline(DaemonInstance *instance)` | 检查模块是否在线(1=在线) |
| `DaemonTask` | `void DaemonTask()` | 守护任务(需周期调用) |

---

### 2.6 消息队列模块 (`message_queue.h`)

#### 数据结构
```c
typedef struct {
    rt_mq_t mq;                          // RT-Thread消息队列句柄
    size_t msg_size;                     // 消息大小
    size_t queue_size;                   // 队列大小
    char mq_name[MAX_MSG_NAME_LENGTH];   // 队列名称
    int is_subscribed;                   // 是否已订阅
} MsgQueueManager_t;
```

#### API 函数

| 函数 | 原型 | 说明 |
|------|------|------|
| `CMD_Init` | `void CMD_Init()` | 初始化消息队列系统 |
| `CMD_RegisterTopicQueue` | `rt_err_t CMD_RegisterTopicQueue(const char *mq_name, size_t msg_size, size_t queue_size)` | 注册消息主题 |
| `CMD_Publish` | `rt_err_t CMD_Publish(const char *mq_name, const void *msg, size_t msg_size)` | 发布消息 |
| `CMD_Subscribe` | `rt_err_t CMD_Subscribe(const char *mq_name, void *msg, uint32_t timeout)` | 订阅消息 |

#### 常量
```c
#define MAX_MQ_COUNT 50           // 最大消息队列数
#define MAX_MSG_NAME_LENGTH 100   // 最大名称长度
```

---

### 2.7 环形缓冲区模块 (`ringbuffer.h`)

#### 数据结构
```c
typedef struct {
    uint32_t w;                       // 写指针
    uint32_t r;                       // 读指针
    uint8_t buffer[RINGBUFFER_SIZE];  // 缓冲区
    uint32_t itemCount;               // 数据计数
} ringbuffer_t;
```

#### API 函数

| 函数 | 原型 | 说明 |
|------|------|------|
| `ringbuffer_init` | `void ringbuffer_init(ringbuffer_t *rb)` | 初始化环形缓冲区 |
| `ringbuffer_is_full` | `uint8_t ringbuffer_is_full(ringbuffer_t *rb)` | 检查缓冲区是否满 |
| `ringbuffer_is_empty` | `uint8_t ringbuffer_is_empty(ringbuffer_t *rb)` | 检查缓冲区是否空 |
| `ringbuffer_write` | `int8_t ringbuffer_write(ringbuffer_t *rb, uint8_t *data, uint32_t num)` | 写入数据 |
| `ringbuffer_read` | `int8_t ringbuffer_read(ringbuffer_t *rb, uint8_t *data, uint32_t num)` | 读取数据 |

---

### 2.8 蜂鸣器模块 (`buzzer_app.h`)

#### 音符频率定义
```c
#define NOTE_C4  261   // Do (C4)
#define NOTE_D4  294   // Re (D4)
#define NOTE_E4  329   // Mi (E4)
#define NOTE_F4  349   // Fa (F4)
#define NOTE_G4  392   // Sol (G4)
#define NOTE_A4  440   // La (A4)
#define NOTE_B4  493   // Si (B4)
#define NOTE_C5  523   // Do (C5)
```

#### 节拍定义
```c
#define BEAT_QUARTER  250   // 四分之一拍 (ms)
#define BEAT_EIGHTH   125   // 八分之一拍
#define BEAT_HALF     500   // 半拍
#define BEAT_DOTTED   375   // 附点四分之一拍
```

#### API 函数
```c
void SYSTEM_MUSIC();  // 播放系统开机音乐
```

---

### 2.9 数学工具 (`math.h`)

```c
int map_int(int value, int from_min, int from_max, int to_min, int to_max);
// 整数映射函数：将value从[from_min, from_max]映射到[to_min, to_max]
```

---

## 三、TASK 层 API

### 3.1 机器人初始化 (`robot_init.h`)

```c
void Robot_Init(void);  // 整车初始化（注册所有模块）
```

---

### 3.2 底盘任务 (`chassis_task.h`)

#### 数据结构
```c
// 底盘控制参数
typedef struct {
    float vx_set, vy_set, wz_set;                      // 速度设定
    float speed_lf_set, speed_lb_set;                  // 左前、左后轮速度
    float speed_rb_set, speed_rf_set;                  // 右后、右前轮速度
} Chassis_Ctrl_Parm_s;

// 底盘上传数据
typedef struct {
    float speed_lf, speed_lb, speed_rb, speed_rf;     // 四轮实际速度
} Chassis_UploadData_s;

// 底盘模式
typedef enum {
    CHASSIS_FREE = 0,           // 自由模式
    CHASSIS_ROTATE,             // 小陀螺模式
    CHASSIS_FOLLOW_GIMBAL_YAW,  // 跟随云台模式
    CHASSIS_ZERO_FORCE,         // 零力矩模式
} chassis_mode_e;

// 底盘命令结构体
typedef struct {
    float vx, vy, wz;           // 速度指令
    float offset_angel;         // 偏移角度
    chassis_mode_e mode;        // 运行模式
} Chassis_Command_s;

// 功率控制数据
typedef struct {
    float chassis_power_mx;        // 最大功率
    float chassis_buffer_energy;   // 缓冲能量
} Chassis_Power_Data_s;
```

#### API 函数

| 函数 | 原型 | 说明 |
|------|------|------|
| `ChassisInit` | `void ChassisInit()` | 底盘初始化 |
| `ChassisTask` | `void ChassisTask()` | 底盘控制任务(周期5ms) |

---

### 3.3 云台任务 (`gimbal_task.h`)

#### 数据结构
```c
// IMU数据
typedef struct {
    float yaw_angle, yaw_speed;
    float pitch_angle, pitch_speed;
} imudata_t;

// 云台上传数据
typedef struct {
    imudata_t imuData;
    float yaw_target_last;
    float pitch_target_last;
} Gimbal_UploadData_s;

// 云台命令
typedef struct {
    float yaw_set;
    float pitch_set;
} Gimbal_Command_s;
```

#### API 函数

| 函数 | 原型 | 说明 |
|------|------|------|
| `GimbalInit` | `void GimbalInit()` | 云台初始化 |
| `GimbalTask` | `void GimbalTask(void)` | 云台控制任务(周期5ms) |

---

### 3.4 发射任务 (`shoot_task.h`)

#### 数据结构
```c
// 发射上传数据
typedef struct {
    float speed_friction_l, speed_friction_r;  // 摩擦轮速度
    float speed_loader, angel_loader;          // 拨弹轮速度/角度
} Shoot_UploadData_s;

// 摩擦轮模式
typedef enum {
    FRICTION_OFF = 0,
    FRICTION_ON,
} friction_mode_e;

// 发射模式
typedef enum {
    OFF = 0,
    FREE_MODE,    // 手动模式
    VISION_MODE,  // 视觉模式
} shoot_mode_e;

// 射击模式
typedef enum {
    ONCE = 0,  // 单发
    AUTO,      // 连发
} Fire_mode_e;

// 热量限制状态
typedef enum {
    UNDER_LIMIT = 0,
    OVER_LIMIT,
} shoot_heat_limit_e;

// 发射命令
typedef struct {
    friction_mode_e friction_mode;   // 摩擦轮模式
    Fire_mode_e FIRE_mode_rc;        // 射击模式
    shoot_mode_e mode_rc;            // 瞄准模式
    shoot_heat_limit_e heat_limit;   // 热量限制
    uint8_t FIRE_AUTO_FLAG;          // 全自动标志
    uint8_t FIRE_FLAG;               // 射击标志
    uint8_t RELOAD_FLAG;             // 装弹标志
} Shoot_Command_s;
```

#### API 函数

| 函数 | 原型 | 说明 |
|------|------|------|
| `ShootInit` | `void ShootInit(void)` | 发射系统初始化 |
| `ShootTask` | `void ShootTask(void)` | 发射控制任务(周期5ms) |

---

### 3.5 命令解析任务 (`cmd_task.h`)

#### 数据结构
```c
typedef struct {
    float rc_fb_value;       // 遥控器前后值
    float rc_lr_value;       // 遥控器左右值
    int16_t mouse_x_value;   // 鼠标X
    int16_t mouse_y_value;   // 鼠标Y
} RefereeCtrlData;
```

#### API 函数

| 函数 | 原型 | 说明 |
|------|------|------|
| `CMD_InitQueues` | `void CMD_InitQueues(void)` | 初始化命令队列 |
| `CMD_TASK` | `void CMD_TASK(void)` | 命令解析任务 |
| `Keyboard_Down_detect` | `void Keyboard_Down_detect()` | 键盘按下检测 |

---

### 3.6 串口任务 (`uart_task.h`)

#### DMA缓冲区
```c
extern uint8_t uart1_rx_dma_buffer[WBUS_BUFLEN];         // 遥控器
extern uint8_t uart2_rx_dma_buffer[BUFFER_SIZE];         // 调试
extern uint8_t uart3_rx_dma_buffer[RE_RX_BUFFER_SIZE];   // 裁判系统
extern uint8_t uart6_rx_dma_buffer[RE_RX_BUFFER_SIZE];   // 裁判系统
extern uint8_t uart7_rx_dma_buffer[BUFFER_SIZE];
extern uint8_t uart8_rx_dma_buffer[BUFFER_SIZE_SMALL];
```

#### API 函数

| 函数 | 原型 | 说明 |
|------|------|------|
| `UartTask` | `void UartTask(void)` | 串口任务 |
| `AutoAim_DeviceInit` | `AutoAimData* AutoAim_DeviceInit()` | 初始化自瞄设备 |
| `uart_ringbuffer_init` | `void uart_ringbuffer_init(void)` | 初始化串口环形缓冲区 |

---

### 3.7 TEF 协议模块 (`tef_protocol.h`)

#### 数据结构
```c
// 数据包结构
typedef struct {
    uint8_t data_type;  // 数据类型
    uint8_t data;       // 数据
} DataPacket;

// 自瞄数据
typedef struct {
    uint8_t auto_aim_enabled;  // 自瞄使能(1=开启)
    float pitch_offset;        // Pitch偏移(度)
    float yaw_offset;          // Yaw偏移(度)
    uint8_t fire_flag;         // 开火标志
    uint8_t receive_flag;      // 接收标志
} AutoAimData;
```

#### API 函数

| 函数 | 原型 | 说明 |
|------|------|------|
| `parse_buffer` | `int parse_buffer(uint8_t *buffer, size_t size, DataPacket* data)` | 解析通用数据包 |
| `VisionAim_Parse_data` | `int VisionAim_Parse_data(const uint8_t *buffer, AutoAimData* aim_data, size_t size)` | 解析视觉自瞄数据 |
| `task_parse_buffer` | `int task_parse_buffer(uint8_t *buffer, size_t size, DataPacket* task_data)` | 解析任务数据包 |

---

## 四、裁判系统 API

### 4.1 裁判系统核心 (`rm_referee.h`)

#### 主要数据结构

```c
// 裁判系统ID信息
typedef struct {
    uint8_t Robot_Color;        // 机器人颜色
    uint16_t Robot_ID;          // 本机器人ID
    uint16_t Cilent_ID;         // 客户端ID
    uint16_t Receiver_Robot_ID; // 接收者ID
} referee_id_t;

// 裁判系统完整数据
typedef struct {
    referee_id_t referee_id;
    xFrameHeader FrameHeader;
    uint16_t CmdID;
    ext_game_state_t GameState;                        // 0x0001 比赛状态
    ext_game_result_t GameResult;                      // 0x0002 比赛结果
    ext_game_robot_HP_t GameRobotHP;                   // 0x0003 机器人血量
    ext_event_data_t EventData;                        // 0x0101 场地事件
    ext_supply_projectile_action_t SupplyProjectileAction; // 0x0102 补给站
    ext_game_robot_state_t GameRobotState;             // 0x0201 机器人状态
    ext_power_heat_data_t PowerHeatData;               // 0x0202 功率热量
    ext_game_robot_pos_t GameRobotPos;                 // 0x0203 机器人位置
    ext_buff_musk_t BuffMusk;                          // 0x0204 增益
    aerial_robot_energy_t AerialRobotEnergy;           // 0x0205 空中机器人能量
    ext_robot_hurt_t RobotHurt;                        // 0x0206 伤害状态
    ext_shoot_data_t ShootData;                        // 0x0207 射击数据
    Communicate_ReceiveData_t ReceiveData;             // 0x0301 交互数据
    ext_robot_command_t RobotCommand;                  // 0x0304 键鼠控制
    uint8_t init_flag;
} referee_info_t;
```

#### API 函数

| 函数 | 原型 | 说明 |
|------|------|------|
| `RefereeInit` | `referee_info_t* RefereeInit()` | 初始化裁判系统 |
| `RefereeSend` | `void RefereeSend(uint8_t *send, uint16_t tx_len)` | 发送裁判系统数据 |
| `RefereeRxCallback` | `void RefereeRxCallback(uint8_t *buff)` | 接收回调 |
| `RefereeUART_Init` | `void RefereeUART_Init()` | 初始化裁判系统串口 |

---

### 4.2 裁判系统UI (`referee_UI.h`)

#### API 函数

| 函数 | 原型 | 说明 |
|------|------|------|
| `UIDelete` | `void UIDelete(referee_id_t *_id, uint8_t Del_Operate, uint8_t Del_Layer)` | 删除UI图层 |
| `UILineDraw` | `void UILineDraw(Graph_Data_t *graph, char graphname[3], uint32_t Graph_Operate, uint32_t Graph_Layer, uint32_t Graph_Color, uint32_t Graph_Width, uint32_t Start_x, uint32_t Start_y, uint32_t End_x, uint32_t End_y)` | 绘制直线 |
| `UIRectangleDraw` | `void UIRectangleDraw(Graph_Data_t *graph, char graphname[3], uint32_t Graph_Operate, uint32_t Graph_Layer, uint32_t Graph_Color, uint32_t Graph_Width, uint32_t Start_x, uint32_t Start_y, uint32_t End_x, uint32_t End_y)` | 绘制矩形 |
| `UICircleDraw` | `void UICircleDraw(Graph_Data_t *graph, char graphname[3], uint32_t Graph_Operate, uint32_t Graph_Layer, uint32_t Graph_Color, uint32_t Graph_Width, uint32_t Start_x, uint32_t Start_y, uint32_t Graph_Radius)` | 绘制圆形 |
| `UIOvalDraw` | `void UIOvalDraw(Graph_Data_t *graph, char graphname[3], uint32_t Graph_Operate, uint32_t Graph_Layer, uint32_t Graph_Color, uint32_t Graph_Width, uint32_t Start_x, uint32_t Start_y, uint32_t end_x, uint32_t end_y)` | 绘制椭圆 |
| `UIArcDraw` | `void UIArcDraw(Graph_Data_t *graph, char graphname[3], uint32_t Graph_Operate, uint32_t Graph_Layer, uint32_t Graph_Color, uint32_t Graph_StartAngle, uint32_t Graph_EndAngle, uint32_t Graph_Width, uint32_t Start_x, uint32_t Start_y, uint32_t end_x, uint32_t end_y)` | 绘制圆弧 |
| `UIFloatDraw` | `void UIFloatDraw(Graph_Data_t *graph, char graphname[3], uint32_t Graph_Operate, uint32_t Graph_Layer, uint32_t Graph_Color, uint32_t Graph_Size, uint32_t Graph_Digit, uint32_t Graph_Width, uint32_t Start_x, uint32_t Start_y, int32_t Graph_Float)` | 绘制浮点数 |
| `UIIntDraw` | `void UIIntDraw(Graph_Data_t *graph, char graphname[3], uint32_t Graph_Operate, uint32_t Graph_Layer, uint32_t Graph_Color, uint32_t Graph_Size, uint32_t Graph_Width, uint32_t Start_x, uint32_t Start_y, int32_t Graph_Integer)` | 绘制整数 |
| `UICharDraw` | `void UICharDraw(String_Data_t *graph, char graphname[3], uint32_t Graph_Operate, uint32_t Graph_Layer, uint32_t Graph_Color, uint32_t Graph_Size, uint32_t Graph_Width, uint32_t Start_x, uint32_t Start_y, char *fmt, ...)` | 绘制字符串 |
| `UIGraphRefresh` | `void UIGraphRefresh(referee_id_t *_id, int cnt, ...)` | 刷新图形 |
| `UICharRefresh` | `void UICharRefresh(referee_id_t *_id, String_Data_t string_Data)` | 刷新字符 |

#### UI 图形类型枚举
```c
typedef enum {
    UI_Graph_Line = 0,      // 直线
    UI_Graph_Rectangle = 1, // 矩形
    UI_Graph_Circle = 2,    // 整圆
    UI_Graph_Ellipse = 3,   // 椭圆
    UI_Graph_Arc = 4,       // 圆弧
    UI_Graph_Float = 5,     // 浮点型
    UI_Graph_Int = 6,       // 整形
    UI_Graph_Char = 7,      // 字符型
} UI_Graph_Type_e;
```

#### UI 颜色枚举
```c
typedef enum {
    UI_Color_Main = 0,         // 红蓝主色
    UI_Color_Yellow = 1,
    UI_Color_Green = 2,
    UI_Color_Orange = 3,
    UI_Color_Purplish_red = 4, // 紫红色
    UI_Color_Pink = 5,
    UI_Color_Cyan = 6,         // 青色
    UI_Color_Black = 7,
    UI_Color_White = 8,
} UI_Graph_Color_e;
```

---

### 4.3 UI 任务 (`referee_task.h`)

| 函数 | 原型 | 说明 |
|------|------|------|
| `UITaskInit` | `referee_info_t* UITaskInit(UART_HandleTypeDef *referee_usart_handle, Referee_Interactive_info_t *UI_data)` | 初始化UI任务 |
| `MyUIInit` | `void MyUIInit()` | 自定义UI初始化 |
| `UITask` | `void UITask()` | UI刷新任务(周期10ms) |
| `UI_event_callback` | `void UI_event_callback()` | UI事件回调 |
| `UI_CMD` | `Referee_Interactive_info_t* UI_CMD()` | 获取UI命令数据 |

---

## 五、通用定义 (`general_def.h`)

### 数学常量
```c
#define PI                  3.1415926535f
#define PI2                 (PI * 2.0f)
#define RAD_2_DEGREE        57.2957795f      // 180/PI
#define DEGREE_2_RAD        0.01745329252f   // PI/180
#define RPM_2_ANGLE_PER_SEC 6.0f             // 360/60s
#define RPM_2_RAD_PER_SEC   0.104719755f     // 2PI/60s
```

### 底盘参数
```c
#define CHASSIS_VX_RC_SEN   0.002f   // X方向遥控灵敏度
#define CHASSIS_VY_RC_SEN   0.002f   // Y方向遥控灵敏度
#define CHASSIS_WZ_RC_SEN   0.01f    // 旋转遥控灵敏度
#define MAX_Motor_SPeed     3.0f     // 最大速度(m/s)
#define M3508_MOTOR_RPM_TO_VECTOR  0.0004158097f  // RPM转线速度系数
#define CHASSISMOTOR_TO_CENTER 0.2723967694f      // 电机到中心距离(m)
```

### 云台参数
```c
#define Motor_Ecd_to_Rad    0.000766990394f  // 编码器转弧度(2PI/8192)
#define Half_ecd_range      4096
#define ecd_range           8191
#define GIMBAL_YAW_RC_SEN   0.001287f
#define GIMBAL_PIT_RC_SEN   0.00115f
```

### 遥控器通道比例
```c
#define R_ch1 3  // 通道1比例
#define R_ch2 1  // 通道2比例
#define R_ch3 1  // 通道3比例
#define R_ch4 1  // 通道4比例
```

---

## 六、线程架构

| 线程名 | 优先级 | 栈大小 | 周期 | 功能 |
|--------|--------|--------|------|------|
| motor | 10 | 2048 | 1ms | DJI电机控制 |
| uart | 11 | 4096 | - | 串口数据处理 |
| gimbal | 12 | 2048 | 5ms | 云台控制 |
| chassis | 13 | 1536 | 5ms | 底盘控制 |
| shoot | 14 | 1536 | 5ms | 发射控制 |
| cmd | 15 | 4096 | 5ms | 命令解析 |
| WDG | 16 | 1536 | 10ms | 守护/看门狗 |
| referee_ui | 17 | 2048 | 10ms | 裁判系统UI |
| LED1 | 20 | 512 | 80ms | 状态指示灯1 |
| LED2 | 20 | 512 | 80ms | 状态指示灯2 |
| music | 20 | 1024 | - | 开机提示音 |

---

## 七、使用示例

### 7.1 电机初始化示例
```c
// 定义电机初始化配置
Motor_Init_Config_s motor_config = {
    .motor_type = M3508,
    .can_init_config = {
        .can_handle = &hcan1,
        .tx_id = 0x200,
        .rx_id = 0x201,
        .can_module_callback = Motor_Callback,
    }
};

// 注册电机
DJIMotorInstance *motor = DJIMotorInit(&motor_config);

// 设置电机电流
DJIMotorSetRef_Current(motor, 1000);
```

### 7.2 PID 控制示例
```c
// 定义PID结构体
PID_TypeDef speed_pid = {
    .Kp = 10.0f,
    .Ki = 0.5f,
    .Kd = 0.0f,
    .Output_Max = 16000,
    .Integral_Max = 5000,
};

// 计算PID输出
float output = Position_PID(&speed_pid, current_speed, target_speed);
```

### 7.3 消息队列示例
```c
// 注册消息主题
CMD_RegisterTopicQueue("chassis_cmd", sizeof(Chassis_Command_s), 10);

// 发布消息
Chassis_Command_s cmd = {.vx = 1.0f, .vy = 0.0f, .wz = 0.0f};
CMD_Publish("chassis_cmd", &cmd, sizeof(cmd));

// 订阅消息
Chassis_Command_s recv_cmd;
CMD_Subscribe("chassis_cmd", &recv_cmd, 100);
```

---

## 八、文件结构

```
TEFControl_BaseLib-main/
├── applications/
│   ├── main.c                    # 主程序入口
│   ├── RM_APP/                   # 应用层
│   │   ├── algorithm/
│   │   │   ├── math/             # 数学工具
│   │   │   └── PID/              # PID控制器
│   │   ├── buzzer/               # 蜂鸣器
│   │   ├── daemon/               # 守护模块
│   │   ├── imu/JY901/            # IMU驱动
│   │   ├── keyboard/             # 键盘控制
│   │   ├── message_queue/        # 消息队列
│   │   ├── motor/DJImotor/       # DJI电机驱动
│   │   ├── referee/              # 裁判系统
│   │   ├── remote/               # 遥控器
│   │   └── ringbuffer/           # 环形缓冲区
│   ├── RM_BSP/                   # 板级支持包
│   │   ├── board_power/          # 板载电源
│   │   ├── can/                  # CAN总线
│   │   ├── dwt/                  # DWT计时
│   │   ├── led/                  # LED指示
│   │   ├── pwm/                  # PWM输出
│   │   └── uart/                 # 串口通信
│   └── RM_TASK/                  # 任务层
│       ├── chassic/              # 底盘任务
│       ├── cmd_parse/            # 命令解析
│       ├── gimbal/               # 云台任务
│       └── shoot/                # 发射任务
└── board/                        # 板级配置
```

---

## 版本信息

- **版本**: 1.0
- **更新日期**: 2025年
- **维护者**: TEF战队

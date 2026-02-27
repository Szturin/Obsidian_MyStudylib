

> **教学目标**：通过本教程，你将学会如何从零开始构建一个高度封装、易于使用的DM电机C++驱动类。本教程不仅提供参考代码，更重要的是教会你**设计思路**和**实现原理**，让你能够独立编写嵌入式面向对象代码。

---

## 📚 目录

### [第1章：现有C代码深度解析](#第1章现有c代码深度解析)
- [1.1 三层架构剖析](#11-三层架构剖析)
- [1.2 motor_t数据结构详解](#12-motor_t数据结构详解)
- [1.3 CAN通信协议详解](#13-can通信协议详解)
  - [1.3.1 帧ID计算规则](#131-帧id计算规则)
  - [1.3.2 MIT模式数据打包](#132-mit模式数据打包)
  - [1.3.3 位置模式数据打包](#133-位置模式数据打包)
  - [1.3.4 速度模式数据打包](#134-速度模式数据打包)
  - [1.3.5 混合模式数据打包](#135-混合模式数据打包)
  - [1.3.6 float_to_uint算法原理](#136-float_to_uint算法原理)
  - [1.3.7 反馈数据解析](#137-反馈数据解析)
- [1.4 现有实现的优缺点分析](#14-现有实现的优缺点分析)

### [第2章：面向对象设计思路](#第2章面向对象设计思路)
- [2.1 为什么要用OOP？](#21-为什么要用oop)
- [2.2 设计模式选择与权衡](#22-设计模式选择与权衡)
  - [2.2.1 策略模式：是否需要？](#221-策略模式是否需要)
  - [2.2.2 工厂模式：是否需要？](#222-工厂模式是否需要)
  - [2.2.3 单例模式：是否需要？](#223-单例模式是否需要)
  - [2.2.4 最终决策：简单的单类设计](#224-最终决策简单的单类设计)
- [2.3 接口设计原则](#23-接口设计原则)
  - [2.3.1 构造函数设计](#231-构造函数设计)
  - [2.3.2 公开方法设计](#232-公开方法设计)
  - [2.3.3 私有成员设计](#233-私有成员设计)
- [2.4 UML类图设计](#24-uml类图设计)

### [第3章：逐步实现DMMotor类](#第3章逐步实现dmmotor类)
- [3.1 头文件设计（dm_motor.hpp）](#31-头文件设计dm_motorhpp)
  - [3.1.1 Config结构体设计](#311-config结构体设计)
  - [3.1.2 Feedback结构体设计](#312-feedback结构体设计)
  - [3.1.3 公开接口声明](#313-公开接口声明)
  - [3.1.4 私有成员声明](#314-私有成员声明)
- [3.2 构造函数实现](#32-构造函数实现)
  - [3.2.1 参数校验逻辑](#321-参数校验逻辑)
  - [3.2.2 成员初始化列表](#322-成员初始化列表)
- [3.3 enable/disable实现](#33-enabledisable实现)
  - [3.3.1 CAN协议细节](#331-can协议细节)
  - [3.3.2 完整代码实现](#332-完整代码实现)
- [3.4 setMIT方法实现（重点）](#34-setmit方法实现重点)
  - [3.4.1 参数检查与裁剪](#341-参数检查与裁剪)
  - [3.4.2 floatToUint转换算法](#342-floattouint转换算法)
  - [3.4.3 位打包技巧](#343-位打包技巧)
  - [3.4.4 CAN帧发送](#344-can帧发送)
  - [3.4.5 完整代码实现](#345-完整代码实现)
- [3.5 setPosition方法实现](#35-setposition方法实现)
- [3.6 setSpeed方法实现](#36-setspeed方法实现)
- [3.7 setHybrid方法实现](#37-sethybrid方法实现)
- [3.8 onCANReceive反馈解析](#38-oncanreceive反馈解析)
  - [3.8.1 uintToFloat转换算法](#381-uinttofloat转换算法)
  - [3.8.2 位解包技巧](#382-位解包技巧)
  - [3.8.3 完整代码实现](#383-完整代码实现)
- [3.9 辅助函数实现](#39-辅助函数实现)
  - [3.9.1 floatToUint算法推导](#391-floattouint算法推导)
  - [3.9.2 uintToFloat算法推导](#392-uinttofloat算法推导)
  - [3.9.3 sendCANFrame封装](#393-sendcanframe封装)

### [第4章：实战示例](#第4章实战示例)
- [4.1 单电机控制示例](#41-单电机控制示例)
  - [4.1.1 电机配置与创建](#411-电机配置与创建)
  - [4.1.2 初始化流程](#412-初始化流程)
  - [4.1.3 控制循环](#413-控制循环)
  - [4.1.4 CAN接收回调](#414-can接收回调)
  - [4.1.5 完整代码](#415-完整代码)
- [4.2 多电机控制示例](#42-多电机控制示例)
  - [4.2.1 配置多个电机实例](#421-配置多个电机实例)
  - [4.2.2 CAN ID管理](#422-can-id管理)
  - [4.2.3 时序协调策略](#423-时序协调策略)
  - [4.2.4 完整代码](#424-完整代码)
- [4.3 CAN接收回调集成](#43-can接收回调集成)
- [4.4 完整的motor_task改造](#44-完整的motor_task改造)

### [第5章：性能优化与最佳实践](#第5章性能优化与最佳实践)
- [5.1 内存分析](#51-内存分析)
  - [5.1.1 DMMotor对象大小估算](#511-dmmotor对象大小估算)
  - [5.1.2 栈对象 vs 全局对象](#512-栈对象-vs-全局对象)
  - [5.1.3 避免动态内存分配](#513-避免动态内存分配)
- [5.2 CAN带宽优化](#52-can带宽优化)
  - [5.2.1 带宽计算](#521-带宽计算)
  - [5.2.2 发送频率控制](#522-发送频率控制)
  - [5.2.3 多电机时序错开](#523-多电机时序错开)
- [5.3 关键函数内联](#53-关键函数内联)
- [5.4 代码可读性最佳实践](#54-代码可读性最佳实践)
  - [5.4.1 命名规范](#541-命名规范)
  - [5.4.2 注释规范](#542-注释规范)

### [第6章：调试与常见问题](#第6章调试与常见问题)
- [6.1 电机无响应排查](#61-电机无响应排查)
- [6.2 CAN通信错误处理](#62-can通信错误处理)
- [6.3 数据异常分析](#63-数据异常分析)
- [6.4 多电机ID冲突问题](#64-多电机id冲突问题)

### [附录](#附录)
- [附录A：完整代码参考](#附录a完整代码参考)
  - [A.1 dm_motor.hpp](#a1-dm_motorhpp)
  - [A.2 dm_motor.cpp](#a2-dm_motorcpp)
  - [A.3 example_single_motor.cpp](#a3-example_single_motorcpp)
  - [A.4 example_multi_motor.cpp](#a4-example_multi_motorcpp)
- [附录B：CAN协议速查表](#附录bcan协议速查表)
- [附录C：寄存器地址速查表](#附录c寄存器地址速查表)

---

## 学习路线图

```
现有C代码分析 (第1章)
       ↓
识别问题与改进点
       ↓
OOP设计思路 (第2章)
       ↓
逐步实现DMMotor类 (第3章)
       ↓
实战应用 (第4章)
       ↓
性能优化 (第5章)
       ↓
调试技巧 (第6章)
```

---

## 💡 如何使用本教程

1. **先阅读第1章**：理解现有C代码的工作原理和CAN协议细节
2. **学习第2章**：掌握OOP设计思路和设计模式选择理由
3. **重点学习第3章**：跟随详细讲解，尝试自己实现每个方法
4. **实践第4章**：运行示例代码，理解如何使用
5. **优化第5章**：学习性能优化技巧
6. **备查第6章**：遇到问题时查阅调试方法

**建议**：边学边写，不要直接复制代码。理解原理后自己实现，才能真正掌握。

---

# 第1章：现有C代码深度解析

在开始面向对象重构之前，我们必须深入理解现有的C语言实现。这一章将带你逐行分析现有代码的架构、数据结构和CAN通信协议。

## 1.1 三层架构剖析

现有的DM电机控制代码采用了经典的分层架构设计：

```
┌─────────────────────────────────────────────────────────┐
│  应用层 (motor_task.c)                                 │
│  ┌─────────────────────────────────────────────────┐   │
│  │ • 业务逻辑控制                                  │   │
│  │ • 任务调度                                      │   │
│  │ • 电机状态机管理                                │   │
│  └─────────────────────────────────────────────────┘   │
└────────────────────────┬────────────────────────────────┘
                         │ 调用
┌────────────────────────▼────────────────────────────────┐
│  控制层 (dm_motor_ctrl.c/h)                            │
│  ┌─────────────────────────────────────────────────┐   │
│  │ • 电机初始化 (dm_motor_init)                    │   │
│  │ • CAN接收回调 (fdcan1_rx_callback)              │   │
│  │ • 参数读取管理 (read_all_motor_data)            │   │
│  │ • 全局电机数组 (motor[6])                       │   │
│  └─────────────────────────────────────────────────┘   │
└────────────────────────┬────────────────────────────────┘
                         │ 调用
┌────────────────────────▼────────────────────────────────┐
│  驱动层 (dm_motor_drv.c/h)                             │
│  ┌─────────────────────────────────────────────────┐   │
│  │ • dm_motor_enable/disable (使能/失能)           │   │
│  │ • mit_ctrl (MIT模式控制)                        │   │
│  │ • pos_ctrl (位置控制)                           │   │
│  │ • spd_ctrl (速度控制)                           │   │
│  │ • psi_ctrl (混合控制)                           │   │
│  │ • dm_motor_fbdata (反馈数据解析)                │   │
│  │ • float_to_uint/uint_to_float (数据转换)        │   │
│  └─────────────────────────────────────────────────┘   │
└────────────────────────┬────────────────────────────────┘
                         │ 调用
┌────────────────────────▼────────────────────────────────┐
│  BSP层 (bsp_fdcan.c/h)                                 │
│  ┌─────────────────────────────────────────────────┐   │
│  │ • bsp_fdcan_set_baud (波特率配置)               │   │
│  │ • fdcanx_send_data (CAN帧发送)                  │   │
│  │ • fdcanx_receive (CAN帧接收)                    │   │
│  │ • HAL库硬件抽象                                 │   │
│  └─────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
```

### 各层职责详解

**BSP层（Board Support Package）**
- 位置：`Application/RM_BSP/can/bsp_fdcan.c/h`
- 职责：封装STM32 HAL库的FDCAN接口
- 核心函数：
  ```c
  // 发送CAN数据
  void fdcanx_send_data(hcan_t* hcan, uint16_t id, uint8_t *data, uint8_t len);

  // 接收CAN数据
  void fdcanx_receive(hcan_t* hcan, uint16_t *id, uint8_t *data);
  ```

**驱动层（Driver Layer）**
- 位置：`Application/app/motor/dm_motor/dm_motor_drv.c/h`
- 职责：实现DM电机的CAN协议封装
- 核心函数：
  ```c
  void dm_motor_enable(hcan_t* hcan, motor_t *motor);   // 使能电机
  void dm_motor_disable(hcan_t* hcan, motor_t *motor);  // 失能电机
  void mit_ctrl(hcan_t* hcan, motor_t *motor, ...);     // MIT模式控制
  void pos_ctrl(hcan_t* hcan, uint16_t motor_id, ...);  // 位置控制
  void spd_ctrl(hcan_t* hcan, uint16_t motor_id, ...);  // 速度控制
  void psi_ctrl(hcan_t* hcan, uint16_t motor_id, ...);  // 混合控制
  void dm_motor_fbdata(motor_t *motor, uint8_t *rx_data); // 反馈解析
  ```

**控制层（Control Layer）**
- 位置：`Application/app/motor/dm_motor/dm_motor_ctrl.c/h`
- 职责：管理电机实例和参数
- 核心数据：
  ```c
  motor_t motor[num];  // 全局电机数组（num=6）
  ```
- 核心函数：
  ```c
  void dm_motor_init(void);                      // 初始化电机参数
  void fdcan1_rx_callback(void);                 // CAN接收中断回调
  void read_all_motor_data(motor_t *motor);      // 读取电机寄存器
  void receive_motor_data(motor_t *motor, ...);  // 接收寄存器数据
  ```

**应用层（Application Layer）**
- 位置：`Application/task/motor_task.c`
- 职责：实现具体的控制逻辑
- 典型代码：
  ```c
  void motor_task_proc(void) {
      // 根据状态机执行不同控制逻辑
      motor[Motor1].ctrl.vel_set = target_velocity;
      // ... 业务逻辑
  }
  ```

---

## 1.2 motor_t数据结构详解

`motor_t`是整个系统的核心数据结构，定义在`dm_motor_drv.h:40-46`：

```c
typedef struct {
    uint16_t id;              // 电机CAN ID
    uint16_t mst_id;          // 主机ID（标识作用）
    motor_fbpara_t para;      // 反馈参数
    motor_ctrl_t ctrl;        // 控制参数
    esc_inf_t tmp;            // 电机配置参数（45个寄存器）
} motor_t;
```

### 2.1 子结构体详解

**motor_fbpara_t - 反馈参数结构体**

```c
typedef struct {
    int id;              // 电机ID（反馈值）
    int state;           // 电机状态
    int p_int;           // 位置原始值（整数）
    int v_int;           // 速度原始值（整数）
    int t_int;           // 扭矩原始值（整数）
    float pos;           // 位置（弧度）
    float vel;           // 速度（弧度/秒）
    float tor;           // 扭矩（N·m）
    float Kp;            // 当前Kp值
    float Kd;            // 当前Kd值
    float Tmos;          // MOS管温度（°C）
    float Tcoil;         // 线圈温度（°C）
} motor_fbpara_t;
```

**motor_ctrl_t - 控制参数结构体**

```c
typedef struct {
    uint8_t mode;        // 控制模式（mit_mode/pos_mode/spd_mode/psi_mode）
    float pos_set;       // 位置设定值（弧度）
    float vel_set;       // 速度设定值（弧度/秒）
    float tor_set;       // 扭矩设定值（N·m）
    float cur_set;       // 电流设定值（A）
    float kp_set;        // Kp设定值
    float kd_set;        // Kd设定值
} motor_ctrl_t;
```

**esc_inf_t - 电机配置参数结构体（45个寄存器）**

```c
typedef struct {
    uint8_t read_flag;   // 读取标志（用于轮询读取寄存器）

    // 运行参数
    float PMAX;          // 最大位置（弧度）
    float VMAX;          // 最大速度（弧度/秒）
    float TMAX;          // 最大扭矩（N·m）

    // 保护参数
    float UV_Value;      // 欠压值
    float OV_Value;      // 过压值
    float OT_Value;      // 过温值
    float OC_Value;      // 过流值

    // 控制参数
    float KP_ASR;        // 速度环Kp
    float KI_ASR;        // 速度环Ki
    float KP_APR;        // 位置环Kp
    float KI_APR;        // 位置环Ki

    // ... 其他42个寄存器参数（省略）

    uint32_t ESC_ID;     // 电机ID
    uint32_t MST_ID;     // 主机ID
    // ...
} esc_inf_t;
```

### 2.2 数据结构的使用流程

```c
// 1. 在dm_motor_ctrl.c中定义全局数组
motor_t motor[6];

// 2. 初始化电机参数（dm_motor_ctrl.c:18-42）
void dm_motor_init(void) {
    memset(&motor[Motor1], 0, sizeof(motor[Motor1]));

    motor[Motor1].id = 0x01;           // 设置CAN ID
    motor[Motor1].mst_id = 0x00;       // 主机ID
    motor[Motor1].ctrl.mode = psi_mode; // 选择混合模式
    motor[Motor1].ctrl.vel_set = 1.0f; // 目标速度1 rad/s
    motor[Motor1].ctrl.pos_set = 6.28f;// 目标位置1圈
    motor[Motor1].tmp.PMAX = 12.5f;    // 位置范围±12.5 rad
    motor[Motor1].tmp.VMAX = 30.0f;    // 速度范围±30 rad/s
    motor[Motor1].tmp.TMAX = 10.0f;    // 扭矩范围±10 N·m
}

// 3. 发送控制命令
psi_ctrl(&hfdcan1, motor[Motor1].id,
         motor[Motor1].ctrl.pos_set,
         motor[Motor1].ctrl.vel_set,
         motor[Motor1].ctrl.cur_set);

// 4. 接收反馈数据（在CAN中断中调用）
void fdcan1_rx_callback(void) {
    uint8_t rx_data[8];
    uint16_t rec_id;
    fdcanx_receive(&hfdcan1, &rec_id, rx_data);

    if (rec_id == 0x00) {
        dm_motor_fbdata(&motor[Motor1], rx_data); // 解析反馈
    }
}

// 5. 读取反馈值
float current_pos = motor[Motor1].para.pos;
float current_vel = motor[Motor1].para.vel;
```

### 2.3 数据结构的问题分析

❌ **问题1：硬编码的全局数组**
```c
motor_t motor[num];  // num=6，固定数量
```
- 无法动态创建电机实例
- 内存浪费（如果只用2个电机，仍分配6个）
- 不支持运行时增减电机

❌ **问题2：CAN总线硬编码**
```c
// 所有控制函数第一个参数都需要传入hcan指针
mit_ctrl(&hfdcan1, &motor[0], ...);  // 每次都要写&hfdcan1
pos_ctrl(&hfdcan1, 0x01, ...);
```
- 无法灵活切换CAN总线
- 函数调用冗余

❌ **问题3：电机索引枚举固定**
```c
enum {
    Motor1 = 0,
    Motor2 = 1,
    Motor3 = 2,
    // ...
};

motor[Motor1].ctrl.vel_set = 1.0f;  // 必须使用枚举索引
```
- 不能命名为motor_left_wheel、motor_right_wheel等语义化名称
- 增加电机需要修改枚举定义

---

## 1.3 CAN通信协议详解

DM电机通过CAN总线进行通信，协议设计精巧但需要仔细理解。本节将深入讲解CAN帧格式、数据打包和算法原理。

### 1.3.1 帧ID计算规则

DM电机使用扩展CAN ID（11位标准帧），ID计算规则如下：

**控制帧ID = 电机基础ID + 模式偏移量**

```c
// 模式定义（dm_motor_drv.h:14-20）
#define MIT_MODE  0x000   // MIT模式偏移量：0
#define POS_MODE  0x100   // 位置模式偏移量：256
#define SPD_MODE  0x200   // 速度模式偏移量：512
#define PSI_MODE  0x300   // 混合模式偏移量：768
```

**示例：**
```c
// 假设电机基础ID = 0x01
uint16_t motor_id = 0x01;

// MIT模式：CAN ID = 0x01 + 0x000 = 0x001
uint16_t mit_can_id = motor_id + MIT_MODE;  // 0x001

// 位置模式：CAN ID = 0x01 + 0x100 = 0x101
uint16_t pos_can_id = motor_id + POS_MODE;  // 0x101

// 速度模式：CAN ID = 0x01 + 0x200 = 0x201
uint16_t spd_can_id = motor_id + SPD_MODE;  // 0x201

// 混合模式：CAN ID = 0x01 + 0x300 = 0x301
uint16_t psi_can_id = motor_id + PSI_MODE;  // 0x301
```

**反馈帧ID = 电机基础ID（直接返回）**
```c
// 电机收到控制帧后，反馈帧ID就是电机的基础ID
// 例如：发送CAN ID=0x101的控制帧，电机返回CAN ID=0x01的反馈帧
```

**ID范围规划：**
- 电机基础ID：0x00 ~ 0xFF（256个）
- 控制帧ID：0x000 ~ 0x3FF（1024个）
- 特殊命令ID：0x7FF（读写寄存器命令）

---

### 1.3.2 MIT模式数据打包

MIT模式是最复杂的控制模式，一帧8字节包含5个参数：

**数据帧格式（8字节）：**
```
Byte[0-1]: 位置 (16 bit)
Byte[2-3]: 速度 (12 bit, 高8bit在Byte[2], 低4bit在Byte[3]高4位)
Byte[3-4]: Kp   (12 bit, 高4bit在Byte[3]低4位, 低8bit在Byte[4])
Byte[5-6]: Kd   (12 bit, 高8bit在Byte[5], 低4bit在Byte[6]高4位)
Byte[6-7]: 扭矩 (12 bit, 高4bit在Byte[6]低4位, 低8bit在Byte[7])
```

**源代码解析（dm_motor_drv.c:315-337）：**

```c
void mit_ctrl(hcan_t* hcan, motor_t *motor, uint16_t motor_id,
              float pos, float vel, float kp, float kd, float tor)
{
    uint8_t data[8];
    uint16_t pos_tmp, vel_tmp, kp_tmp, kd_tmp, tor_tmp;
    uint16_t id = motor_id + MIT_MODE;  // 计算CAN ID

    // 第1步：浮点数转整数（范围映射）
    pos_tmp = float_to_uint(pos, -motor->tmp.PMAX, motor->tmp.PMAX, 16);  // 16位
    vel_tmp = float_to_uint(vel, -motor->tmp.VMAX, motor->tmp.VMAX, 12);  // 12位
    tor_tmp = float_to_uint(tor, -motor->tmp.TMAX, motor->tmp.TMAX, 12);  // 12位
    kp_tmp  = float_to_uint(kp,  KP_MIN, KP_MAX, 12);  // 12位，范围0~500
    kd_tmp  = float_to_uint(kd,  KD_MIN, KD_MAX, 12);  // 12位，范围0~5

    // 第2步：位打包（将整数按位拆分并填入字节数组）
    data[0] = (pos_tmp >> 8);           // 位置高8位
    data[1] = pos_tmp;                  // 位置低8位
    data[2] = (vel_tmp >> 4);           // 速度高8位
    data[3] = ((vel_tmp & 0xF) << 4) | (kp_tmp >> 8);  // 速度低4位 + Kp高4位
    data[4] = kp_tmp;                   // Kp低8位
    data[5] = (kd_tmp >> 4);            // Kd高8位
    data[6] = ((kd_tmp & 0xF) << 4) | (tor_tmp >> 8);  // Kd低4位 + 扭矩高4位
    data[7] = tor_tmp;                  // 扭矩低8位

    // 第3步：发送CAN帧
    fdcanx_send_data(hcan, id, data, 8);
}
```

**位打包图解：**

```
位置 (16bit): 0xABCD
  Byte[0] = 0xAB (高8位)
  Byte[1] = 0xCD (低8位)

速度 (12bit): 0x123
  Byte[2] = 0x12 (高8位)
  Byte[3]高4位 = 0x3

Kp (12bit): 0x456
  Byte[3]低4位 = 0x4
  Byte[4] = 0x56 (低8位)

Kd (12bit): 0x789
  Byte[5] = 0x78 (高8位)
  Byte[6]高4位 = 0x9

扭矩 (12bit): 0xABC
  Byte[6]低4位 = 0xA
  Byte[7] = 0xBC (低8位)

最终数据帧：
[AB CD 12 34 56 78 9A BC]
```

---

### 1.3.3 位置模式数据打包

位置模式较简单，8字节包含2个float参数（直接内存拷贝）：

**数据帧格式：**
```
Byte[0-3]: 位置 (float, IEEE 754单精度)
Byte[4-7]: 速度 (float, IEEE 754单精度)
```

**源代码解析（dm_motor_drv.c:348-369）：**

```c
void pos_ctrl(hcan_t* hcan, uint16_t motor_id, float pos, float vel)
{
    uint16_t id;
    uint8_t *pbuf, *vbuf;
    uint8_t data[8];

    id = motor_id + POS_MODE;  // 计算CAN ID = motor_id + 0x100

    // 直接内存拷贝（利用指针类型转换）
    pbuf = (uint8_t*)&pos;  // float的内存地址转为uint8_t指针
    vbuf = (uint8_t*)&vel;

    data[0] = *pbuf;        // 位置的第0字节
    data[1] = *(pbuf+1);    // 位置的第1字节
    data[2] = *(pbuf+2);    // 位置的第2字节
    data[3] = *(pbuf+3);    // 位置的第3字节

    data[4] = *vbuf;        // 速度的第0字节
    data[5] = *(vbuf+1);    // 速度的第1字节
    data[6] = *(vbuf+2);    // 速度的第2字节
    data[7] = *(vbuf+3);    // 速度的第3字节

    fdcanx_send_data(hcan, id, data, 8);
}
```

**注意事项：**
- 这里利用了C语言的指针类型转换
- 直接按字节拷贝float的内存表示（小端序）
- 不需要范围映射，直接传输原始浮点数

---

### 1.3.4 速度模式数据打包

速度模式最简单，只需4字节：

**数据帧格式：**
```
Byte[0-3]: 速度 (float, IEEE 754单精度)
```

**源代码解析（dm_motor_drv.c:380-395）：**

```c
void spd_ctrl(hcan_t* hcan, uint16_t motor_id, float vel)
{
    uint16_t id;
    uint8_t *vbuf;
    uint8_t data[4];  // 只需要4字节

    id = motor_id + SPD_MODE;  // 计算CAN ID = motor_id + 0x200
    vbuf = (uint8_t*)&vel;

    data[0] = *vbuf;
    data[1] = *(vbuf+1);
    data[2] = *(vbuf+2);
    data[3] = *(vbuf+3);

    fdcanx_send_data(hcan, id, data, 4);  // 只发送4字节
}
```

---

### 1.3.5 混合模式数据打包

混合模式（PSI）包含位置、速度、电流3个参数，使用混合编码：

**数据帧格式：**
```
Byte[0-3]: 位置 (float)
Byte[4-5]: 速度 (uint16, 需要先乘以100转换为整数)
Byte[6-7]: 电流 (uint16, 需要先乘以10000转换为整数)
```

**源代码解析（dm_motor_drv.c:409-435）：**

```c
void psi_ctrl(hcan_t* hcan, uint16_t motor_id, float pos, float vel, float cur)
{
    uint16_t id;
    uint8_t *pbuf, *vbuf, *ibuf;
    uint8_t data[8];

    // 将浮点数转换为整数（压缩数据）
    uint16_t u16_vel = vel * 100;      // 速度×100，例如1.5→150
    uint16_t u16_cur = cur * 10000;    // 电流×10000，例如0.02→200

    id = motor_id + PSI_MODE;  // 计算CAN ID = motor_id + 0x300
    pbuf = (uint8_t*)&pos;      // 位置直接用float
    vbuf = (uint8_t*)&u16_vel;  // 速度用uint16
    ibuf = (uint8_t*)&u16_cur;  // 电流用uint16

    data[0] = *pbuf;
    data[1] = *(pbuf+1);
    data[2] = *(pbuf+2);
    data[3] = *(pbuf+3);

    data[4] = *vbuf;
    data[5] = *(vbuf+1);

    data[6] = *ibuf;
    data[7] = *(ibuf+1);

    fdcanx_send_data(hcan, id, data, 8);
}
```

**编码策略：**
- 位置：高精度，使用float（4字节）
- 速度：中精度，乘以100后用uint16（2字节）
- 电流：高精度，乘以10000后用uint16（2字节）

---

### 1.3.6 float_to_uint算法原理

这是DM电机协议的核心算法，用于将浮点数映射到有限位数的整数。

**算法目标：**
将范围[x_min, x_max]的浮点数x映射到[0, 2^bits-1]的整数。

**源代码（dm_motor_drv.c:257-267）：**

```c
uint16_t float_to_uint(float x, float x_min, float x_max, uint8_t bits)
{
    // 第1步：计算归一化比例（0.0 ~ 1.0）
    float span = x_max - x_min;
    float offset = x_min;
    float ratio = (x - offset) / span;  // 例如：x=0, min=-12.5, max=12.5 → ratio=0.5

    // 第2步：映射到整数范围
    uint16_t max_val = (1 << bits) - 1;  // 2^bits - 1，例如16bit → 65535
    uint16_t result = (uint16_t)(ratio * max_val);  // 0.5 × 65535 = 32767

    return result;
}
```

**算法推导：**

1. **线性映射公式：**
   ```
   ratio = (x - x_min) / (x_max - x_min)
   result = ratio × (2^bits - 1)
   ```

2. **示例计算（位置，16位）：**
   ```
   x = 0 rad（中间位置）
   x_min = -12.5 rad
   x_max = 12.5 rad
   bits = 16

   ratio = (0 - (-12.5)) / (12.5 - (-12.5)) = 12.5 / 25 = 0.5
   result = 0.5 × (2^16 - 1) = 0.5 × 65535 = 32767 (0x7FFF)
   ```

3. **示例计算（速度，12位）：**
   ```
   x = 15 rad/s（一半速度）
   x_min = -30 rad/s
   x_max = 30 rad/s
   bits = 12

   ratio = (15 - (-30)) / (30 - (-30)) = 45 / 60 = 0.75
   result = 0.75 × (2^12 - 1) = 0.75 × 4095 = 3071 (0xBFF)
   ```

**精度分析：**
- 16位：65536个离散值，范围25 rad → 精度 0.00038 rad (约0.02°)
- 12位：4096个离散值，范围60 rad/s → 精度 0.0146 rad/s
- 12位扭矩：4096个离散值，范围20 N·m → 精度 0.0049 N·m

---

### 1.3.7 反馈数据解析

电机返回的反馈帧也是8字节，包含位置、速度、扭矩、温度等信息。

**反馈帧格式（8字节）：**
```
Byte[0-1]: 位置 (16 bit)
Byte[2-3]: 速度 (12 bit)
Byte[3-4]: 扭矩 (12 bit)
Byte[5-6]: 温度 (8 bit MOS管 + 8 bit 线圈)
Byte[7]:   错误码
```

**源代码解析（dm_motor_drv.c:269-298）：**

```c
void dm_motor_fbdata(motor_t *motor, uint8_t *rx_data)
{
    // 第1步：位解包（提取各个字段）
    uint16_t pos_int = (rx_data[0] << 8) | rx_data[1];  // 位置16位
    uint16_t vel_int = (rx_data[2] << 4) | (rx_data[3] >> 4);  // 速度12位
    uint16_t tor_int = ((rx_data[3] & 0xF) << 8) | rx_data[4];  // 扭矩12位

    // 保存原始整数值
    motor->para.p_int = pos_int;
    motor->para.v_int = vel_int;
    motor->para.t_int = tor_int;

    // 第2步：整数转浮点数（逆映射）
    motor->para.pos = uint_to_float(pos_int, -motor->tmp.PMAX, motor->tmp.PMAX, 16);
    motor->para.vel = uint_to_float(vel_int, -motor->tmp.VMAX, motor->tmp.VMAX, 12);
    motor->para.tor = uint_to_float(tor_int, -motor->tmp.TMAX, motor->tmp.TMAX, 12);

    // 第3步：温度解析
    motor->para.Tmos  = rx_data[5];  // MOS管温度（°C）
    motor->para.Tcoil = rx_data[6];  // 线圈温度（°C）

    // 第4步：错误状态
    motor->para.state = rx_data[7];  // 错误码
}
```

**uint_to_float算法（逆映射）：**

```c
float uint_to_float(uint16_t x_int, float x_min, float x_max, uint8_t bits)
{
    // 第1步：归一化到[0, 1]
    uint16_t max_val = (1 << bits) - 1;
    float ratio = (float)x_int / (float)max_val;  // 例如：32767 / 65535 = 0.5

    // 第2步：映射到实际范围
    float span = x_max - x_min;
    float x = ratio * span + x_min;  // 0.5 × 25 + (-12.5) = 0 rad

    return x;
}
```

**位解包图解：**

```
接收数据帧：[AB CD 12 34 56 78 00]

位置 (16bit):
  pos_int = (0xAB << 8) | 0xCD = 0xABCD

速度 (12bit):
  vel_int = (0x12 << 4) | (0x34 >> 4) = 0x123

扭矩 (12bit):
  tor_int = ((0x34 & 0xF) << 8) | 0x56 = 0x456

温度:
  Tmos = 0x78 = 120°C
  Tcoil = 0x00 = 0°C
```

---

## 1.4 现有实现的优缺点分析

通过对现有代码的深入分析，我们总结出以下优缺点：

### ✅ 优点

**1. 分层清晰**
- BSP、驱动、控制、应用四层职责明确
- 降低了代码耦合度
- 便于移植和维护

**2. 协议封装完善**
- 支持4种控制模式（MIT/位置/速度/混合）
- 数据打包/解包算法高效
- float_to_uint线性映射算法精妙

**3. 内存静态分配**
- 使用固定数组`motor[6]`，无动态内存分配
- 避免内存碎片，适合嵌入式系统
- 性能可预测

**4. 参数管理完善**
- 支持读取45个寄存器参数
- 轮询读取机制（read_flag）
- 保存原始整数值和转换后的浮点值

---

### ❌ 缺点

**1. 全局状态污染**

```c
// dm_motor_ctrl.c
motor_t motor[num];  // 全局变量，所有文件可见
```

**问题：**
- 破坏了封装性，任何代码都能修改电机状态
- 难以追踪谁修改了数据
- 不支持命名空间隔离

---

**2. 硬编码的电机数量**

```c
#define num 6
motor_t motor[num];  // 固定6个电机
```

**问题：**
- 即使只用1个电机，也会分配6个电机的内存（约1.5KB浪费）
- 增加电机需要修改宏定义并重新编译
- 无法在运行时动态调整

---

**3. CAN总线硬编码**

```c
// 每个函数都需要传入hcan指针
mit_ctrl(&hfdcan1, &motor[0], ...);
pos_ctrl(&hfdcan1, 0x01, ...);

// 读写寄存器函数直接硬编码hfdcan1
void read_motor_data(uint16_t id, uint8_t rid) {
    // ...
    fdcanx_send_data(&hfdcan1, 0x7FF, data, 4);  // 硬编码
}
```

**问题：**
- 无法灵活选择CAN总线（有些项目有2条CAN总线）
- 函数调用时需要重复传递hcan参数
- 寄存器读写函数的硬编码更严重

---

**4. 电机标识不灵活**

```c
enum {
    Motor1 = 0,
    Motor2 = 1,
    Motor3 = 2,
    // ...
};

motor[Motor1].ctrl.vel_set = 1.0f;  // 必须用索引访问
```

**问题：**
- 无法使用语义化名称（如`motor_left_wheel`）
- 枚举值与数组索引强耦合
- 增加电机需要修改枚举定义

---

**5. 接口不够面向对象**

```c
// 控制电机需要分多步操作
motor[Motor1].ctrl.mode = psi_mode;     // 第1步：设置模式
motor[Motor1].ctrl.vel_set = 5.0f;      // 第2步：设置速度
motor[Motor1].ctrl.cur_set = 0.1f;      // 第3步：设置电流

// 第4步：调用控制函数
psi_ctrl(&hfdcan1, motor[Motor1].id,
         motor[Motor1].ctrl.pos_set,
         motor[Motor1].ctrl.vel_set,
         motor[Motor1].ctrl.cur_set);
```

**问题：**
- 操作分散，容易遗漏步骤
- 参数传递冗长（需要从结构体中取出每个参数）
- 没有封装成原子操作

**理想接口应该是：**
```cpp
motor1.setSpeed(5.0f, 0.1f);  // 一步到位
```

---

**6. 控制模式与数据混杂**

```c
typedef struct {
    uint8_t mode;        // 控制模式
    float pos_set;       // 位置设定值
    float vel_set;       // 速度设定值
    float tor_set;       // 扭矩设定值
    float cur_set;       // 电流设定值
    float kp_set;        // Kp设定值
    float kd_set;        // Kd设定值
} motor_ctrl_t;
```

**问题：**
- MIT模式只用到`pos_set/vel_set/tor_set/kp_set/kd_set`
- 速度模式只用到`vel_set`
- 但所有模式共享同一个结构体，浪费内存
- 容易误用（在速度模式下修改了`pos_set`）

---

**7. 错误处理不足**

```c
bool dm_motor_ctrl_send(hcan_t* hcan, motor_t *motor) {
    if (motor->ctrl.mode == mit_mode) {
        mit_ctrl(hcan, motor, motor->id, ...);
        return true;
    }
    // ...
    return false;  // 只有简单的bool返回值
}
```

**问题：**
- 没有详细的错误码（CAN发送失败？参数超出范围？）
- 调用者无法区分具体错误原因
- 缺少参数校验（例如速度是否超过VMAX）

---

**8. 缺少文档和注释**

```c
uint16_t float_to_uint(float x, float x_min, float x_max, uint8_t bits) {
    // 没有注释说明算法原理
    float span = x_max - x_min;
    float offset = x_min;
    return (uint16_t)((x - offset) * ((float)((1 << bits) - 1)) / span);
}
```

**问题：**
- 核心算法缺少注释
- 新手难以理解位打包逻辑
- 参数范围和单位未说明

---

### 📊 问题总结表

| 问题 | 影响 | OOP解决方案 |
|-----|------|-----------|
| 全局数组 | 封装性差 | 每个电机独立对象 |
| 固定数量 | 内存浪费 | 动态创建对象 |
| CAN硬编码 | 不灵活 | 构造函数传入hcan指针 |
| 枚举索引 | 不语义化 | 命名对象（motor_left_wheel） |
| 接口分散 | 易出错 | 封装成方法（setSpeed）|
| 模式混杂 | 浪费内存 | 不同模式用不同方法 |
| 错误处理弱 | 难调试 | 返回详细状态 |
| 缺少注释 | 难理解 | Doxygen注释 |

---

### 🎯 改进目标

通过OOP重构，我们将实现：

1. **封装性**：电机状态私有化，只通过方法访问
2. **灵活性**：支持任意数量电机，任意命名
3. **易用性**：简洁的接口（`motor1.setSpeed(5.0f)`）
4. **可扩展性**：方便添加新功能
5. **可维护性**：清晰的代码结构和完整注释
6. **高效性**：保持静态内存分配，无性能损失

---

**第1章总结：**

✅ 你现在已经掌握了：
- DM电机的三层架构
- motor_t数据结构的组成和作用
- CAN通信协议的所有细节（ID计算、数据打包、算法原理）
- 现有C代码的8个主要问题

接下来，第2章将带你设计面向对象的解决方案。

---

# 第2章：面向对象设计思路

现在我们已经深入理解了现有C代码，接下来将学习如何用OOP思想重构它。本章将教你：**如何思考设计决策**，而不是直接给出答案。

## 2.1 为什么要用OOP？

在开始设计之前，我们需要明确：**OOP不是为了炫技，而是为了解决实际问题**。

### 问题1：全局状态难以管理

**C语言实现：**
```c
motor_t motor[6];  // 全局变量

// 文件A
void task1() {
    motor[0].ctrl.vel_set = 5.0f;  // 修改电机状态
}

// 文件B
void task2() {
    motor[0].ctrl.vel_set = 10.0f; // 也修改电机状态，可能产生冲突
}
```

**问题：**
- 谁都能修改`motor[0]`，难以追踪
- 容易产生竞态条件（多任务环境）
- 数据暴露，缺少访问控制

**OOP解决方案：**
```cpp
class DMMotor {
private:
    float vel_set_;  // 私有成员，外部无法直接访问

public:
    void setSpeed(float vel) {  // 通过公开方法访问
        // 可以添加参数校验
        if (vel > config_.v_max) vel = config_.v_max;
        if (vel < -config_.v_max) vel = -config_.v_max;
        vel_set_ = vel;
        sendControlFrame();  // 立即发送控制帧
    }
};

// 使用
DMMotor motor1;
motor1.setSpeed(5.0f);  // 只能通过方法修改，受控制
```

**优势：**
- ✅ 数据封装，只能通过方法访问
- ✅ 参数校验集中管理
- ✅ 修改操作可追踪

---

### 问题2：接口分散，易出错

**C语言实现：**
```c
// 控制电机需要5步
motor[Motor1].ctrl.mode = psi_mode;           // 1. 设置模式
motor[Motor1].ctrl.pos_set = 6.28f;           // 2. 设置位置
motor[Motor1].ctrl.vel_set = 1.0f;            // 3. 设置速度
motor[Motor1].ctrl.cur_set = 0.02f;           // 4. 设置电流

psi_ctrl(&hfdcan1, motor[Motor1].id,         // 5. 调用控制函数
         motor[Motor1].ctrl.pos_set,
         motor[Motor1].ctrl.vel_set,
         motor[Motor1].ctrl.cur_set);
```

**问题：**
- 操作分散，容易漏步骤
- 参数传递冗长
- 调用者需要知道太多细节

**OOP解决方案：**
```cpp
motor1.setHybrid(6.28f, 1.0f, 0.02f);  // 一行搞定
```

**优势：**
- ✅ 接口简洁
- ✅ 原子操作，不会漏步骤
- ✅ 隐藏实现细节

---

### 问题3：电机标识不灵活

**C语言实现：**
```c
enum { Motor1 = 0, Motor2 = 1, Motor3 = 2 };
motor[Motor1].ctrl.vel_set = 5.0f;  // 必须用索引
```

**问题：**
- 无法使用语义化名称
- 增加电机需要修改枚举

**OOP解决方案：**
```cpp
DMMotor motor_left_wheel(config1);   // 语义化命名
DMMotor motor_right_wheel(config2);
DMMotor motor_gimbal_yaw(config3);

motor_left_wheel.setSpeed(5.0f);     // 清晰易懂
```

**优势：**
- ✅ 任意命名
- ✅ 代码可读性强
- ✅ 灵活扩展

---

### 问题4：代码复用困难

**C语言实现：**
```c
// 如果要在另一个项目中使用，需要：
// 1. 复制所有.c/.h文件
// 2. 修改全局数组定义
// 3. 修改硬编码的hfdcan1
// 4. 修改枚举定义
```

**OOP解决方案：**
```cpp
// 只需包含头文件，创建对象即可
#include "dm_motor.hpp"

DMMotor motor1(config);  // 即用即创建
```

**优势：**
- ✅ 头文件包含即用
- ✅ 无需修改代码
- ✅ 真正的代码复用

---

### OOP的核心价值

| 特性 | C实现 | OOP实现 | 价值 |
|-----|------|---------|------|
| 封装性 | 全局变量 | 私有成员+公开方法 | 数据保护 |
| 接口简洁 | 多步操作 | 单方法调用 | 易用性 |
| 命名灵活 | 枚举索引 | 对象命名 | 可读性 |
| 代码复用 | 需修改源码 | 包含即用 | 可维护性 |

**总结：OOP不是为了炫技，而是为了让代码更易用、更安全、更易维护。**

---

## 2.2 设计模式选择与权衡

面对电机控制这个问题，有很多OOP设计模式可以选择。但并非越复杂越好，我们需要根据**实际需求**做出权衡。

### 2.2.1 策略模式：是否需要？

**策略模式的思路：**
将4种控制模式（MIT/位置/速度/混合）抽象为不同的策略类。

```cpp
// 策略模式设计
class IControlStrategy {
public:
    virtual void sendControl(...) = 0;  // 纯虚函数
};

class MITStrategy : public IControlStrategy {
public:
    void sendControl(...) override {
        // MIT模式实现
    }
};

class PositionStrategy : public IControlStrategy {
public:
    void sendControl(...) override {
        // 位置模式实现
    }
};

class DMMotor {
private:
    IControlStrategy* strategy_;  // 策略指针

public:
    void setStrategy(IControlStrategy* strategy) {
        strategy_ = strategy;
    }

    void control(...) {
        strategy_->sendControl(...);  // 委托给策略
    }
};

// 使用
MITStrategy mit_strategy;
motor1.setStrategy(&mit_strategy);
motor1.control(...);
```

**分析：**

❌ **不适合的理由：**

1. **4种模式不需要运行时切换**
   - 用户在初始化时就明确使用哪种模式
   - 运行过程中几乎不会切换模式
   - 策略模式的动态切换能力用不上

2. **虚函数开销不可接受**
   - 每次调用control()都有虚函数调用开销
   - 嵌入式系统追求高效，虚函数表查找会增加延迟
   - 实时性要求高的控制场景不适合

3. **4种模式差异大，提取公共接口困难**
   - MIT模式：5个参数（pos, vel, kp, kd, tor）
   - 位置模式：2个参数（pos, vel）
   - 速度模式：1个参数（vel）
   - 混合模式：3个参数（pos, vel, cur）
   - 强行统一接口会导致参数冗余

4. **增加复杂度**
   - 需要定义5个类（1个接口+4个实现）
   - 代码量增加约200行
   - 违反奥卡姆剃刀原则

**更好的方案：**
用4个独立的方法代替策略模式：

```cpp
class DMMotor {
public:
    void setMIT(float pos, float vel, float kp, float kd, float tor);
    void setPosition(float pos, float vel);
    void setSpeed(float vel);
    void setHybrid(float pos, float vel, float cur);
};
```

✅ **优势：**
- 接口清晰，参数类型匹配
- 无虚函数开销
- 代码简洁

---

### 2.2.2 工厂模式：是否需要？

**工厂模式的思路：**
用工厂类创建不同型号的电机对象。

```cpp
class MotorFactory {
public:
    static DMMotor* createDM4310(uint16_t id, hcan_t* hcan) {
        Config cfg;
        cfg.motor_id = id;
        cfg.hcan = hcan;
        cfg.p_max = 12.5f;  // DM4310参数
        cfg.v_max = 30.0f;
        cfg.t_max = 10.0f;
        return new DMMotor(cfg);
    }

    static DMMotor* createDM6215(uint16_t id, hcan_t* hcan) {
        Config cfg;
        cfg.motor_id = id;
        cfg.hcan = hcan;
        cfg.p_max = 6.28f;  // DM6215参数
        cfg.v_max = 45.0f;
        cfg.t_max = 15.0f;
        return new DMMotor(cfg);
    }
};

// 使用
DMMotor* motor1 = MotorFactory::createDM4310(0x01, &hfdcan1);
```

**分析：**

❌ **不适合的理由：**

1. **电机型号单一**
   - 当前项目只用DM4310
   - 即使将来有其他型号，也只是参数不同（PMAX/VMAX/TMAX）
   - 不需要工厂来管理复杂的对象创建

2. **动态内存分配不适合嵌入式**
   - 工厂模式通常用`new`创建对象
   - 嵌入式系统避免动态内存分配
   - 静态对象或栈对象更合适

3. **配置结构体已经足够**
   - Config结构体本身就是"工厂"
   - 用户可以自己设置参数

**更好的方案：**
提供预定义的配置结构体：

```cpp
// dm_motor.hpp
namespace DMMotorPresets {
    static Config DM4310_Preset(uint16_t id, hcan_t* hcan) {
        Config cfg;
        cfg.motor_id = id;
        cfg.hcan = hcan;
        cfg.p_max = 12.5f;
        cfg.v_max = 30.0f;
        cfg.t_max = 10.0f;
        return cfg;
    }
}

// 使用（栈对象，无动态分配）
DMMotor motor1(DMMotorPresets::DM4310_Preset(0x01, &hfdcan1));
```

✅ **优势：**
- 无动态内存分配
- 简洁直观
- 可选的便利函数

---

### 2.2.3 单例模式：是否需要？

**单例模式的思路：**
创建一个全局管理器，统一管理所有电机。

```cpp
class MotorManager {
private:
    static MotorManager* instance_;
    DMMotor motors_[6];

    MotorManager() {}  // 私有构造

public:
    static MotorManager* getInstance() {
        if (instance_ == nullptr) {
            instance_ = new MotorManager();
        }
        return instance_;
    }

    DMMotor* getMotor(uint8_t index) {
        return &motors_[index];
    }
};

// 使用
MotorManager::getInstance()->getMotor(0)->setSpeed(5.0f);
```

**分析：**

❌ **不适合的理由：**

1. **违背用户需求**
   - 用户明确要求："实例化创建motor1, motor2, motor3"
   - 单例模式又回到了全局数组的老路
   - 失去了OOP的灵活性

2. **全局状态问题依然存在**
   - 单例是"优雅的全局变量"
   - 仍然存在多处修改的风险
   - 测试和调试困难

3. **限制了扩展性**
   - 固定数组大小（又回到motor[6]）
   - 无法灵活创建任意数量电机

**更好的方案：**
每个电机独立对象，无需管理器：

```cpp
DMMotor motor1(config1);  // 独立对象
DMMotor motor2(config2);
DMMotor motor3(config3);

motor1.setSpeed(5.0f);    // 直接操作
```

✅ **优势：**
- 符合用户需求
- 灵活性最大化
- 无全局状态

---

### 2.2.4 最终决策：简单的单类设计

经过权衡，我们选择**最简单的方案**：

```cpp
class DMMotor {
public:
    struct Config {
        uint16_t motor_id;
        hcan_t* hcan;
        float p_max;
        float v_max;
        float t_max;
    };

    struct Feedback {
        float position;
        float velocity;
        float torque;
        float temperature_mos;
        float temperature_coil;
        int error_state;
    };

    // 构造函数
    DMMotor(const Config& config);

    // 基础控制
    void enable();
    void disable();

    // 4种控制模式（用方法代替策略模式）
    void setMIT(float pos, float vel, float kp, float kd, float torque);
    void setPosition(float pos, float vel);
    void setSpeed(float vel);
    void setHybrid(float pos, float vel, float current);

    // 反馈接口
    void onCANReceive(const uint8_t* data, uint8_t len);
    const Feedback& getFeedback() const;

private:
    Config config_;
    Feedback feedback_;

    // 辅助函数
    uint16_t floatToUint(float x, float x_min, float x_max, uint8_t bits);
    float uintToFloat(uint16_t x_int, float x_min, float x_max, uint8_t bits);
    void sendCANFrame(uint16_t id, const uint8_t* data, uint8_t len);
};
```

**设计原则：**
1. ✅ **奥卡姆剃刀**：足够简单，无冗余
2. ✅ **封装性**：私有成员+公开方法
3. ✅ **易用性**：接口清晰，一行调用
4. ✅ **高效性**：无虚函数，无动态分配
5. ✅ **灵活性**：支持任意数量、任意命名

---

## 2.3 接口设计原则

设计接口时，需要遵循以下原则：

### 2.3.1 构造函数设计

**设计目标：**
- 传入所有**不可变参数**（运行时不会改变的参数）
- 初始化电机状态

**参数选择：**

✅ **应该传入的参数（不可变）：**
- `motor_id`：电机CAN ID（硬件决定）
- `hcan`：CAN总线指针（硬件决定）
- `p_max/v_max/t_max`：电机物理限制（型号决定）

❌ **不应该传入的参数（可变）：**
- `target_speed`：目标速度（运行时频繁改变）
- `kp/kd`：PID参数（运行时可能调整）

**Config结构体设计：**

```cpp
struct Config {
    uint16_t motor_id;  // CAN ID
    hcan_t* hcan;       // CAN总线指针
    float p_max;        // 位置范围 (rad)
    float v_max;        // 速度范围 (rad/s)
    float t_max;        // 扭矩范围 (N·m)
};
```

**为什么用结构体而非多个参数？**

```cpp
// ❌ 不好：参数太多，易混淆
DMMotor(uint16_t motor_id, hcan_t* hcan, float p_max, float v_max, float t_max);

// ✅ 好：结构体清晰
DMMotor::Config cfg;
cfg.motor_id = 0x01;
cfg.hcan = &hfdcan1;
cfg.p_max = 12.5f;
cfg.v_max = 30.0f;
cfg.t_max = 10.0f;

DMMotor motor1(cfg);
```

**优势：**
- 参数带标签，不会搞混
- 可以只设置部分参数（其他用默认值）
- 便于扩展（增加参数不影响现有代码）

---

### 2.3.2 公开方法设计

**设计原则：**
1. **语义清晰**：方法名直接表达意图
2. **参数简洁**：只传必要参数
3. **原子操作**：一个方法完成一件事

**控制方法设计：**

```cpp
// ✅ 好：语义清晰
void setSpeed(float vel);
void setPosition(float pos, float vel);
void setMIT(float pos, float vel, float kp, float kd, float torque);

// ❌ 不好：过于通用，需要额外参数指定模式
void control(ControlMode mode, float param1, float param2, ...);
```

**Feedback访问设计：**

```cpp
// ✅ 好：返回const引用，高效且安全
const Feedback& getFeedback() const;

// ❌ 不好：返回拷贝，低效
Feedback getFeedback() const;

// ❌ 不好：返回指针，可能被修改
Feedback* getFeedback();
```

**使用示例：**

```cpp
// 控制
motor1.setSpeed(5.0f);

// 读取反馈
const DMMotor::Feedback& fb = motor1.getFeedback();
float current_speed = fb.velocity;
```

---

### 2.3.3 私有成员设计

**设计原则：**
1. **数据隐藏**：所有数据成员都是私有
2. **辅助函数私有**：不对外暴露实现细节

**私有成员：**

```cpp
private:
    Config config_;      // 配置参数（构造时设置）
    Feedback feedback_;  // 反馈数据（onCANReceive更新）

    // 辅助函数（隐藏CAN协议细节）
    uint16_t floatToUint(float x, float x_min, float x_max, uint8_t bits);
    float uintToFloat(uint16_t x_int, float x_min, float x_max, uint8_t bits);
    void sendCANFrame(uint16_t id, const uint8_t* data, uint8_t len);
```

**为什么这些要私有？**

- `config_/feedback_`：防止外部直接修改，只能通过方法访问
- `floatToUint/uintToFloat`：CAN协议细节，用户无需知道
- `sendCANFrame`：底层发送函数，封装实现

---

## 2.4 UML类图设计

最终的类图设计如下：

```
┌─────────────────────────────────────────────────────────┐
│                      DMMotor                            │
├─────────────────────────────────────────────────────────┤
│ + struct Config                                         │
│   - motor_id: uint16_t                                  │
│   - hcan: hcan_t*                                       │
│   - p_max: float                                        │
│   - v_max: float                                        │
│   - t_max: float                                        │
│                                                         │
│ + struct Feedback                                       │
│   - position: float                                     │
│   - velocity: float                                     │
│   - torque: float                                       │
│   - temperature_mos: float                              │
│   - temperature_coil: float                             │
│   - error_state: int                                    │
├─────────────────────────────────────────────────────────┤
│ + DMMotor(const Config& config)                         │
│ + void enable()                                         │
│ + void disable()                                        │
│ + void setMIT(float, float, float, float, float)       │
│ + void setPosition(float, float)                        │
│ + void setSpeed(float)                                  │
│ + void setHybrid(float, float, float)                   │
│ + void onCANReceive(const uint8_t*, uint8_t)           │
│ + const Feedback& getFeedback() const                   │
├─────────────────────────────────────────────────────────┤
│ - config_: Config                                       │
│ - feedback_: Feedback                                   │
│ - uint16_t floatToUint(...)                            │
│ - float uintToFloat(...)                               │
│ - void sendCANFrame(...)                               │
└─────────────────────────────────────────────────────────┘
```

**类的职责：**
- **数据封装**：Config和Feedback作为数据容器
- **协议封装**：隐藏CAN通信细节
- **接口简洁**：提供直观的控制方法

---

**第2章总结：**

✅ 你现在已经理解了：
- 为什么需要OOP（解决4个核心问题）
- 为什么不用策略/工厂/单例模式（权衡分析）
- 如何设计构造函数、公开方法、私有成员
- 最终的类图设计

接下来，第3章将逐步实现DMMotor类的每个方法。

---

# 第3章：逐步实现DMMotor类

现在到了最重要的部分：**动手实现代码**。本章将逐个方法详细讲解实现步骤、算法原理和注意事项。

**学习建议：**
- 先理解算法思路，再看代码实现
- 尝试自己实现，然后对照参考代码
- 注意每个细节的设计考量

---

## 3.1 头文件设计（dm_motor.hpp）

头文件是类的"接口说明书"，需要清晰地展示类的功能。

### 3.1.1 Config结构体设计

**设计思路：**
Config包含所有**初始化时需要的不可变参数**。

```cpp
struct Config {
    uint16_t motor_id;  // 电机CAN ID
    hcan_t* hcan;       // CAN总线句柄指针
    float p_max;        // 最大位置 (rad)
    float v_max;        // 最大速度 (rad/s)
    float t_max;        // 最大扭矩 (N·m)
};
```

**为什么这样设计？**

1. **motor_id**：硬件电机的ID，初始化后不变
2. **hcan**：指向CAN总线的指针（如&hfdcan1或&hfdcan2），支持多CAN总线
3. **p_max/v_max/t_max**：电机型号的物理限制，用于数据转换时的范围映射

**使用示例：**
```cpp
DMMotor::Config cfg;
cfg.motor_id = 0x01;
cfg.hcan = &hfdcan1;
cfg.p_max = 12.5f;  // DM4310: ±12.5 rad (约±2圈)
cfg.v_max = 30.0f;  // DM4310: ±30 rad/s
cfg.t_max = 10.0f;  // DM4310: ±10 N·m

DMMotor motor1(cfg);
```

---

### 3.1.2 Feedback结构体设计

**设计思路：**
Feedback包含电机返回的所有实时状态信息。

```cpp
struct Feedback {
    float position;           // 当前位置 (rad)
    float velocity;           // 当前速度 (rad/s)
    float torque;             // 当前扭矩 (N·m)
    float temperature_mos;    // MOS管温度 (°C)
    float temperature_coil;   // 线圈温度 (°C)
    int error_state;          // 错误状态码
};
```

**字段说明：**
- **position/velocity/torque**：核心运动参数
- **temperature_mos/coil**：温度监控（过热保护）
- **error_state**：错误码（用于故障诊断）

**使用示例：**
```cpp
const DMMotor::Feedback& fb = motor1.getFeedback();
if (fb.temperature_mos > 80.0f) {
    // 温度过高，降低功率
}
```

---

### 3.1.3 公开接口声明

**完整的公开接口：**

```cpp
class DMMotor {
public:
    // 嵌套结构体
    struct Config { /* ... */ };
    struct Feedback { /* ... */ };

    // 构造函数
    explicit DMMotor(const Config& config);

    // 基础控制
    void enable();
    void disable();

    // 4种控制模式
    void setMIT(float pos, float vel, float kp, float kd, float torque);
    void setPosition(float pos, float vel);
    void setSpeed(float vel);
    void setHybrid(float pos, float vel, float current);

    // 反馈接口
    void onCANReceive(const uint8_t* data, uint8_t len);
    const Feedback& getFeedback() const;
};
```

**设计要点：**

1. **explicit构造函数**：防止隐式类型转换
   ```cpp
   DMMotor motor1(cfg);           // ✅ 正确
   DMMotor motor2 = cfg;          // ❌ 被explicit阻止（避免误用）
   ```

2. **const引用参数**：避免拷贝，提高效率
   ```cpp
   DMMotor(const Config& config);  // 传引用，不拷贝
   ```

3. **const方法**：getFeedback不修改对象状态
   ```cpp
   const Feedback& getFeedback() const;  // 两个const
   ```

---

### 3.1.4 私有成员声明

**完整的私有成员：**

```cpp
private:
    // 数据成员
    Config config_;       // 配置参数
    Feedback feedback_;   // 反馈数据

    // 辅助函数（CAN协议封装）
    uint16_t floatToUint(float x, float x_min, float x_max, uint8_t bits);
    float uintToFloat(uint16_t x_int, float x_min, float x_max, uint8_t bits);
    void sendCANFrame(uint16_t id, const uint8_t* data, uint8_t len);
```

**为什么私有？**

- **config_/feedback_**：防止外部随意修改，保证数据一致性
- **floatToUint/uintToFloat**：CAN协议的实现细节，用户不关心
- **sendCANFrame**：底层发送函数，封装HAL库调用

**命名约定：**
- 私有成员变量加下划线后缀：`config_`、`feedback_`
- 避免与参数名冲突，提高可读性

---

## 3.2 构造函数实现

构造函数负责初始化对象，是对象生命周期的起点。

### 3.2.1 参数校验逻辑

**思考：构造函数应该做什么？**

1. ✅ 保存配置参数
2. ✅ 初始化反馈数据（清零）
3. ❌ 不发送CAN帧（构造函数不应有副作用）
4. ❌ 不使能电机（用户显式调用enable()）

**校验内容：**
- 检查指针是否为nullptr
- 检查参数范围是否合理

### 3.2.2 成员初始化列表

**推荐实现：**

```cpp
DMMotor::DMMotor(const Config& config)
    : config_(config),               // 拷贝config
      feedback_{}                    // 零初始化feedback
{
    // 参数校验
    if (config_.hcan == nullptr) {
        // 错误处理：可以设置error_state或触发断言
        feedback_.error_state = -1;  // 标记配置错误
        return;
    }

    if (config_.p_max <= 0.0f || config_.v_max <= 0.0f || config_.t_max <= 0.0f) {
        feedback_.error_state = -2;  // 参数范围错误
        return;
    }

    // 初始化成功
    feedback_.error_state = 0;
}
```

**代码讲解：**

1. **成员初始化列表**（冒号后的部分）
   ```cpp
   : config_(config),   // 调用Config的拷贝构造函数
     feedback_{}        // 值初始化（所有成员置0）
   ```
   - 比在函数体内赋值更高效（直接构造，无需先默认构造再赋值）
   - `{}`表示值初始化，所有浮点数为0.0f，整数为0

2. **参数校验**
   ```cpp
   if (config_.hcan == nullptr) {
       feedback_.error_state = -1;
       return;
   }
   ```
   - 检查CAN句柄是否有效
   - 错误时设置error_state并提前返回

3. **不在构造函数中使能电机**
   - 原因：构造函数不应有副作用
   - 用户需要显式调用`motor1.enable()`

**错误处理策略：**

嵌入式系统通常不使用异常（exception），我们用以下方式：
- 设置`error_state`标志
- 可选：触发断言（调试模式）
- 可选：打印日志

**使用示例：**

```cpp
DMMotor::Config cfg;
cfg.motor_id = 0x01;
cfg.hcan = &hfdcan1;
cfg.p_max = 12.5f;
cfg.v_max = 30.0f;
cfg.t_max = 10.0f;

DMMotor motor1(cfg);  // 构造对象

// 检查初始化是否成功
const DMMotor::Feedback& fb = motor1.getFeedback();
if (fb.error_state != 0) {
    // 初始化失败，处理错误
}
```

---

## 3.3 enable/disable实现

使能/失能是电机的基础控制命令。

### 3.3.1 CAN协议细节

根据DM电机手册，使能/失能的CAN协议如下：

**使能命令：**
```
CAN ID: 0xFFFF (固定)
数据长度: 8字节
数据内容: [FF FF FF FF FF FF FF FC]
          前7字节全为0xFF，最后1字节为0xFC
```

**失能命令：**
```
CAN ID: 0xFFFF (固定)
数据长度: 8字节
数据内容: [FF FF FF FF FF FF FF FD]
          前7字节全为0xFF，最后1字节为0xFD
```

**为什么ID是0xFFFF？**
- 这是DM电机的广播ID，所有电机都会响应
- 但电机会根据后续的命令字节判断是否针对自己

---

### 3.3.2 完整代码实现

**enable实现：**

```cpp
void DMMotor::enable() {
    uint8_t data[8] = {0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFC};
    sendCANFrame(0xFFFF, data, 8);
}
```

**disable实现：**

```cpp
void DMMotor::disable() {
    uint8_t data[8] = {0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFD};
    sendCANFrame(0xFFFF, data, 8);
}
```

**代码讲解：**

1. **固定的数据帧**
   - 使能：最后一字节0xFC
   - 失能：最后一字节0xFD
   - 其余7字节都是0xFF

2. **sendCANFrame封装**
   - 隐藏了底层HAL库调用
   - 统一的CAN发送接口
   - 便于后续优化（如添加发送队列）

**sendCANFrame实现（私有函数）：**

```cpp
void DMMotor::sendCANFrame(uint16_t id, const uint8_t* data, uint8_t len) {
    // 直接调用BSP层的发送函数
    fdcanx_send_data(config_.hcan, id, const_cast<uint8_t*>(data), len);
}
```

**为什么需要const_cast？**
- `fdcanx_send_data`的签名是`void fdcanx_send_data(hcan_t* hcan, uint16_t id, uint8_t *data, uint8_t len)`
- 参数`data`是非const指针（虽然实际不修改）
- 我们的接口用const保证安全性，调用时需要cast

**使用示例：**

```cpp
DMMotor motor1(config);

motor1.enable();   // 使能电机

// ... 执行控制

motor1.disable();  // 失能电机（安全停止）
```

**注意事项：**

1. **使能后才能控制**
   ```cpp
   motor1.setSpeed(5.0f);  // ❌ 如果未使能，电机不响应
   motor1.enable();
   motor1.setSpeed(5.0f);  // ✅ 使能后才有效
   ```

2. **紧急停止用disable**
   ```cpp
   if (emergency_stop) {
       motor1.disable();  // 立即失能，电机自由停转
   }
   ```

3. **每次上电后需要重新使能**
   - 电机断电后失能状态会丢失
   - 程序启动时需要调用enable()

---

## 3.4 setMIT方法实现（重点）

MIT模式是最复杂的控制模式，它将5个参数打包进8字节的CAN帧。本节将详细讲解实现过程。

### 3.4.1 参数检查与裁剪

**设计思路：**

在发送之前，需要确保参数在有效范围内，避免：
1. 数据溢出（超出物理限制）
2. 转换算法错误（超出映射范围）

**参数范围：**

```cpp
// 位置：使用motor的PMAX
float pos_min = -config_.p_max;
float pos_max = config_.p_max;

// 速度：使用motor的VMAX
float vel_min = -config_.v_max;
float vel_max = config_.v_max;

// 扭矩：使用motor的TMAX
float tor_min = -config_.t_max;
float tor_max = config_.t_max;

// Kp/Kd：固定范围（DM电机协议规定）
const float KP_MIN = 0.0f;
const float KP_MAX = 500.0f;
const float KD_MIN = 0.0f;
const float KD_MAX = 5.0f;
```

**裁剪函数（clamp）：**

```cpp
// 辅助函数：将x限制在[min, max]范围内
float clamp(float x, float min, float max) {
    if (x < min) return min;
    if (x > max) return max;
    return x;
}
```

**应用裁剪：**

```cpp
void DMMotor::setMIT(float pos, float vel, float kp, float kd, float torque) {
    // 参数裁剪
    pos = clamp(pos, -config_.p_max, config_.p_max);
    vel = clamp(vel, -config_.v_max, config_.v_max);
    torque = clamp(torque, -config_.t_max, config_.t_max);
    kp = clamp(kp, 0.0f, 500.0f);
    kd = clamp(kd, 0.0f, 5.0f);

    // ... 后续处理
}
```

**为什么裁剪而不是报错？**

- **裁剪（Saturate）**：更符合控制系统的实际需求
  - 例如：请求速度35 rad/s，但VMAX=30，自动限制为30
  - 系统仍能运行，只是达不到期望值

- **报错（Error）**：更严格，但可能导致系统停止
  - 适用于安全关键系统
  - 需要额外的错误处理代码

**选择建议：**
- 开发阶段：报错 + 日志，帮助发现问题
- 生产阶段：裁剪，保证鲁棒性

---

### 3.4.2 floatToUint转换算法

**算法目标：**

将浮点数`x ∈ [x_min, x_max]`映射到整数`result ∈ [0, 2^bits - 1]`

**数学推导：**

1. **归一化到[0, 1]：**
   ```
   ratio = (x - x_min) / (x_max - x_min)
   ```
   - 例如：x=0, x_min=-12.5, x_max=12.5
   - ratio = (0 - (-12.5)) / (12.5 - (-12.5)) = 12.5 / 25 = 0.5

2. **映射到整数范围：**
   ```
   result = ratio × (2^bits - 1)
   ```
   - 例如：16位，ratio=0.5
   - result = 0.5 × (2^16 - 1) = 0.5 × 65535 = 32767

**完整实现：**

```cpp
uint16_t DMMotor::floatToUint(float x, float x_min, float x_max, uint8_t bits) {
    // 第1步：计算归一化比例
    float span = x_max - x_min;
    float ratio = (x - x_min) / span;

    // 第2步：映射到整数范围
    uint16_t max_val = (1 << bits) - 1;  // 2^bits - 1
    uint16_t result = (uint16_t)(ratio * max_val);

    return result;
}
```

**边界情况处理：**

```cpp
// 改进版：处理边界和异常情况
uint16_t DMMotor::floatToUint(float x, float x_min, float x_max, uint8_t bits) {
    // 防止除零
    if (x_max <= x_min) return 0;

    // 裁剪到范围内
    if (x < x_min) x = x_min;
    if (x > x_max) x = x_max;

    // 线性映射
    float span = x_max - x_min;
    float ratio = (x - x_min) / span;
    uint16_t max_val = (1 << bits) - 1;
    uint16_t result = (uint16_t)(ratio * max_val);

    return result;
}
```

**示例计算：**

**示例1：位置（16位）**
```
输入: x = 6.28 rad (1圈)
范围: [-12.5, 12.5] rad
位数: 16

计算:
span = 12.5 - (-12.5) = 25
ratio = (6.28 - (-12.5)) / 25 = 18.78 / 25 = 0.7512
max_val = 2^16 - 1 = 65535
result = 0.7512 × 65535 = 49225 (0xC049)
```

**示例2：速度（12位）**
```
输入: x = 10 rad/s
范围: [-30, 30] rad/s
位数: 12

计算:
span = 30 - (-30) = 60
ratio = (10 - (-30)) / 60 = 40 / 60 = 0.6667
max_val = 2^12 - 1 = 4095
result = 0.6667 × 4095 = 2730 (0xAAA)
```

---

### 3.4.3 位打包技巧

**问题：如何将5个参数打包进8字节？**

MIT模式的数据分布：
```
位置:  16 bit → 需要 2 字节
速度:  12 bit → 需要 1.5 字节
Kp:    12 bit → 需要 1.5 字节
Kd:    12 bit → 需要 1.5 字节
扭矩:  12 bit → 需要 1.5 字节
总计:  64 bit = 8 字节（正好）
```

**字节分配：**

```
Byte[0]:   位置高8位
Byte[1]:   位置低8位
Byte[2]:   速度高8位
Byte[3]:   速度低4位 | Kp高4位
Byte[4]:   Kp低8位
Byte[5]:   Kd高8位
Byte[6]:   Kd低4位 | 扭矩高4位
Byte[7]:   扭矩低8位
```

**关键技巧：跨字节打包**

当数据跨越字节边界时，需要用位操作：

**示例：速度（12位）如何放入Byte[2]和Byte[3]？**

假设速度的12位整数为：`0x123` (二进制：0001 0010 0011)

```
步骤1：高8位放入Byte[2]
  vel_tmp >> 4 = 0x123 >> 4 = 0x12
  Byte[2] = 0x12

步骤2：低4位放入Byte[3]的高4位
  vel_tmp & 0xF = 0x123 & 0xF = 0x3  (取低4位)
  (vel_tmp & 0xF) << 4 = 0x3 << 4 = 0x30  (左移4位)
  Byte[3]高4位 = 0x30
```

**完整位打包代码：**

```cpp
// 假设已经通过floatToUint得到5个整数
uint16_t pos_tmp = floatToUint(pos, -config_.p_max, config_.p_max, 16);
uint16_t vel_tmp = floatToUint(vel, -config_.v_max, config_.v_max, 12);
uint16_t kp_tmp  = floatToUint(kp, 0.0f, 500.0f, 12);
uint16_t kd_tmp  = floatToUint(kd, 0.0f, 5.0f, 12);
uint16_t tor_tmp = floatToUint(torque, -config_.t_max, config_.t_max, 12);

// 位打包
uint8_t data[8];

// Byte[0-1]: 位置（16位，完整）
data[0] = (pos_tmp >> 8);   // 高8位
data[1] = pos_tmp & 0xFF;   // 低8位

// Byte[2]: 速度高8位
data[2] = (vel_tmp >> 4);

// Byte[3]: 速度低4位 + Kp高4位
data[3] = ((vel_tmp & 0xF) << 4) | (kp_tmp >> 8);

// Byte[4]: Kp低8位
data[4] = kp_tmp & 0xFF;

// Byte[5]: Kd高8位
data[5] = (kd_tmp >> 4);

// Byte[6]: Kd低4位 + 扭矩高4位
data[6] = ((kd_tmp & 0xF) << 4) | (tor_tmp >> 8);

// Byte[7]: 扭矩低8位
data[7] = tor_tmp & 0xFF;
```

**位操作详解：**

1. **右移（>>）**：提取高位
   ```cpp
   uint16_t x = 0x1234;
   uint8_t high = x >> 8;  // 0x12
   ```

2. **与运算（&）**：提取低位
   ```cpp
   uint16_t x = 0x1234;
   uint8_t low = x & 0xFF;  // 0x34
   ```

3. **左移（<<）**：移动到高位
   ```cpp
   uint8_t x = 0x03;
   uint8_t shifted = x << 4;  // 0x30
   ```

4. **或运算（|）**：合并两个半字节
   ```cpp
   uint8_t high_nibble = 0x30;
   uint8_t low_nibble = 0x04;
   uint8_t combined = high_nibble | low_nibble;  // 0x34
   ```

**图解：Byte[3]的构造过程**

```
速度低4位: 0x3        Kp高4位: 0x4
二进制:    0011       二进制:   0100

步骤1：速度低4位左移4位
  0x3 << 4 = 0011 0000 = 0x30

步骤2：Kp高4位右移8位
  0x456 >> 8 = 0x4

步骤3：或运算合并
  0x30 | 0x04 = 0011 0000 | 0000 0100 = 0011 0100 = 0x34

最终: Byte[3] = 0x34
```

---

### 3.4.4 CAN帧发送

**CAN ID计算：**

MIT模式的CAN ID = 电机ID + MIT_MODE偏移量

```cpp
#define MIT_MODE 0x000

uint16_t can_id = config_.motor_id + MIT_MODE;
// 例如：motor_id = 0x01
//       can_id = 0x01 + 0x000 = 0x01
```

**发送CAN帧：**

```cpp
sendCANFrame(can_id, data, 8);
```

**完整流程：**

```
用户调用 → setMIT(参数) → floatToUint转换 → 位打包 → sendCANFrame → fdcanx_send_data → 硬件发送
```

---

### 3.4.5 完整代码实现

**最终的setMIT实现：**

```cpp
void DMMotor::setMIT(float pos, float vel, float kp, float kd, float torque) {
    // 第1步：参数裁剪
    pos = clamp(pos, -config_.p_max, config_.p_max);
    vel = clamp(vel, -config_.v_max, config_.v_max);
    torque = clamp(torque, -config_.t_max, config_.t_max);
    kp = clamp(kp, 0.0f, 500.0f);
    kd = clamp(kd, 0.0f, 5.0f);

    // 第2步：浮点数转整数
    uint16_t pos_tmp = floatToUint(pos, -config_.p_max, config_.p_max, 16);
    uint16_t vel_tmp = floatToUint(vel, -config_.v_max, config_.v_max, 12);
    uint16_t kp_tmp  = floatToUint(kp, 0.0f, 500.0f, 12);
    uint16_t kd_tmp  = floatToUint(kd, 0.0f, 5.0f, 12);
    uint16_t tor_tmp = floatToUint(torque, -config_.t_max, config_.t_max, 12);

    // 第3步：位打包
    uint8_t data[8];
    data[0] = (pos_tmp >> 8);
    data[1] = pos_tmp & 0xFF;
    data[2] = (vel_tmp >> 4);
    data[3] = ((vel_tmp & 0xF) << 4) | (kp_tmp >> 8);
    data[4] = kp_tmp & 0xFF;
    data[5] = (kd_tmp >> 4);
    data[6] = ((kd_tmp & 0xF) << 4) | (tor_tmp >> 8);
    data[7] = tor_tmp & 0xFF;

    // 第4步：发送CAN帧
    uint16_t can_id = config_.motor_id + 0x000;  // MIT_MODE = 0x000
    sendCANFrame(can_id, data, 8);
}
```

**代码注释版（教学用）：**

```cpp
void DMMotor::setMIT(float pos, float vel, float kp, float kd, float torque) {
    // ========== 第1步：参数裁剪 ==========
    // 确保参数在有效范围内，避免溢出
    pos = clamp(pos, -config_.p_max, config_.p_max);
    vel = clamp(vel, -config_.v_max, config_.v_max);
    torque = clamp(torque, -config_.t_max, config_.t_max);
    kp = clamp(kp, 0.0f, 500.0f);
    kd = clamp(kd, 0.0f, 5.0f);

    // ========== 第2步：浮点数转整数 ==========
    // 使用线性映射将浮点数转换为定点整数
    // 位置：16位，范围[-PMAX, PMAX]
    uint16_t pos_tmp = floatToUint(pos, -config_.p_max, config_.p_max, 16);

    // 速度：12位，范围[-VMAX, VMAX]
    uint16_t vel_tmp = floatToUint(vel, -config_.v_max, config_.v_max, 12);

    // Kp：12位，范围[0, 500]
    uint16_t kp_tmp  = floatToUint(kp, 0.0f, 500.0f, 12);

    // Kd：12位，范围[0, 5]
    uint16_t kd_tmp  = floatToUint(kd, 0.0f, 5.0f, 12);

    // 扭矩：12位，范围[-TMAX, TMAX]
    uint16_t tor_tmp = floatToUint(torque, -config_.t_max, config_.t_max, 12);

    // ========== 第3步：位打包（8字节数据帧）==========
    uint8_t data[8];

    // Byte[0-1]: 位置（16位完整）
    data[0] = (pos_tmp >> 8);     // 位置高8位
    data[1] = pos_tmp & 0xFF;     // 位置低8位

    // Byte[2]: 速度高8位
    data[2] = (vel_tmp >> 4);

    // Byte[3]: 速度低4位(高半字节) + Kp高4位(低半字节)
    data[3] = ((vel_tmp & 0xF) << 4) | (kp_tmp >> 8);

    // Byte[4]: Kp低8位
    data[4] = kp_tmp & 0xFF;

    // Byte[5]: Kd高8位
    data[5] = (kd_tmp >> 4);

    // Byte[6]: Kd低4位(高半字节) + 扭矩高4位(低半字节)
    data[6] = ((kd_tmp & 0xF) << 4) | (tor_tmp >> 8);

    // Byte[7]: 扭矩低8位
    data[7] = tor_tmp & 0xFF;

    // ========== 第4步：发送CAN帧 ==========
    uint16_t can_id = config_.motor_id + 0x000;  // MIT模式ID偏移量为0
    sendCANFrame(can_id, data, 8);
}
```

**使用示例：**

```cpp
DMMotor motor1(config);
motor1.enable();

// MIT模式控制
// 参数：位置0 rad, 速度5 rad/s, Kp=10, Kd=0.5, 扭矩0 N·m
motor1.setMIT(0.0f, 5.0f, 10.0f, 0.5f, 0.0f);
```

**调试技巧：**

可以添加打印函数来验证数据打包：

```cpp
void printDataFrame(const uint8_t* data, uint8_t len) {
    for (uint8_t i = 0; i < len; i++) {
        printf("%02X ", data[i]);
    }
    printf("\n");
}

// 在setMIT中调用
printDataFrame(data, 8);
// 输出示例: 7F FF 0A A8 56 78 9A BC
```

---

**3.4节总结：**

✅ 你现在已经掌握了：
- 参数裁剪的重要性和实现
- floatToUint线性映射算法的数学原理
- 位打包技巧（移位、与、或运算）
- 完整的setMIT实现流程

接下来将实现其他3种控制模式，它们比MIT模式简单很多。

---

## 3.5 setPosition方法实现

位置模式用于精确定位，发送目标位置和速度限制。

### 数据帧格式

位置模式使用**直接内存拷贝**，不需要复杂的位打包：

```
Byte[0-3]: 位置 (float, 4字节)
Byte[4-7]: 速度 (float, 4字节)
```

### 实现代码

```cpp
void DMMotor::setPosition(float pos, float vel) {
    // 第1步：参数裁剪（可选）
    // pos和vel通常不限制范围，由电机内部控制

    // 第2步：准备数据帧
    uint8_t data[8];

    // 直接内存拷贝（利用指针类型转换）
    uint8_t* pos_bytes = (uint8_t*)&pos;  // float的字节表示
    uint8_t* vel_bytes = (uint8_t*)&vel;

    // Byte[0-3]: 位置
    data[0] = pos_bytes[0];
    data[1] = pos_bytes[1];
    data[2] = pos_bytes[2];
    data[3] = pos_bytes[3];

    // Byte[4-7]: 速度
    data[4] = vel_bytes[0];
    data[5] = vel_bytes[1];
    data[6] = vel_bytes[2];
    data[7] = vel_bytes[3];

    // 第3步：发送CAN帧
    uint16_t can_id = config_.motor_id + 0x100;  // POS_MODE = 0x100
    sendCANFrame(can_id, data, 8);
}
```

### 代码讲解

**1. 为什么用内存拷贝而非floatToUint？**

- 位置模式不需要压缩数据（有8字节空间）
- 直接传输float，精度更高（32位浮点数）
- 简化实现，无需范围映射

**2. 指针类型转换技巧**

```cpp
float pos = 3.14f;
uint8_t* pos_bytes = (uint8_t*)&pos;

// pos的内存布局（小端序，4字节）：
// pos_bytes[0] = 0xC3
// pos_bytes[1] = 0xF5
// pos_bytes[2] = 0x48
// pos_bytes[3] = 0x40
// (IEEE 754表示)
```

**3. 字节序问题**

- STM32是小端序（Little Endian）
- DM电机也是小端序
- 直接拷贝字节，无需转换

### 使用示例

```cpp
motor1.enable();

// 位置控制：移动到6.28 rad (1圈)，速度限制5 rad/s
motor1.setPosition(6.28f, 5.0f);

// 位置控制：移动到0 rad (归零)，速度限制10 rad/s
motor1.setPosition(0.0f, 10.0f);
```

### 注意事项

1. **速度参数是限制，不是目标**
   - `vel`表示最大速度，电机会自动规划轨迹
   - 电机实际速度 ≤ vel

2. **位置是绝对位置**
   - 不是增量，是目标绝对位置
   - 电机会从当前位置移动到目标位置

3. **阻塞还是非阻塞？**
   - setPosition是非阻塞的，发送后立即返回
   - 电机在后台执行运动
   - 可通过getFeedback()查询当前位置

---

## 3.6 setSpeed方法实现

速度模式是最简单的控制模式，只发送目标速度。

### 数据帧格式

速度模式只需4字节：

```
Byte[0-3]: 速度 (float, 4字节)
```

### 实现代码

```cpp
void DMMotor::setSpeed(float vel) {
    // 第1步：参数裁剪（可选）
    vel = clamp(vel, -config_.v_max, config_.v_max);

    // 第2步：准备数据帧
    uint8_t data[4];  // 只需4字节

    // 直接内存拷贝
    uint8_t* vel_bytes = (uint8_t*)&vel;
    data[0] = vel_bytes[0];
    data[1] = vel_bytes[1];
    data[2] = vel_bytes[2];
    data[3] = vel_bytes[3];

    // 第3步：发送CAN帧
    uint16_t can_id = config_.motor_id + 0x200;  // SPD_MODE = 0x200
    sendCANFrame(can_id, data, 4);  // 注意：只发送4字节
}
```

### 优化版：使用memcpy

```cpp
void DMMotor::setSpeed(float vel) {
    vel = clamp(vel, -config_.v_max, config_.v_max);

    uint8_t data[4];
    // 使用memcpy更简洁
    memcpy(data, &vel, sizeof(float));

    uint16_t can_id = config_.motor_id + 0x200;
    sendCANFrame(can_id, data, 4);
}
```

### 使用示例

```cpp
motor1.enable();

// 速度控制：5 rad/s正转
motor1.setSpeed(5.0f);

// 速度控制：-10 rad/s反转
motor1.setSpeed(-10.0f);

// 停止
motor1.setSpeed(0.0f);
```

### 应用场景

**适合速度模式的场景：**
- 轮式机器人：恒速行驶
- 风扇：恒定转速
- 传送带：恒速传输

**不适合速度模式的场景：**
- 精确定位：用位置模式
- 力控制：用MIT模式

---

## 3.7 setHybrid方法实现

混合模式（PSI模式）结合了位置、速度、电流控制。

### 数据帧格式

混合编码，8字节包含3个参数：

```
Byte[0-3]: 位置 (float, 4字节)
Byte[4-5]: 速度 (uint16, 2字节，需乘以100)
Byte[6-7]: 电流 (uint16, 2字节，需乘以10000)
```

### 实现代码

```cpp
void DMMotor::setHybrid(float pos, float vel, float current) {
    // 第1步：参数裁剪（可选）
    // pos通常不限制
    // vel和current根据需要裁剪

    // 第2步：数据转换
    // 速度：乘以100，转为uint16
    uint16_t vel_int = (uint16_t)(vel * 100.0f);

    // 电流：乘以10000，转为uint16
    uint16_t cur_int = (uint16_t)(current * 10000.0f);

    // 第3步：准备数据帧
    uint8_t data[8];

    // Byte[0-3]: 位置（float直接拷贝）
    uint8_t* pos_bytes = (uint8_t*)&pos;
    data[0] = pos_bytes[0];
    data[1] = pos_bytes[1];
    data[2] = pos_bytes[2];
    data[3] = pos_bytes[3];

    // Byte[4-5]: 速度（uint16）
    data[4] = vel_int & 0xFF;        // 低8位
    data[5] = (vel_int >> 8) & 0xFF; // 高8位

    // Byte[6-7]: 电流（uint16）
    data[6] = cur_int & 0xFF;        // 低8位
    data[7] = (cur_int >> 8) & 0xFF; // 高8位

    // 第4步：发送CAN帧
    uint16_t can_id = config_.motor_id + 0x300;  // PSI_MODE = 0x300
    sendCANFrame(can_id, data, 8);
}
```

### 代码讲解

**1. 为什么速度乘以100？**

```
原因：压缩数据范围
例如：vel = 1.5 rad/s
     vel_int = 1.5 × 100 = 150
     用uint16表示，范围：0 ~ 65535 → 实际速度：0 ~ 655.35 rad/s

精度：0.01 rad/s（对速度控制足够）
```

**2. 为什么电流乘以10000？**

```
原因：电流值较小，需要更高精度
例如：current = 0.02 A
     cur_int = 0.02 × 10000 = 200
     用uint16表示，范围：0 ~ 65535 → 实际电流：0 ~ 6.5535 A

精度：0.0001 A (0.1 mA)
```

**3. 字节序**

注意uint16的字节序：
```cpp
uint16_t vel_int = 150;  // 0x0096

// 小端序：低字节在前
data[4] = 0x96;  // 低8位
data[5] = 0x00;  // 高8位
```

### 使用示例

```cpp
motor1.enable();

// 混合控制：位置6.28 rad，速度1 rad/s，电流0.02 A
motor1.setHybrid(6.28f, 1.0f, 0.02f);

// 典型应用：关节电机的柔顺控制
// 目标位置 + 速度限制 + 电流（力矩）限制
motor1.setHybrid(target_pos, 5.0f, 0.1f);
```

### 应用场景

**混合模式的优势：**
- 位置控制 + 力矩限制（柔顺控制）
- 避免过大冲击力
- 适合人机交互场景（机械臂、外骨骼）

**示例：抓取物体**

```cpp
// 场景：机械手抓取易碎物品

// 第1步：快速移动到物体附近
motor1.setPosition(approach_pos, 10.0f);
HAL_Delay(500);  // 等待到达

// 第2步：慢速接近，限制力矩（避免压碎）
motor1.setHybrid(grasp_pos, 1.0f, 0.05f);  // 电流限制50mA

// 第3步：检测反馈，判断是否抓取成功
const DMMotor::Feedback& fb = motor1.getFeedback();
if (fb.torque > threshold) {
    // 检测到接触，停止
    motor1.setSpeed(0.0f);
}
```

---

**3.5-3.7节总结：**

| 模式 | 参数数量 | 数据长度 | 编码方式 | 复杂度 |
|------|---------|---------|---------|--------|
| MIT | 5个 | 8字节 | 位打包 | ⭐⭐⭐⭐⭐ |
| 位置 | 2个 | 8字节 | float直接拷贝 | ⭐⭐ |
| 速度 | 1个 | 4字节 | float直接拷贝 | ⭐ |
| 混合 | 3个 | 8字节 | float + uint16 | ⭐⭐⭐ |

✅ 你现在已经实现了4种控制模式，接下来将实现反馈数据解析。

---

## 3.8 onCANReceive反馈解析

电机返回的反馈帧包含位置、速度、扭矩、温度等信息，需要正确解析。

### 3.8.1 uintToFloat转换算法

**算法目标：**

将整数`x_int ∈ [0, 2^bits - 1]`映射回浮点数`x ∈ [x_min, x_max]`

这是floatToUint的逆过程。

**数学推导：**

1. **归一化到[0, 1]：**
   ```
   ratio = x_int / (2^bits - 1)
   ```
   - 例如：x_int=32767, bits=16
   - ratio = 32767 / 65535 = 0.5

2. **映射到实际范围：**
   ```
   x = ratio × (x_max - x_min) + x_min
   ```
   - 例如：ratio=0.5, x_min=-12.5, x_max=12.5
   - x = 0.5 × 25 + (-12.5) = 12.5 - 12.5 = 0

**完整实现：**

```cpp
float DMMotor::uintToFloat(uint16_t x_int, float x_min, float x_max, uint8_t bits) {
    // 第1步：归一化到[0, 1]
    uint16_t max_val = (1 << bits) - 1;  // 2^bits - 1
    float ratio = (float)x_int / (float)max_val;

    // 第2步：映射到实际范围
    float span = x_max - x_min;
    float x = ratio * span + x_min;

    return x;
}
```

**示例计算：**

**示例1：位置（16位）**
```
输入: x_int = 49225 (0xC049)
范围: [-12.5, 12.5] rad
位数: 16

计算:
max_val = 2^16 - 1 = 65535
ratio = 49225 / 65535 = 0.7512
span = 12.5 - (-12.5) = 25
x = 0.7512 × 25 + (-12.5) = 18.78 - 12.5 = 6.28 rad
```

**示例2：速度（12位）**
```
输入: x_int = 2730 (0xAAA)
范围: [-30, 30] rad/s
位数: 12

计算:
max_val = 2^12 - 1 = 4095
ratio = 2730 / 4095 = 0.6667
span = 30 - (-30) = 60
x = 0.6667 × 60 + (-30) = 40 - 30 = 10 rad/s
```

---

### 3.8.2 位解包技巧

**反馈帧格式（8字节）：**

```
Byte[0-1]: 位置 (16 bit)
Byte[2-3]: 速度 (12 bit)
Byte[3-4]: 扭矩 (12 bit)
Byte[5]:   MOS管温度 (8 bit)
Byte[6]:   线圈温度 (8 bit)
Byte[7]:   错误码 (8 bit)
```

**位解包过程：**

**1. 提取位置（16位完整）：**

```cpp
uint16_t pos_int = (rx_data[0] << 8) | rx_data[1];
```

示例：
```
rx_data[0] = 0xAB, rx_data[1] = 0xCD
pos_int = (0xAB << 8) | 0xCD = 0xABCD
```

**2. 提取速度（12位，跨字节）：**

```cpp
uint16_t vel_int = (rx_data[2] << 4) | (rx_data[3] >> 4);
```

示例：
```
rx_data[2] = 0x12, rx_data[3] = 0x34

步骤1：rx_data[2] << 4
  0x12 << 4 = 0001 0010 << 4 = 0001 0010 0000 = 0x120

步骤2：rx_data[3] >> 4
  0x34 >> 4 = 0011 0100 >> 4 = 0000 0011 = 0x3

步骤3：或运算
  0x120 | 0x3 = 0x123

vel_int = 0x123 (12位)
```

**3. 提取扭矩（12位，跨字节）：**

```cpp
uint16_t tor_int = ((rx_data[3] & 0xF) << 8) | rx_data[4];
```

示例：
```
rx_data[3] = 0x34, rx_data[4] = 0x56

步骤1：提取rx_data[3]的低4位
  rx_data[3] & 0xF = 0x34 & 0xF = 0x4

步骤2：左移8位
  0x4 << 8 = 0x400

步骤3：与rx_data[4]合并
  0x400 | 0x56 = 0x456

tor_int = 0x456 (12位)
```

**图解：Byte[3]的拆分**

```
Byte[3] = 0x34 (二进制: 0011 0100)

高4位: 0011 (0x3) → 速度的低4位
低4位: 0100 (0x4) → 扭矩的高4位

提取速度低4位: rx_data[3] >> 4 = 0x3
提取扭矩高4位: rx_data[3] & 0xF = 0x4
```

---

### 3.8.3 完整代码实现

**onCANReceive实现：**

```cpp
void DMMotor::onCANReceive(const uint8_t* data, uint8_t len) {
    // 参数校验
    if (data == nullptr || len < 8) {
        feedback_.error_state = -3;  // 数据错误
        return;
    }

    // ========== 第1步：位解包（提取整数）==========

    // 位置：16位完整
    uint16_t pos_int = (data[0] << 8) | data[1];

    // 速度：12位（Byte[2]高8位 + Byte[3]高4位）
    uint16_t vel_int = (data[2] << 4) | (data[3] >> 4);

    // 扭矩：12位（Byte[3]低4位 + Byte[4]）
    uint16_t tor_int = ((data[3] & 0xF) << 8) | data[4];

    // 温度：直接读取
    uint8_t temp_mos = data[5];
    uint8_t temp_coil = data[6];

    // 错误状态：直接读取
    uint8_t error = data[7];

    // ========== 第2步：整数转浮点数（逆映射）==========

    feedback_.position = uintToFloat(pos_int, -config_.p_max, config_.p_max, 16);
    feedback_.velocity = uintToFloat(vel_int, -config_.v_max, config_.v_max, 12);
    feedback_.torque = uintToFloat(tor_int, -config_.t_max, config_.t_max, 12);

    // ========== 第3步：保存温度和错误状态 ==========

    feedback_.temperature_mos = (float)temp_mos;    // MOS管温度（°C）
    feedback_.temperature_coil = (float)temp_coil;  // 线圈温度（°C）
    feedback_.error_state = error;                  // 错误码
}
```

**注释版（教学用）：**

```cpp
void DMMotor::onCANReceive(const uint8_t* data, uint8_t len) {
    // 参数校验
    if (data == nullptr || len < 8) {
        feedback_.error_state = -3;
        return;
    }

    // ========== 位解包：从8字节中提取各个字段 ==========

    // 位置：16位，完整存储在Byte[0-1]
    // Byte[0]是高8位，Byte[1]是低8位
    uint16_t pos_int = (data[0] << 8) | data[1];

    // 速度：12位，存储在Byte[2]和Byte[3]的高4位
    // Byte[2]包含高8位，Byte[3]的高4位包含低4位
    uint16_t vel_int = (data[2] << 4) | (data[3] >> 4);

    // 扭矩：12位，存储在Byte[3]的低4位和Byte[4]
    // Byte[3]的低4位包含高4位，Byte[4]包含低8位
    uint16_t tor_int = ((data[3] & 0xF) << 8) | data[4];

    // 温度：各占8位，直接读取
    uint8_t temp_mos = data[5];   // MOS管温度
    uint8_t temp_coil = data[6];  // 线圈温度

    // 错误状态：8位
    uint8_t error = data[7];

    // ========== 数据转换：整数映射回浮点数 ==========

    // 位置：16位整数 → 浮点数（范围：±PMAX）
    feedback_.position = uintToFloat(pos_int, -config_.p_max, config_.p_max, 16);

    // 速度：12位整数 → 浮点数（范围：±VMAX）
    feedback_.velocity = uintToFloat(vel_int, -config_.v_max, config_.v_max, 12);

    // 扭矩：12位整数 → 浮点数（范围：±TMAX）
    feedback_.torque = uintToFloat(tor_int, -config_.t_max, config_.t_max, 12);

    // 温度：直接转换为float（已经是°C）
    feedback_.temperature_mos = (float)temp_mos;
    feedback_.temperature_coil = (float)temp_coil;

    // 错误状态：保存原始值
    feedback_.error_state = error;
}
```

**调用方式（在CAN中断中）：**

```cpp
// CAN接收中断回调（在main.cpp或motor_task.cpp中）
void HAL_FDCAN_RxFifo0Callback(FDCAN_HandleTypeDef *hfdcan, uint32_t RxFifo0ITs) {
    if ((RxFifo0ITs & FDCAN_IT_RX_FIFO0_NEW_MESSAGE) != 0) {
        FDCAN_RxHeaderTypeDef RxHeader;
        uint8_t RxData[8];

        // 接收CAN数据
        HAL_FDCAN_GetRxMessage(hfdcan, FDCAN_RX_FIFO0, &RxHeader, RxData);

        // 根据ID分发给不同的电机
        uint16_t rx_id = RxHeader.Identifier;

        if (rx_id == 0x00) {
            motor1.onCANReceive(RxData, RxHeader.DataLength);
        } else if (rx_id == 0x01) {
            motor2.onCANReceive(RxData, RxHeader.DataLength);
        }
        // ... 其他电机
    }
}
```

**使用示例：**

```cpp
// 在主循环或任务中读取反馈
const DMMotor::Feedback& fb = motor1.getFeedback();

// 打印反馈信息
printf("Position: %.2f rad\n", fb.position);
printf("Velocity: %.2f rad/s\n", fb.velocity);
printf("Torque: %.2f Nm\n", fb.torque);
printf("Temp MOS: %.1f °C\n", fb.temperature_mos);
printf("Temp Coil: %.1f °C\n", fb.temperature_coil);

// 过热保护
if (fb.temperature_mos > 80.0f || fb.temperature_coil > 80.0f) {
    motor1.disable();  // 紧急停止
    printf("ERROR: Motor overheating!\n");
}
```

---

## 3.9 辅助函数实现

本节总结所有私有辅助函数的完整实现。

### 3.9.1 floatToUint算法推导

**完整实现（带错误处理）：**

```cpp
uint16_t DMMotor::floatToUint(float x, float x_min, float x_max, uint8_t bits) {
    // 边界检查：防止除零
    if (x_max <= x_min) {
        return 0;
    }

    // 边界检查：防止溢出
    if (bits > 16) {
        bits = 16;  // 限制最大16位
    }

    // 参数裁剪到范围内
    if (x < x_min) x = x_min;
    if (x > x_max) x = x_max;

    // 线性映射
    float span = x_max - x_min;
    float ratio = (x - x_min) / span;
    uint16_t max_val = (1 << bits) - 1;
    uint16_t result = (uint16_t)(ratio * max_val);

    return result;
}
```

**优化版（内联函数）：**

在头文件中声明为内联，提高性能：

```cpp
// dm_motor.hpp
class DMMotor {
private:
    // 声明为内联函数
    inline uint16_t floatToUint(float x, float x_min, float x_max, uint8_t bits);
};

// 实现（可以放在头文件中）
inline uint16_t DMMotor::floatToUint(float x, float x_min, float x_max, uint8_t bits) {
    // ... 实现代码
}
```

---

### 3.9.2 uintToFloat算法推导

**完整实现：**

```cpp
float DMMotor::uintToFloat(uint16_t x_int, float x_min, float x_max, uint8_t bits) {
    // 边界检查：防止除零
    if (x_max <= x_min) {
        return 0.0f;
    }

    // 边界检查：防止溢出
    if (bits > 16) {
        bits = 16;
    }

    // 归一化
    uint16_t max_val = (1 << bits) - 1;
    float ratio = (float)x_int / (float)max_val;

    // 映射到实际范围
    float span = x_max - x_min;
    float x = ratio * span + x_min;

    return x;
}
```

**算法验证：往返转换**

```cpp
// 测试：浮点数 → 整数 → 浮点数
float original = 6.28f;
uint16_t encoded = floatToUint(original, -12.5f, 12.5f, 16);
float decoded = uintToFloat(encoded, -12.5f, 12.5f, 16);

// decoded应该非常接近original（有精度损失）
printf("Original: %.6f\n", original);
printf("Encoded: %u\n", encoded);
printf("Decoded: %.6f\n", decoded);
printf("Error: %.6f\n", fabs(decoded - original));
```

**精度分析：**

16位编码的精度：
```
范围: 25 rad
离散值: 2^16 = 65536
精度: 25 / 65536 ≈ 0.00038 rad ≈ 0.022°
```

这个精度对电机控制完全足够。

---

### 3.9.3 sendCANFrame封装

**基础实现：**

```cpp
void DMMotor::sendCANFrame(uint16_t id, const uint8_t* data, uint8_t len) {
    // 调用BSP层的发送函数
    // 注意：fdcanx_send_data的data参数是非const，需要cast
    fdcanx_send_data(config_.hcan, id, const_cast<uint8_t*>(data), len);
}
```

**增强版（带错误检查）：**

```cpp
void DMMotor::sendCANFrame(uint16_t id, const uint8_t* data, uint8_t len) {
    // 参数校验
    if (config_.hcan == nullptr || data == nullptr || len == 0) {
        feedback_.error_state = -4;  // 发送参数错误
        return;
    }

    // 调用BSP层发送
    fdcanx_send_data(config_.hcan, id, const_cast<uint8_t*>(data), len);

    // 可选：检查发送结果
    // 注意：fdcanx_send_data通常没有返回值
    // 如果有返回值，可以检查并设置error_state
}
```

**为什么需要const_cast？**

```cpp
// BSP层函数签名（不应该修改data，但声明为非const）
void fdcanx_send_data(hcan_t* hcan, uint16_t id, uint8_t *data, uint8_t len);

// 我们的接口用const保证安全
void sendCANFrame(uint16_t id, const uint8_t* data, uint8_t len);

// 调用时需要cast（虽然不优雅，但无副作用）
fdcanx_send_data(config_.hcan, id, const_cast<uint8_t*>(data), len);
```

**更好的方案（如果可以修改BSP层）：**

```cpp
// 修改BSP层签名，添加const
void fdcanx_send_data(hcan_t* hcan, uint16_t id, const uint8_t *data, uint8_t len);

// 这样就不需要const_cast了
```

---

**3.8-3.9节总结：**

✅ 你现在已经实现了：
- uintToFloat逆映射算法
- 反馈帧的位解包技巧
- onCANReceive完整实现
- 所有辅助函数的详细实现

至此，DMMotor类的所有方法都已实现！

---

**第3章总结：**

🎉 恭喜！你现在已经完整实现了DMMotor类：

| 方法 | 功能 | 复杂度 |
|-----|------|--------|
| 构造函数 | 初始化对象 | ⭐⭐ |
| enable/disable | 使能/失能电机 | ⭐ |
| setMIT | MIT模式控制 | ⭐⭐⭐⭐⭐ |
| setPosition | 位置模式控制 | ⭐⭐ |
| setSpeed | 速度模式控制 | ⭐ |
| setHybrid | 混合模式控制 | ⭐⭐⭐ |
| onCANReceive | 反馈数据解析 | ⭐⭐⭐⭐ |
| floatToUint | 浮点转整数 | ⭐⭐⭐ |
| uintToFloat | 整数转浮点 | ⭐⭐⭐ |
| sendCANFrame | CAN帧发送 | ⭐ |

**核心技能掌握清单：**
- ✅ 面向对象封装（private/public）
- ✅ 构造函数设计（成员初始化列表）
- ✅ 线性映射算法（floatToUint/uintToFloat）
- ✅ 位操作（移位、与、或）
- ✅ 位打包/解包技巧
- ✅ 指针和内存操作
- ✅ CAN协议封装

接下来，第4章将展示如何使用这个类。

---

# 第4章：实战示例

现在你已经掌握了DMMotor类的实现，本章将通过完整的示例展示如何在实际项目中使用。

## 4.1 单电机控制示例

### 4.1.1 电机配置与创建

**步骤1：包含头文件**

```cpp
#include "dm_motor.hpp"
#include "main.h"
#include "bsp_system.h"
```

**步骤2：配置电机参数**

```cpp
// 全局对象（或在类的成员中定义）
DMMotor motor1({
    .motor_id = 0x01,        // 电机CAN ID
    .hcan = &hfdcan1,        // 使用FDCAN1
    .p_max = 12.5f,          // DM4310参数
    .v_max = 30.0f,
    .t_max = 10.0f
});
```

**或者分步配置：**

```cpp
DMMotor::Config cfg;
cfg.motor_id = 0x01;
cfg.hcan = &hfdcan1;
cfg.p_max = 12.5f;
cfg.v_max = 30.0f;
cfg.t_max = 10.0f;

DMMotor motor1(cfg);
```

---

### 4.1.2 初始化流程

**main函数中的初始化：**

```cpp
int main(void) {
    // HAL库初始化
    HAL_Init();
    SystemClock_Config();

    // 外设初始化
    MX_GPIO_Init();
    MX_UART7_Init();
    MX_FDCAN1_Init();

    HAL_Delay(100);  // 等待硬件稳定

    // 配置FDCAN波特率
    bsp_fdcan_set_baud(&hfdcan1, CAN_CLASS, CAN_BR_1M);

    // 启动FDCAN接收中断
    HAL_FDCAN_ActivateNotification(&hfdcan1,
                                     FDCAN_IT_RX_FIFO0_NEW_MESSAGE, 0);

    // 使能电机
    motor1.enable();
    HAL_Delay(100);  // 等待电机响应

    // 主循环
    while (1) {
        // 控制逻辑
        motor1.setSpeed(5.0f);

        HAL_Delay(10);  // 10ms控制周期
    }
}
```

---

### 4.1.3 控制循环

**示例：速度控制**

```cpp
void motor_control_task() {
    static uint32_t last_time = 0;
    uint32_t current_time = HAL_GetTick();

    // 10ms控制周期
    if (current_time - last_time >= 10) {
        last_time = current_time;

        // 读取反馈
        const DMMotor::Feedback& fb = motor1.getFeedback();

        // 简单的速度控制
        float target_speed = 5.0f;  // 目标5 rad/s
        motor1.setSpeed(target_speed);

        // 打印反馈（每100ms打印一次）
        static uint32_t print_counter = 0;
        if (++print_counter >= 10) {
            print_counter = 0;
            printf("Speed: %.2f rad/s\n", fb.velocity);
        }
    }
}
```

---

### 4.1.4 CAN接收回调

**FDCAN中断回调：**

```cpp
// 在main.cpp或motor_task.cpp中
void HAL_FDCAN_RxFifo0Callback(FDCAN_HandleTypeDef *hfdcan, uint32_t RxFifo0ITs) {
    if ((RxFifo0ITs & FDCAN_IT_RX_FIFO0_NEW_MESSAGE) != 0) {
        FDCAN_RxHeaderTypeDef RxHeader;
        uint8_t RxData[8];

        // 接收数据
        HAL_FDCAN_GetRxMessage(hfdcan, FDCAN_RX_FIFO0, &RxHeader, RxData);

        // 分发给电机对象
        uint16_t rx_id = RxHeader.Identifier;

        if (rx_id == 0x00) {  // motor1的反馈ID
            motor1.onCANReceive(RxData, RxHeader.DataLength);
        }
    }
}
```

---

### 4.1.5 完整代码

**single_motor_example.cpp：**

```cpp
#include "dm_motor.hpp"
#include "main.h"
#include "bsp_system.h"

// ========== 全局对象 ==========
DMMotor motor1({
    .motor_id = 0x01,
    .hcan = &hfdcan1,
    .p_max = 12.5f,
    .v_max = 30.0f,
    .t_max = 10.0f
});

// ========== CAN中断回调 ==========
extern "C" void HAL_FDCAN_RxFifo0Callback(FDCAN_HandleTypeDef *hfdcan,
                                           uint32_t RxFifo0ITs) {
    if ((RxFifo0ITs & FDCAN_IT_RX_FIFO0_NEW_MESSAGE) != 0) {
        FDCAN_RxHeaderTypeDef RxHeader;
        uint8_t RxData[8];
        HAL_FDCAN_GetRxMessage(hfdcan, FDCAN_RX_FIFO0, &RxHeader, RxData);

        if (RxHeader.Identifier == 0x00) {
            motor1.onCANReceive(RxData, RxHeader.DataLength);
        }
    }
}

// ========== 主函数 ==========
int main(void) {
    // 初始化
    HAL_Init();
    SystemClock_Config();
    MX_GPIO_Init();
    MX_UART7_Init();
    MX_FDCAN1_Init();

    HAL_Delay(100);

    // 配置CAN
    bsp_fdcan_set_baud(&hfdcan1, CAN_CLASS, CAN_BR_1M);
    HAL_FDCAN_ActivateNotification(&hfdcan1, FDCAN_IT_RX_FIFO0_NEW_MESSAGE, 0);

    // 使能电机
    motor1.enable();
    HAL_Delay(100);

    printf("Motor initialized\n");

    // 主循环
    uint32_t last_time = 0;
    while (1) {
        uint32_t current_time = HAL_GetTick();

        if (current_time - last_time >= 10) {  // 10ms周期
            last_time = current_time;

            // 速度控制
            motor1.setSpeed(5.0f);

            // 读取反馈
            const DMMotor::Feedback& fb = motor1.getFeedback();

            // 每秒打印一次
            static uint32_t print_timer = 0;
            if (current_time - print_timer >= 1000) {
                print_timer = current_time;
                printf("Vel: %.2f, Pos: %.2f, Temp: %.1f\n",
                       fb.velocity, fb.position, fb.temperature_mos);
            }
        }
    }
}
```

---

## 4.2 多电机控制示例

### 4.2.1 配置多个电机实例

```cpp
// 3个电机，不同ID，不同CAN总线
DMMotor motor_left_wheel({
    .motor_id = 0x01,
    .hcan = &hfdcan1,  // CAN1
    .p_max = 12.5f,
    .v_max = 30.0f,
    .t_max = 10.0f
});

DMMotor motor_right_wheel({
    .motor_id = 0x02,
    .hcan = &hfdcan1,  // CAN1
    .p_max = 12.5f,
    .v_max = 30.0f,
    .t_max = 10.0f
});

DMMotor motor_gimbal_yaw({
    .motor_id = 0x01,
    .hcan = &hfdcan2,  // CAN2（不同总线，可以重复ID）
    .p_max = 12.5f,
    .v_max = 30.0f,
    .t_max = 10.0f
});
```

---

### 4.2.2 CAN ID管理

**方案1：使用数组管理（如果ID连续）**

```cpp
DMMotor* motors[3] = {
    &motor_left_wheel,
    &motor_right_wheel,
    &motor_gimbal_yaw
};

// CAN回调中循环查找
void HAL_FDCAN_RxFifo0Callback(...) {
    // ... 接收数据

    for (int i = 0; i < 3; i++) {
        // 需要添加getId()方法到DMMotor类
        if (rx_id == motors[i]->getID()) {
            motors[i]->onCANReceive(RxData, len);
            break;
        }
    }
}
```

**方案2：显式判断（推荐）**

```cpp
void HAL_FDCAN_RxFifo0Callback(...) {
    // ... 接收数据

    if (hfdcan == &hfdcan1) {  // CAN1
        if (rx_id == 0x00) motor_left_wheel.onCANReceive(RxData, len);
        else if (rx_id == 0x01) motor_right_wheel.onCANReceive(RxData, len);
    } else if (hfdcan == &hfdcan2) {  // CAN2
        if (rx_id == 0x00) motor_gimbal_yaw.onCANReceive(RxData, len);
    }
}
```

---

### 4.2.3 时序协调策略

**问题：多电机同时发送会导致CAN总线拥塞**

**解决方案：错开发送时序**

```cpp
void motor_control_task() {
    static uint32_t last_time = 0;
    uint32_t current_time = HAL_GetTick();

    if (current_time - last_time >= 5) {  // 5ms周期
        last_time = current_time;

        static uint8_t motor_index = 0;

        // 轮流发送控制帧
        switch (motor_index) {
            case 0:
                motor_left_wheel.setSpeed(5.0f);
                break;
            case 1:
                motor_right_wheel.setSpeed(5.0f);
                break;
            case 2:
                motor_gimbal_yaw.setPosition(0.0f, 10.0f);
                break;
        }

        motor_index = (motor_index + 1) % 3;
    }
}
```

**带宽计算：**
- 1个CAN帧（8字节）：约125μs（1Mbps下）
- 3个电机，5ms周期：每个电机约1.67ms发送一次
- 总带宽占用：(125μs / 1670μs) × 3 ≈ 22%（安全）

---

### 4.2.4 完整代码

**multi_motor_example.cpp：**

```cpp
#include "dm_motor.hpp"
#include "main.h"

// 定义3个电机
DMMotor motor1({.motor_id = 0x01, .hcan = &hfdcan1,
                .p_max = 12.5f, .v_max = 30.0f, .t_max = 10.0f});

DMMotor motor2({.motor_id = 0x02, .hcan = &hfdcan1,
                .p_max = 12.5f, .v_max = 30.0f, .t_max = 10.0f});

DMMotor motor3({.motor_id = 0x03, .hcan = &hfdcan1,
                .p_max = 12.5f, .v_max = 30.0f, .t_max = 10.0f});

// CAN回调
extern "C" void HAL_FDCAN_RxFifo0Callback(FDCAN_HandleTypeDef *hfdcan,
                                           uint32_t RxFifo0ITs) {
    if ((RxFifo0ITs & FDCAN_IT_RX_FIFO0_NEW_MESSAGE) != 0) {
        FDCAN_RxHeaderTypeDef RxHeader;
        uint8_t RxData[8];
        HAL_FDCAN_GetRxMessage(hfdcan, FDCAN_RX_FIFO0, &RxHeader, RxData);

        uint16_t rx_id = RxHeader.Identifier;
        if (rx_id == 0x00) motor1.onCANReceive(RxData, RxHeader.DataLength);
        else if (rx_id == 0x01) motor2.onCANReceive(RxData, RxHeader.DataLength);
        else if (rx_id == 0x02) motor3.onCANReceive(RxData, RxHeader.DataLength);
    }
}

int main(void) {
    // 初始化
    HAL_Init();
    SystemClock_Config();
    MX_FDCAN1_Init();
    bsp_fdcan_set_baud(&hfdcan1, CAN_CLASS, CAN_BR_1M);
    HAL_FDCAN_ActivateNotification(&hfdcan1, FDCAN_IT_RX_FIFO0_NEW_MESSAGE, 0);

    // 使能所有电机
    motor1.enable();
    motor2.enable();
    motor3.enable();
    HAL_Delay(100);

    // 主循环
    uint32_t last_time = 0;
    uint8_t motor_index = 0;

    while (1) {
        uint32_t current_time = HAL_GetTick();

        if (current_time - last_time >= 5) {
            last_time = current_time;

            // 轮流控制电机
            switch (motor_index) {
                case 0: motor1.setSpeed(5.0f); break;
                case 1: motor2.setSpeed(5.0f); break;
                case 2: motor3.setSpeed(5.0f); break;
            }

            motor_index = (motor_index + 1) % 3;
        }
    }
}
```

---

## 4.3 CAN接收回调集成

### 完整的CAN回调处理

```cpp
extern "C" void HAL_FDCAN_RxFifo0Callback(FDCAN_HandleTypeDef *hfdcan,
                                           uint32_t RxFifo0ITs) {
    if ((RxFifo0ITs & FDCAN_IT_RX_FIFO0_NEW_MESSAGE) != 0) {
        FDCAN_RxHeaderTypeDef RxHeader;
        uint8_t RxData[8];

        // 接收CAN数据
        if (HAL_FDCAN_GetRxMessage(hfdcan, FDCAN_RX_FIFO0,
                                     &RxHeader, RxData) == HAL_OK) {
            uint16_t rx_id = RxHeader.Identifier;
            uint8_t rx_len = RxHeader.DataLength >> 16;  // 转换为字节数

            // 分发给不同总线的电机
            if (hfdcan == &hfdcan1) {
                // CAN1总线的电机
                if (rx_id == 0x00) motor1.onCANReceive(RxData, rx_len);
                else if (rx_id == 0x01) motor2.onCANReceive(RxData, rx_len);
            } else if (hfdcan == &hfdcan2) {
                // CAN2总线的电机
                if (rx_id == 0x00) motor3.onCANReceive(RxData, rx_len);
            }
        }
    }
}
```

---

## 4.4 完整的motor_task改造

将现有的C代码motor_task改造为使用DMMotor类：

**改造前（C代码）：**

```c
void motor_task_proc(void) {
    motor[Motor1].ctrl.vel_set = 5.0f;
    psi_ctrl(&hfdcan1, motor[Motor1].id,
             motor[Motor1].ctrl.pos_set,
             motor[Motor1].ctrl.vel_set,
             motor[Motor1].ctrl.cur_set);
}
```

**改造后（C++代码）：**

```cpp
void motor_task_proc(void) {
    motor1.setHybrid(target_pos, 5.0f, 0.02f);
}
```

**完整示例：**

```cpp
// motor_task.cpp
#include "motor_task.h"
#include "dm_motor.hpp"

// 全局电机对象
extern DMMotor motor1;

// 初始化函数
void motor_task_init() {
    motor1.enable();
}

// 任务主函数（5ms调用一次）
void motor_task_proc() {
    // 读取反馈
    const DMMotor::Feedback& fb = motor1.getFeedback();

    // 控制逻辑
    float target_speed = 5.0f;
    motor1.setSpeed(target_speed);

    // 温度保护
    if (fb.temperature_mos > 80.0f) {
        motor1.disable();
    }
}
```

---

**第4章总结：**

✅ 你现在已经掌握了：
- 单电机的完整使用流程
- 多电机的管理和ID分发
- CAN接收回调的正确写法
- 时序协调策略
- 从C代码到C++的改造方法

接下来，第5-6章将讲解性能优化和调试技巧。

---

# 第5章：性能优化与最佳实践

在嵌入式系统中，性能优化和资源管理至关重要。本章将详细分析DMMotor类的内存占用、CAN带宽优化策略以及代码质量最佳实践。

## 5.1 内存分析

### 5.1.1 DMMotor对象大小估算

**Config结构体：**
```cpp
struct Config {
    uint16_t motor_id;  // 2字节
    hcan_t* hcan;       // 4字节（32位指针）
    float p_max;        // 4字节
    float v_max;        // 4字节
    float t_max;        // 4字节
};
// 总计：18字节（考虑对齐，可能为20字节）
```

**Feedback结构体：**
```cpp
struct Feedback {
    float position;           // 4字节
    float velocity;           // 4字节
    float torque;             // 4字节
    float temperature_mos;    // 4字节
    float temperature_coil;   // 4字节
    int error_state;          // 4字节
};
// 总计：24字节
```

**DMMotor对象总大小：**
```
Config:    20字节
Feedback:  24字节
虚函数表:   0字节（无虚函数）
对齐填充:   0-4字节
-------------------
总计：     约44-48字节
```

**对比C语言实现：**
```c
// motor_t结构体（现有C实现）
typedef struct {
    uint16_t id;              // 2字节
    uint16_t mst_id;          // 2字节
    motor_fbpara_t para;      // 约48字节
    motor_ctrl_t ctrl;        // 约28字节
    esc_inf_t tmp;            // 约180字节（45个寄存器）
} motor_t;
// 总计：约260字节

motor_t motor[6];  // 全局数组：260 × 6 = 1560字节
```

**OOP实现的内存优势：**
- ✅ 单个电机对象：48字节 vs 260字节（节省81%）
- ✅ 按需创建：只创建需要的电机数量
- ✅ 移除冗余：不需要的45个寄存器参数不占用内存

---

### 5.1.2 栈对象 vs 全局对象

**栈对象（局部变量）：**
```cpp
void some_function() {
    DMMotor motor1(config);  // 栈上分配
    motor1.setSpeed(5.0f);
}  // 函数结束时自动销毁
```

**优点：**
- ✅ 自动管理生命周期
- ✅ 作用域明确

**缺点：**
- ❌ 无法在函数外访问
- ❌ 递归或深度嵌套时可能栈溢出

---

**全局对象：**
```cpp
// 在文件顶层定义
DMMotor motor1(config1);
DMMotor motor2(config2);

void motor_task_proc() {
    motor1.setSpeed(5.0f);  // 全局可访问
}
```

**优点：**
- ✅ 程序整个生命周期都存在
- ✅ 多个函数可访问
- ✅ 适合任务调度器架构

**缺点：**
- ❌ 占用全局命名空间
- ❌ 初始化顺序可能有问题

---

**推荐方案：全局对象**

嵌入式任务调度器场景下，电机对象应该是全局的：

```cpp
// main.cpp或motor_task.cpp中
DMMotor motor_left_wheel(config1);
DMMotor motor_right_wheel(config2);
DMMotor motor_gimbal_yaw(config3);

// 在任务函数中使用
void motor_task_proc() {
    motor_left_wheel.setSpeed(left_speed);
    motor_right_wheel.setSpeed(right_speed);
}
```

**初始化顺序问题解决：**

如果config依赖硬件初始化（如hfdcan1），可以延迟构造：

```cpp
// 方案1：使用指针（不推荐，需要动态分配）
DMMotor* motor1 = nullptr;

int main() {
    HAL_Init();
    MX_FDCAN1_Init();

    motor1 = new DMMotor(config);  // ❌ 避免动态分配
}
```

```cpp
// 方案2：全局配置 + 栈对象
DMMotor::Config global_config1;

void init_motor_configs() {
    global_config1.motor_id = 0x01;
    global_config1.hcan = &hfdcan1;  // 硬件初始化后才有效
    // ...
}

DMMotor motor1(global_config1);  // ✅ 推荐
```

---

### 5.1.3 避免动态内存分配

**为什么嵌入式避免new/delete？**

1. **内存碎片**：频繁分配释放导致内存碎片
2. **不确定性**：分配失败时难以处理
3. **效率低**：malloc/free开销较大
4. **调试困难**：内存泄漏难以追踪

**正确做法：**

```cpp
// ✅ 静态分配（编译时确定大小）
DMMotor motor1(config1);
DMMotor motor2(config2);
DMMotor motor3(config3);

// ✅ 数组分配（如果数量固定）
DMMotor motors[3] = {
    DMMotor(config1),
    DMMotor(config2),
    DMMotor(config3)
};
```

**避免的做法：**

```cpp
// ❌ 动态分配
DMMotor* motor1 = new DMMotor(config1);
delete motor1;  // 容易忘记释放

// ❌ 向量容器
std::vector<DMMotor> motors;  // 内部使用动态内存
motors.push_back(motor1);
```

---

## 5.2 CAN带宽优化

### 5.2.1 带宽计算

**CAN帧结构（标准帧）：**
```
┌──────────────────────────────────────────────────┐
│ SOF(1) + ID(11) + RTR(1) + Control(6) + Data(0-64)│
│ + CRC(15) + ACK(2) + EOF(7) + IFS(3)             │
└──────────────────────────────────────────────────┘
```

**8字节数据帧总位数：**
```
1（起始）+ 11（ID）+ 6（控制）+ 64（数据）+ 15（CRC）+ 2（应答）+ 7（结束）+ 3（间隔）
= 109 位（理论值）
```

实际上，由于位填充（bit stuffing），实际位数约为：**130-140位**

**1Mbps带宽下单帧时间：**
```
130位 / 1,000,000 bps ≈ 130 μs
```

**多电机带宽占用计算：**

假设3个电机，控制频率200Hz（每5ms发送一次）：

```
每秒发送帧数 = 3电机 × 200Hz = 600帧/秒
总带宽 = 600帧 × 130位 = 78,000 bps = 78 kbps
带宽占用率 = 78 kbps / 1000 kbps = 7.8%
```

**安全阈值：**
- ✅ < 30%：安全
- ⚠️ 30%-60%：注意
- ❌ > 60%：危险（延迟增加，丢帧风险）

---

### 5.2.2 发送频率控制

**问题：高频控制导致总线拥塞**

```cpp
// ❌ 错误示例：主循环无节制发送
while (1) {
    motor1.setSpeed(5.0f);  // 每次循环都发送
    motor2.setSpeed(5.0f);
    motor3.setSpeed(5.0f);
    // 主循环可能几千Hz，CAN总线瞬间饱和！
}
```

**解决方案1：定时器控制**

```cpp
void motor_task_proc() {
    static uint32_t last_time = 0;
    uint32_t current_time = HAL_GetTick();

    if (current_time - last_time >= 5) {  // 5ms = 200Hz
        last_time = current_time;

        motor1.setSpeed(5.0f);
        motor2.setSpeed(5.0f);
        motor3.setSpeed(5.0f);
    }
}
```

**解决方案2：使用Simple OS调度器**

```cpp
#include "task/simple_os/scheduler.h"

Scheduler os;

void motor_task_proc() {
    motor1.setSpeed(5.0f);
    motor2.setSpeed(5.0f);
    motor3.setSpeed(5.0f);
}

int main() {
    // 初始化
    os.init();

    // 添加任务，5ms周期
    os.addTask(motor_task_proc, 5, 1);

    while (1) {
        os.run();  // 调度器自动控制频率
    }
}
```

---

### 5.2.3 多电机时序错开

**问题：同时发送导致总线争用**

```cpp
// ❌ 3个电机同时发送
void motor_task_proc() {
    motor1.setSpeed(5.0f);  // 时刻t
    motor2.setSpeed(5.0f);  // 时刻t（争用）
    motor3.setSpeed(5.0f);  // 时刻t（争用）
}
```

CAN总线的仲裁机制会解决冲突，但会增加延迟。

**解决方案：错开发送时序**

```cpp
void motor_task_proc() {
    static uint32_t last_time = 0;
    static uint8_t motor_index = 0;
    uint32_t current_time = HAL_GetTick();

    // 总周期5ms，每个电机错开1.67ms
    if (current_time - last_time >= 2) {  // 2ms轮询一次
        last_time = current_time;

        switch (motor_index) {
            case 0:
                motor1.setSpeed(5.0f);
                break;
            case 1:
                motor2.setSpeed(5.0f);
                break;
            case 2:
                motor3.setSpeed(5.0f);
                break;
        }

        motor_index = (motor_index + 1) % 3;
    }
}
```

**时序图：**
```
时间轴（ms）：  0     2     4     6     8    10    12
               |     |     |     |     |     |     |
motor1:        TX-----------------TX-----------------
motor2:              TX-----------------TX----------
motor3:                    TX-----------------TX----
```

**优势：**
- ✅ 总线利用率平滑
- ✅ 避免瞬时拥塞
- ✅ 每个电机仍保持高频更新

---

## 5.3 关键函数内联

**内联函数的作用：**
- 减少函数调用开销（压栈、跳转、返回）
- 编译器可以更好地优化

**适合内联的函数：**
1. 频繁调用的小函数
2. 简单的计算函数
3. getter/setter

**不适合内联的函数：**
1. 复杂逻辑的函数（代码膨胀）
2. 递归函数
3. 虚函数

---

**内联示例：**

```cpp
// dm_motor.hpp
class DMMotor {
private:
    // 声明为内联
    inline uint16_t floatToUint(float x, float x_min, float x_max, uint8_t bits);
    inline float uintToFloat(uint16_t x_int, float x_min, float x_max, uint8_t bits);

public:
    // getter内联
    inline const Feedback& getFeedback() const {
        return feedback_;
    }
};

// 实现也可以直接放在头文件中
inline uint16_t DMMotor::floatToUint(float x, float x_min, float x_max, uint8_t bits) {
    if (x_max <= x_min) return 0;
    if (x < x_min) x = x_min;
    if (x > x_max) x = x_max;

    float span = x_max - x_min;
    float ratio = (x - x_min) / span;
    uint16_t max_val = (1 << bits) - 1;
    return (uint16_t)(ratio * max_val);
}
```

**性能提升：**

假设setMIT函数调用floatToUint 5次：
- 无内联：5次函数调用 ≈ 50-100个时钟周期开销
- 内联后：0次函数调用，代码直接嵌入 ≈ 0开销

**权衡：**
- ✅ 速度提升：减少调用开销
- ❌ 代码膨胀：每次调用都复制一份代码

对于嵌入式系统，通常优先考虑速度，只要代码量增加在可接受范围内。

---

## 5.4 代码可读性最佳实践

### 5.4.1 命名规范

**变量命名：**
```cpp
// ✅ 好的命名
float target_speed;        // 目标速度（snake_case）
float currentPosition;     // 当前位置（camelCase）
const float MAX_TORQUE = 10.0f;  // 常量（UPPER_CASE）

// ❌ 不好的命名
float ts;       // 太简短，含义不明
float xPos123;  // 含义不清
float a, b, c;  // 无意义
```

**函数命名：**
```cpp
// ✅ 动词开头，清晰表达意图
void setSpeed(float vel);
void enable();
const Feedback& getFeedback() const;

// ❌ 不好的命名
void speed(float vel);     // 不清楚是set还是get
void motor();              // 太模糊
```

**类命名：**
```cpp
// ✅ 名词，首字母大写
class DMMotor { };
class PIDController { };

// ❌ 不好的命名
class motor { };           // 首字母应大写
class DoSomething { };     // 类名应该是名词
```

---

### 5.4.2 注释规范

**Doxygen风格注释：**

```cpp
/**
 * @brief 设置电机速度（速度模式）
 *
 * @param vel 目标速度（rad/s），范围 [-VMAX, VMAX]
 *
 * @note 参数会自动裁剪到有效范围内
 * @warning 必须先调用enable()使能电机
 *
 * @code
 * motor1.enable();
 * motor1.setSpeed(5.0f);  // 设置5 rad/s
 * @endcode
 */
void setSpeed(float vel);
```

**关键算法注释：**

```cpp
uint16_t DMMotor::floatToUint(float x, float x_min, float x_max, uint8_t bits) {
    // 线性映射算法：将浮点数映射到定点整数
    // 公式：result = (x - x_min) / (x_max - x_min) * (2^bits - 1)

    // 边界检查
    if (x_max <= x_min) return 0;  // 防止除零
    if (x < x_min) x = x_min;      // 下限裁剪
    if (x > x_max) x = x_max;      // 上限裁剪

    // 归一化到[0, 1]
    float span = x_max - x_min;
    float ratio = (x - x_min) / span;

    // 映射到整数范围[0, 2^bits-1]
    uint16_t max_val = (1 << bits) - 1;
    return (uint16_t)(ratio * max_val);
}
```

**TODO注释：**

```cpp
void DMMotor::setMIT(...) {
    // TODO: 添加参数校验日志
    // TODO: 考虑添加发送失败重试机制

    // ... 实现代码
}
```

---

**第5章总结：**

✅ 你现在已经掌握了：
- DMMotor对象内存占用分析（约48字节）
- 栈对象vs全局对象的选择策略
- CAN带宽计算和优化方法
- 多电机时序错开策略
- 关键函数内联技巧
- 代码命名和注释规范

接下来，第6章将讲解调试技巧和常见问题排查。

---

# 第6章：调试与常见问题

本章将介绍电机控制系统中最常见的问题及其排查方法。掌握这些调试技巧能够大大提高开发效率。

## 6.1 电机无响应排查

### 问题现象

电机完全不动，没有任何反应。

### 排查步骤

**步骤1：检查硬件连接**

```cpp
// 打印诊断信息
void diagnose_motor_connection() {
    uart_log.printf("=== Motor Diagnostics ===\r\n");
    uart_log.printf("CAN Handle: 0x%08X\r\n", (uint32_t)config_.hcan);
    uart_log.printf("Motor ID: 0x%02X\r\n", config_.motor_id);
}
```

检查清单：
- ✅ CAN总线终端电阻是否正确（120Ω）
- ✅ CAN_H和CAN_L是否接反
- ✅ 电机供电是否正常（24V/48V）
- ✅ 电机ID拨码开关是否设置正确

---

**步骤2：检查是否使能**

```cpp
// 添加使能状态标志
class DMMotor {
private:
    bool is_enabled_;  // 添加使能标志

public:
    void enable() {
        uint8_t data[8] = {0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFC};
        sendCANFrame(0xFFFF, data, 8);
        is_enabled_ = true;
        uart_log.printf("Motor 0x%02X enabled\r\n", config_.motor_id);
    }

    bool isEnabled() const { return is_enabled_; }
};

// 使用前检查
if (!motor1.isEnabled()) {
    uart_log.printf("ERROR: Motor not enabled!\r\n");
    motor1.enable();
}
```

---

**步骤3：检查CAN总线状态**

```cpp
// 检查CAN总线错误
void check_can_status() {
    if (hfdcan1.Instance->PSR & FDCAN_PSR_BO) {
        uart_log.printf("ERROR: CAN bus off!\r\n");
        // 尝试重新初始化
        HAL_FDCAN_Stop(&hfdcan1);
        HAL_FDCAN_Start(&hfdcan1);
    }

    uint32_t error_count = (hfdcan1.Instance->ECR >> 8) & 0xFF;
    uart_log.printf("CAN TX Error Count: %lu\r\n", error_count);
}
```

---

**步骤4：验证CAN帧发送**

```cpp
void DMMotor::sendCANFrame(uint16_t id, const uint8_t* data, uint8_t len) {
    // 添加发送日志
    uart_log.printf("TX CAN ID=0x%03X Data=", id);
    for (uint8_t i = 0; i < len; i++) {
        uart_log.printf("%02X ", data[i]);
    }
    uart_log.printf("\r\n");

    fdcanx_send_data(config_.hcan, id, const_cast<uint8_t*>(data), len);
}
```

---

**步骤5：检查反馈帧接收**

```cpp
void HAL_FDCAN_RxFifo0Callback(FDCAN_HandleTypeDef *hfdcan, uint32_t RxFifo0ITs) {
    if ((RxFifo0ITs & FDCAN_IT_RX_FIFO0_NEW_MESSAGE) != 0) {
        FDCAN_RxHeaderTypeDef RxHeader;
        uint8_t RxData[8];
        HAL_FDCAN_GetRxMessage(hfdcan, FDCAN_RX_FIFO0, &RxHeader, RxData);

        // 添加接收日志
        uart_log.printf("RX CAN ID=0x%03X Data=", RxHeader.Identifier);
        for (uint8_t i = 0; i < 8; i++) {
            uart_log.printf("%02X ", RxData[i]);
        }
        uart_log.printf("\r\n");

        // 分发给电机
        if (RxHeader.Identifier == 0x00) {
            motor1.onCANReceive(RxData, 8);
        }
    }
}
```

---

**常见原因总结：**

| 原因 | 现象 | 解决方法 |
|-----|------|---------|
| 未调用enable() | 电机不响应 | 初始化后调用motor.enable() |
| CAN ID不匹配 | 收不到反馈 | 检查电机拨码和代码中的ID |
| CAN总线错误 | 发送失败 | 检查终端电阻、波特率配置 |
| 电机未上电 | 完全无反应 | 检查电源供应 |
| 反馈帧过滤错误 | 只能发送不能接收 | 检查CAN过滤器配置 |

---

## 6.2 CAN通信错误处理

### 问题1：CAN发送失败

**症状：**`fdcanx_send_data`返回错误或卡死

**原因分析：**
- CAN总线离线（Bus Off）
- 发送邮箱已满
- 没有其他节点应答

**解决方案：**

```cpp
void DMMotor::sendCANFrame(uint16_t id, const uint8_t* data, uint8_t len) {
    // 检查CAN状态
    if (config_.hcan->Instance->PSR & FDCAN_PSR_BO) {
        feedback_.error_state = -10;  // CAN总线离线
        uart_log.printf("ERROR: CAN Bus Off\r\n");
        return;
    }

    // 检查发送邮箱
    uint32_t free_level = HAL_FDCAN_GetTxFifoFreeLevel(config_.hcan);
    if (free_level == 0) {
        feedback_.error_state = -11;  // 发送邮箱满
        uart_log.printf("WARN: TX FIFO Full\r\n");
        return;
    }

    // 发送CAN帧
    fdcanx_send_data(config_.hcan, id, const_cast<uint8_t*>(data), len);
}
```

---

### 问题2：收不到反馈帧

**症状：**发送控制帧后，`onCANReceive`从未被调用

**排查清单：**

1. **检查CAN过滤器配置：**

```cpp
// 确保过滤器允许接收电机反馈ID
void setup_can_filter() {
    FDCAN_FilterTypeDef sFilterConfig;

    sFilterConfig.IdType = FDCAN_STANDARD_ID;
    sFilterConfig.FilterIndex = 0;
    sFilterConfig.FilterType = FDCAN_FILTER_MASK;
    sFilterConfig.FilterConfig = FDCAN_FILTER_TO_RXFIFO0;
    sFilterConfig.FilterID1 = 0x000;      // 接收ID 0x00
    sFilterConfig.FilterID2 = 0x7FF;      // 掩码：接收所有ID

    if (HAL_FDCAN_ConfigFilter(&hfdcan1, &sFilterConfig) != HAL_OK) {
        Error_Handler();
    }
}
```

2. **检查中断是否启用：**

```cpp
// 启动CAN接收中断
HAL_FDCAN_ActivateNotification(&hfdcan1,
                                FDCAN_IT_RX_FIFO0_NEW_MESSAGE, 0);
```

3. **检查反馈ID是否正确：**

电机返回的反馈帧ID是电机基础ID（而非控制帧ID）：
- 控制帧ID：`motor_id + mode_offset`（如0x101）
- 反馈帧ID：`motor_id`（如0x01）

---

### 问题3：反馈数据异常

**症状：**反馈的位置、速度、扭矩值明显错误

**原因1：范围参数配置错误**

```cpp
// ❌ 错误配置
DMMotor::Config cfg;
cfg.p_max = 1.0f;   // 太小！DM4310应该是12.5
cfg.v_max = 1.0f;   // 太小！DM4310应该是30
cfg.t_max = 1.0f;   // 太小！DM4310应该是10

// ✅ 正确配置（查阅电机手册）
cfg.p_max = 12.5f;
cfg.v_max = 30.0f;
cfg.t_max = 10.0f;
```

**验证方法：**

```cpp
// 添加范围校验
void DMMotor::onCANReceive(const uint8_t* data, uint8_t len) {
    // ... 解析数据

    // 校验反馈值是否在合理范围内
    if (fabs(feedback_.position) > config_.p_max * 1.5f) {
        uart_log.printf("WARN: Position out of range: %.2f\r\n",
                       feedback_.position);
    }

    if (fabs(feedback_.velocity) > config_.v_max * 1.2f) {
        uart_log.printf("WARN: Velocity out of range: %.2f\r\n",
                       feedback_.velocity);
    }
}
```

---

**原因2：位解包错误**

检查位解包逻辑是否正确：

```cpp
// 正确的位解包
uint16_t pos_int = (data[0] << 8) | data[1];
uint16_t vel_int = (data[2] << 4) | (data[3] >> 4);
uint16_t tor_int = ((data[3] & 0xF) << 8) | data[4];

// 添加调试输出
uart_log.printf("Raw: pos=%u vel=%u tor=%u\r\n",
               pos_int, vel_int, tor_int);
uart_log.printf("Converted: pos=%.2f vel=%.2f tor=%.2f\r\n",
               feedback_.position, feedback_.velocity, feedback_.torque);
```

---

## 6.3 数据异常分析

### 问题1：浮点数精度丢失

**现象：**设置速度5.0 rad/s，反馈显示4.98 rad/s

**原因：**float_to_uint和uint_to_float转换存在精度损失

**分析：**

```cpp
// 12位速度，范围[-30, 30]
// 离散值数量：2^12 = 4096
// 精度：60 / 4096 ≈ 0.0146 rad/s

// 因此 5.0 ± 0.015 都是正常的
```

**解决方案：**

```cpp
// 添加容差判断
const float VELOCITY_TOLERANCE = 0.02f;  // 允许误差±0.02 rad/s

if (fabs(feedback_.velocity - target_vel) < VELOCITY_TOLERANCE) {
    // 认为已到达目标速度
}
```

---

### 问题2：参数超出范围被裁剪

**现象：**设置速度35 rad/s，电机实际运行30 rad/s

**原因：**setSpeed内部自动裁剪到VMAX

```cpp
void DMMotor::setSpeed(float vel) {
    // 自动裁剪
    vel = clamp(vel, -config_.v_max, config_.v_max);

    // ... 发送
}
```

**建议：**

```cpp
// 方案1：添加警告日志
void DMMotor::setSpeed(float vel) {
    if (fabs(vel) > config_.v_max) {
        uart_log.printf("WARN: Speed %.2f exceeds VMAX %.2f, clamped\r\n",
                       vel, config_.v_max);
    }

    vel = clamp(vel, -config_.v_max, config_.v_max);
    // ...
}

// 方案2：返回实际值
float DMMotor::setSpeed(float vel) {
    vel = clamp(vel, -config_.v_max, config_.v_max);
    // ... 发送
    return vel;  // 返回实际设置的值
}
```

---

### 问题3：温度异常

**现象：**温度显示0°C或255°C

**原因1：电机未返回温度数据**

某些电机固件版本可能不返回温度：

```cpp
void DMMotor::onCANReceive(const uint8_t* data, uint8_t len) {
    // ...

    // 温度为0xFF表示无效
    if (data[5] == 0xFF) {
        feedback_.temperature_mos = -1.0f;  // 标记为无效
    } else {
        feedback_.temperature_mos = (float)data[5];
    }
}
```

**原因2：电机过热保护**

```cpp
const float TEMP_WARNING = 70.0f;  // 警告温度
const float TEMP_CRITICAL = 85.0f; // 危险温度

void check_motor_temperature() {
    const DMMotor::Feedback& fb = motor1.getFeedback();

    if (fb.temperature_mos > TEMP_CRITICAL) {
        motor1.disable();  // 立即停机
        uart_log.printf("CRITICAL: Motor overheating! Temp=%.1f\r\n",
                       fb.temperature_mos);
    } else if (fb.temperature_mos > TEMP_WARNING) {
        uart_log.printf("WARNING: High temperature: %.1f\r\n",
                       fb.temperature_mos);
        // 降低功率
    }
}
```

---

## 6.4 多电机ID冲突问题

### 问题现象

两个电机ID相同，导致：
- 控制错乱
- 反馈数据混乱
- 一个电机响应两次命令

### 排查方法

**步骤1：列出所有电机ID**

```cpp
void list_all_motors() {
    uart_log.printf("=== Motor ID List ===\r\n");
    uart_log.printf("motor1: ID=0x%02X, CAN=%s\r\n",
                   motor1.getID(), motor1.getCANBus() == &hfdcan1 ? "CAN1" : "CAN2");
    uart_log.printf("motor2: ID=0x%02X, CAN=%s\r\n",
                   motor2.getID(), motor2.getCANBus() == &hfdcan1 ? "CAN1" : "CAN2");
    // ...
}

// 需要在DMMotor类中添加getter
class DMMotor {
public:
    uint16_t getID() const { return config_.motor_id; }
    hcan_t* getCANBus() const { return config_.hcan; }
};
```

**步骤2：检查硬件ID设置**

使用电机调试工具读取实际ID：

```cpp
// 发送读取ID命令（寄存器0x7005）
void read_motor_hardware_id(uint16_t motor_id) {
    uint8_t data[8] = {0};
    data[0] = 0x17;  // 读命令
    data[1] = motor_id;
    data[2] = 0x33;
    data[3] = 0x05;  // 寄存器ID（ESC_ID）
    data[4] = 0x70;

    sendCANFrame(0x7FF, data, 8);

    // 等待响应（在接收回调中解析）
}
```

---

### 解决方案

**方案1：修改硬件ID**

使用达妙调试工具修改电机ID拨码开关。

**方案2：使用不同CAN总线**

```cpp
// motor1和motor2在CAN1总线上，可以重复ID
DMMotor motor1_can1({.motor_id = 0x01, .hcan = &hfdcan1, ...});
DMMotor motor2_can1({.motor_id = 0x02, .hcan = &hfdcan1, ...});

// motor3在CAN2总线上，ID可以重复
DMMotor motor3_can2({.motor_id = 0x01, .hcan = &hfdcan2, ...});
```

**方案3：代码检查**

```cpp
// 初始化时检查ID冲突
std::vector<uint16_t> used_ids_can1;
std::vector<uint16_t> used_ids_can2;

void register_motor(DMMotor* motor) {
    uint16_t id = motor->getID();

    if (motor->getCANBus() == &hfdcan1) {
        if (std::find(used_ids_can1.begin(), used_ids_can1.end(), id)
            != used_ids_can1.end()) {
            uart_log.printf("ERROR: ID 0x%02X already used on CAN1!\r\n", id);
            Error_Handler();
        }
        used_ids_can1.push_back(id);
    }
    // ... 同理检查CAN2
}
```

---

**第6章总结：**

✅ 你现在已经掌握了：
- 电机无响应的系统排查方法（5步诊断法）
- CAN通信错误的处理策略
- 数据异常的原因分析和解决
- 多电机ID冲突的检测和避免

接下来，附录将提供完整的参考代码。

---

# 附录

## 附录A：完整代码参考

本附录提供DMMotor类的完整实现代码，供学习参考。**强烈建议你理解原理后自己实现，而非直接复制**。

### A.1 dm_motor.hpp

```cpp
/**
 * @file dm_motor.hpp
 * @brief DM电机面向对象驱动类头文件
 * @author Your Name
 * @date 2025-01-10
 */

#ifndef DM_MOTOR_HPP
#define DM_MOTOR_HPP

#ifdef __cplusplus
extern "C" {
#endif

#include <stdint.h>
#include "bsp/can/bsp_fdcan.h"

#ifdef __cplusplus
}

/**
 * @class DMMotor
 * @brief DM电机控制类
 *
 * 支持4种控制模式：
 * - MIT模式：位置+速度+扭矩综合控制
 * - 位置模式：位置伺服
 * - 速度模式：速度伺服
 * - 混合模式：位置+速度+电流综合控制
 */
class DMMotor {
public:
    /**
     * @struct Config
     * @brief 电机配置参数
     */
    struct Config {
        uint16_t motor_id;  ///< 电机CAN ID（0x00-0xFF）
        hcan_t* hcan;       ///< CAN总线句柄指针
        float p_max;        ///< 最大位置 (rad)
        float v_max;        ///< 最大速度 (rad/s)
        float t_max;        ///< 最大扭矩 (N·m)
    };

    /**
     * @struct Feedback
     * @brief 电机反馈数据
     */
    struct Feedback {
        float position;           ///< 当前位置 (rad)
        float velocity;           ///< 当前速度 (rad/s)
        float torque;             ///< 当前扭矩 (N·m)
        float temperature_mos;    ///< MOS管温度 (°C)
        float temperature_coil;   ///< 线圈温度 (°C)
        int error_state;          ///< 错误状态码
    };

    /**
     * @brief 构造函数
     * @param config 电机配置参数
     */
    explicit DMMotor(const Config& config);

    /**
     * @brief 使能电机
     * @note 必须在控制电机前调用
     */
    void enable();

    /**
     * @brief 失能电机
     * @note 电机进入自由停转状态
     */
    void disable();

    /**
     * @brief MIT模式控制
     * @param pos 目标位置 (rad)
     * @param vel 目标速度 (rad/s)
     * @param kp Kp系数 (0-500)
     * @param kd Kd系数 (0-5)
     * @param torque 前馈扭矩 (N·m)
     */
    void setMIT(float pos, float vel, float kp, float kd, float torque);

    /**
     * @brief 位置模式控制
     * @param pos 目标位置 (rad)
     * @param vel 速度限制 (rad/s)
     */
    void setPosition(float pos, float vel);

    /**
     * @brief 速度模式控制
     * @param vel 目标速度 (rad/s)
     */
    void setSpeed(float vel);

    /**
     * @brief 混合模式控制
     * @param pos 目标位置 (rad)
     * @param vel 目标速度 (rad/s)
     * @param current 电流限制 (A)
     */
    void setHybrid(float pos, float vel, float current);

    /**
     * @brief CAN接收回调
     * @param data 接收到的数据
     * @param len 数据长度
     * @note 在CAN中断中调用
     */
    void onCANReceive(const uint8_t* data, uint8_t len);

    /**
     * @brief 获取反馈数据
     * @return 反馈数据的const引用
     */
    const Feedback& getFeedback() const;

private:
    Config config_;       ///< 配置参数
    Feedback feedback_;   ///< 反馈数据

    /**
     * @brief 浮点数转整数（线性映射）
     * @param x 浮点数值
     * @param x_min 最小值
     * @param x_max 最大值
     * @param bits 位数
     * @return 映射后的整数
     */
    uint16_t floatToUint(float x, float x_min, float x_max, uint8_t bits);

    /**
     * @brief 整数转浮点数（逆映射）
     * @param x_int 整数值
     * @param x_min 最小值
     * @param x_max 最大值
     * @param bits 位数
     * @return 映射后的浮点数
     */
    float uintToFloat(uint16_t x_int, float x_min, float x_max, uint8_t bits);

    /**
     * @brief 发送CAN帧
     * @param id CAN帧ID
     * @param data 数据
     * @param len 长度
     */
    void sendCANFrame(uint16_t id, const uint8_t* data, uint8_t len);

    /**
     * @brief 参数裁剪到范围内
     * @param x 输入值
     * @param min 最小值
     * @param max 最大值
     * @return 裁剪后的值
     */
    inline float clamp(float x, float min, float max) {
        if (x < min) return min;
        if (x > max) return max;
        return x;
    }
};

#endif // __cplusplus

#endif // DM_MOTOR_HPP
```

---

### A.2 dm_motor.cpp

```cpp
/**
 * @file dm_motor.cpp
 * @brief DM电机面向对象驱动类实现
 */

#include "dm_motor.hpp"
#include <cstring>

// 控制模式偏移量
#define MIT_MODE  0x000
#define POS_MODE  0x100
#define SPD_MODE  0x200
#define PSI_MODE  0x300

// Kp/Kd范围
#define KP_MIN 0.0f
#define KP_MAX 500.0f
#define KD_MIN 0.0f
#define KD_MAX 5.0f

// ========== 构造函数 ==========

DMMotor::DMMotor(const Config& config)
    : config_(config),
      feedback_{}
{
    // 参数校验
    if (config_.hcan == nullptr) {
        feedback_.error_state = -1;
        return;
    }

    if (config_.p_max <= 0.0f || config_.v_max <= 0.0f || config_.t_max <= 0.0f) {
        feedback_.error_state = -2;
        return;
    }

    // 初始化成功
    feedback_.error_state = 0;
}

// ========== 基础控制 ==========

void DMMotor::enable() {
    uint8_t data[8] = {0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFC};
    sendCANFrame(0xFFFF, data, 8);
}

void DMMotor::disable() {
    uint8_t data[8] = {0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFD};
    sendCANFrame(0xFFFF, data, 8);
}

// ========== MIT模式 ==========

void DMMotor::setMIT(float pos, float vel, float kp, float kd, float torque) {
    // 参数裁剪
    pos = clamp(pos, -config_.p_max, config_.p_max);
    vel = clamp(vel, -config_.v_max, config_.v_max);
    torque = clamp(torque, -config_.t_max, config_.t_max);
    kp = clamp(kp, KP_MIN, KP_MAX);
    kd = clamp(kd, KD_MIN, KD_MAX);

    // 浮点数转整数
    uint16_t pos_tmp = floatToUint(pos, -config_.p_max, config_.p_max, 16);
    uint16_t vel_tmp = floatToUint(vel, -config_.v_max, config_.v_max, 12);
    uint16_t kp_tmp  = floatToUint(kp, KP_MIN, KP_MAX, 12);
    uint16_t kd_tmp  = floatToUint(kd, KD_MIN, KD_MAX, 12);
    uint16_t tor_tmp = floatToUint(torque, -config_.t_max, config_.t_max, 12);

    // 位打包
    uint8_t data[8];
    data[0] = (pos_tmp >> 8);
    data[1] = pos_tmp & 0xFF;
    data[2] = (vel_tmp >> 4);
    data[3] = ((vel_tmp & 0xF) << 4) | (kp_tmp >> 8);
    data[4] = kp_tmp & 0xFF;
    data[5] = (kd_tmp >> 4);
    data[6] = ((kd_tmp & 0xF) << 4) | (tor_tmp >> 8);
    data[7] = tor_tmp & 0xFF;

    // 发送CAN帧
    uint16_t can_id = config_.motor_id + MIT_MODE;
    sendCANFrame(can_id, data, 8);
}

// ========== 位置模式 ==========

void DMMotor::setPosition(float pos, float vel) {
    uint8_t data[8];

    // 直接内存拷贝
    memcpy(&data[0], &pos, sizeof(float));
    memcpy(&data[4], &vel, sizeof(float));

    uint16_t can_id = config_.motor_id + POS_MODE;
    sendCANFrame(can_id, data, 8);
}

// ========== 速度模式 ==========

void DMMotor::setSpeed(float vel) {
    vel = clamp(vel, -config_.v_max, config_.v_max);

    uint8_t data[4];
    memcpy(data, &vel, sizeof(float));

    uint16_t can_id = config_.motor_id + SPD_MODE;
    sendCANFrame(can_id, data, 4);
}

// ========== 混合模式 ==========

void DMMotor::setHybrid(float pos, float vel, float current) {
    // 数据转换
    uint16_t vel_int = (uint16_t)(vel * 100.0f);
    uint16_t cur_int = (uint16_t)(current * 10000.0f);

    uint8_t data[8];

    // 位置（float）
    memcpy(&data[0], &pos, sizeof(float));

    // 速度（uint16）
    data[4] = vel_int & 0xFF;
    data[5] = (vel_int >> 8) & 0xFF;

    // 电流（uint16）
    data[6] = cur_int & 0xFF;
    data[7] = (cur_int >> 8) & 0xFF;

    uint16_t can_id = config_.motor_id + PSI_MODE;
    sendCANFrame(can_id, data, 8);
}

// ========== 反馈解析 ==========

void DMMotor::onCANReceive(const uint8_t* data, uint8_t len) {
    if (data == nullptr || len < 8) {
        feedback_.error_state = -3;
        return;
    }

    // 位解包
    uint16_t pos_int = (data[0] << 8) | data[1];
    uint16_t vel_int = (data[2] << 4) | (data[3] >> 4);
    uint16_t tor_int = ((data[3] & 0xF) << 8) | data[4];
    uint8_t temp_mos = data[5];
    uint8_t temp_coil = data[6];
    uint8_t error = data[7];

    // 整数转浮点数
    feedback_.position = uintToFloat(pos_int, -config_.p_max, config_.p_max, 16);
    feedback_.velocity = uintToFloat(vel_int, -config_.v_max, config_.v_max, 12);
    feedback_.torque = uintToFloat(tor_int, -config_.t_max, config_.t_max, 12);

    // 温度和错误状态
    feedback_.temperature_mos = (float)temp_mos;
    feedback_.temperature_coil = (float)temp_coil;
    feedback_.error_state = error;
}

// ========== 获取反馈 ==========

const DMMotor::Feedback& DMMotor::getFeedback() const {
    return feedback_;
}

// ========== 私有辅助函数 ==========

uint16_t DMMotor::floatToUint(float x, float x_min, float x_max, uint8_t bits) {
    // 边界检查
    if (x_max <= x_min) return 0;
    if (bits > 16) bits = 16;

    // 裁剪
    if (x < x_min) x = x_min;
    if (x > x_max) x = x_max;

    // 线性映射
    float span = x_max - x_min;
    float ratio = (x - x_min) / span;
    uint16_t max_val = (1 << bits) - 1;
    return (uint16_t)(ratio * max_val);
}

float DMMotor::uintToFloat(uint16_t x_int, float x_min, float x_max, uint8_t bits) {
    // 边界检查
    if (x_max <= x_min) return 0.0f;
    if (bits > 16) bits = 16;

    // 归一化
    uint16_t max_val = (1 << bits) - 1;
    float ratio = (float)x_int / (float)max_val;

    // 映射到实际范围
    float span = x_max - x_min;
    return ratio * span + x_min;
}

void DMMotor::sendCANFrame(uint16_t id, const uint8_t* data, uint8_t len) {
    if (config_.hcan == nullptr || data == nullptr || len == 0) {
        feedback_.error_state = -4;
        return;
    }

    fdcanx_send_data(config_.hcan, id, const_cast<uint8_t*>(data), len);
}
```

---

### A.3 example_single_motor.cpp

```cpp
/**
 * @file example_single_motor.cpp
 * @brief 单电机控制示例
 */

#include "dm_motor.hpp"
#include "main.h"
#include "bsp_system.h"

// 全局电机对象
DMMotor motor1({
    .motor_id = 0x01,
    .hcan = &hfdcan1,
    .p_max = 12.5f,
    .v_max = 30.0f,
    .t_max = 10.0f
});

// CAN接收回调
extern "C" void HAL_FDCAN_RxFifo0Callback(FDCAN_HandleTypeDef *hfdcan,
                                           uint32_t RxFifo0ITs) {
    if ((RxFifo0ITs & FDCAN_IT_RX_FIFO0_NEW_MESSAGE) != 0) {
        FDCAN_RxHeaderTypeDef RxHeader;
        uint8_t RxData[8];
        HAL_FDCAN_GetRxMessage(hfdcan, FDCAN_RX_FIFO0, &RxHeader, RxData);

        if (RxHeader.Identifier == 0x00) {
            motor1.onCANReceive(RxData, RxHeader.DataLength);
        }
    }
}

int main(void) {
    // 硬件初始化
    HAL_Init();
    SystemClock_Config();
    MX_GPIO_Init();
    MX_UART7_Init();
    MX_FDCAN1_Init();

    HAL_Delay(100);

    // 配置CAN
    bsp_fdcan_set_baud(&hfdcan1, CAN_CLASS, CAN_BR_1M);
    HAL_FDCAN_ActivateNotification(&hfdcan1, FDCAN_IT_RX_FIFO0_NEW_MESSAGE, 0);

    // 使能电机
    motor1.enable();
    HAL_Delay(100);

    printf("Motor initialized\r\n");

    // 主循环
    uint32_t last_time = 0;
    while (1) {
        uint32_t current_time = HAL_GetTick();

        if (current_time - last_time >= 10) {  // 10ms周期
            last_time = current_time;

            // 速度控制
            motor1.setSpeed(5.0f);

            // 读取反馈
            const DMMotor::Feedback& fb = motor1.getFeedback();

            // 每秒打印一次
            static uint32_t print_timer = 0;
            if (current_time - print_timer >= 1000) {
                print_timer = current_time;
                printf("Vel: %.2f, Pos: %.2f, Temp: %.1f\r\n",
                       fb.velocity, fb.position, fb.temperature_mos);
            }
        }
    }
}
```

---

### A.4 example_multi_motor.cpp

```cpp
/**
 * @file example_multi_motor.cpp
 * @brief 多电机控制示例
 */

#include "dm_motor.hpp"
#include "main.h"
#include "bsp_system.h"

// 定义3个电机
DMMotor motor1({.motor_id = 0x01, .hcan = &hfdcan1,
                .p_max = 12.5f, .v_max = 30.0f, .t_max = 10.0f});

DMMotor motor2({.motor_id = 0x02, .hcan = &hfdcan1,
                .p_max = 12.5f, .v_max = 30.0f, .t_max = 10.0f});

DMMotor motor3({.motor_id = 0x03, .hcan = &hfdcan1,
                .p_max = 12.5f, .v_max = 30.0f, .t_max = 10.0f});

// CAN回调
extern "C" void HAL_FDCAN_RxFifo0Callback(FDCAN_HandleTypeDef *hfdcan,
                                           uint32_t RxFifo0ITs) {
    if ((RxFifo0ITs & FDCAN_IT_RX_FIFO0_NEW_MESSAGE) != 0) {
        FDCAN_RxHeaderTypeDef RxHeader;
        uint8_t RxData[8];
        HAL_FDCAN_GetRxMessage(hfdcan, FDCAN_RX_FIFO0, &RxHeader, RxData);

        uint16_t rx_id = RxHeader.Identifier;
        if (rx_id == 0x00) motor1.onCANReceive(RxData, RxHeader.DataLength);
        else if (rx_id == 0x01) motor2.onCANReceive(RxData, RxHeader.DataLength);
        else if (rx_id == 0x02) motor3.onCANReceive(RxData, RxHeader.DataLength);
    }
}

int main(void) {
    // 初始化
    HAL_Init();
    SystemClock_Config();
    MX_FDCAN1_Init();
    bsp_fdcan_set_baud(&hfdcan1, CAN_CLASS, CAN_BR_1M);
    HAL_FDCAN_ActivateNotification(&hfdcan1, FDCAN_IT_RX_FIFO0_NEW_MESSAGE, 0);

    // 使能所有电机
    motor1.enable();
    motor2.enable();
    motor3.enable();
    HAL_Delay(100);

    // 主循环
    uint32_t last_time = 0;
    uint8_t motor_index = 0;

    while (1) {
        uint32_t current_time = HAL_GetTick();

        if (current_time - last_time >= 5) {
            last_time = current_time;

            // 轮流控制电机（时序错开）
            switch (motor_index) {
                case 0: motor1.setSpeed(5.0f); break;
                case 1: motor2.setSpeed(5.0f); break;
                case 2: motor3.setSpeed(5.0f); break;
            }

            motor_index = (motor_index + 1) % 3;
        }
    }
}
```

---

## 附录B：CAN协议速查表

| 模式    | CAN ID           | 数据长度 | 参数                                                           |
| ----- | ---------------- | ---- | ------------------------------------------------------------ |
| MIT模式 | motor_id + 0x000 | 8字节  | pos(16bit) + vel(12bit) + kp(12bit) + kd(12bit) + tor(12bit) |
| 位置模式  | motor_id + 0x100 | 8字节  | pos(float) + vel(float)                                      |
| 速度模式  | motor_id + 0x200 | 4字节  | vel(float)                                                   |
| 混合模式  | motor_id + 0x300 | 8字节  | pos(float) + vel(uint16×100) + cur(uint16×10000)             |
| 使能    | 0xFFFF           | 8字节  | FF FF FF FF FF FF FF FC                                      |
| 失能    | 0xFFFF           | 8字节  | FF FF FF FF FF FF FF FD                                      |

**反馈帧格式（8字节）：**
```
[0-1]: 位置 (16bit)
[2-3]: 速度 (12bit)
[3-4]: 扭矩 (12bit)
[5]:   MOS管温度
[6]:   线圈温度
[7]:   错误状态
```

---

## 附录C：寄存器地址速查表

| 寄存器名称 | 地址 | 类型 | 说明 |
|----------|------|------|------|
| PMAX | 0x7016 | float | 最大位置 (rad) |
| VMAX | 0x7017 | float | 最大速度 (rad/s) |
| TMAX | 0x7018 | float | 最大扭矩 (N·m) |
| KP_ASR | 0x701A | float | 速度环Kp |
| KI_ASR | 0x701B | float | 速度环Ki |
| KP_APR | 0x701C | float | 位置环Kp |
| KI_APR | 0x701D | float | 位置环Ki |
| ESC_ID | 0x7005 | uint32 | 电机ID |
| MST_ID | 0x7007 | uint32 | 主机ID |

**读取寄存器命令：**
```
CAN ID: 0x7FF
Data: [17] [motor_id] [33] [rid_low] [rid_high] [00] [00] [00]
```

**写入寄存器命令：**
```
CAN ID: 0x7FF
Data: [18] [motor_id] [32] [rid_low] [rid_high] [value_bytes...]
```

---

**🎉 教程完成！**

恭喜你完成了DM电机面向对象编程的完整学习！

**你现在掌握了：**
- ✅ 现有C代码的深度理解
- ✅ 面向对象设计思路和权衡
- ✅ DMMotor类的完整实现
- ✅ 实战应用和多电机管理
- ✅ 性能优化技巧
- ✅ 调试和问题排查方法

**下一步建议：**
1. 手动实现DMMotor类（不要直接复制代码）
2. 在实际项目中测试
3. 根据需求扩展功能（如添加PID控制器）
4. 分享你的实现和经验

**学习资源：**
- DM电机官方手册
- STM32 FDCAN参考手册
- C++面向对象编程书籍

祝你在嵌入式开发的道路上越走越远！🚀

---

**文档版本：** v1.0
**最后更新：** 2025-01-10
**作者：** Claude (Anthropic)
**许可：** MIT License





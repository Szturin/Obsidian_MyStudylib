# PID_TypeDef

> PID控制器数据结构

#数据结构 #PID #控制

---

## 定义

```c
typedef struct __PID_TypeDef {
    // ========== PID参数 ==========
    float Kp;              // 比例系数
    float Ki;              // 积分系数
    float Kd;              // 微分系数

    // ========== 限幅参数 ==========
    float Output_Max;      // 输出上限
    float DeadZone;        // 死区
    float EIS_Max;         // 积分分离阈值
    float EAIS_Max;        // 变积分阈值
    float Integral_Max;    // 积分限幅

    // ========== 状态变量 ==========
    float Error[3];        // 误差: [0]当前 [1]上次 [2]上上次
    float Integral;        // 积分累加

    // ========== 输出 ==========
    float Output;          // 当前输出
    float Output_Last;     // 上次输出
    float SpeedStep;       // 速度步进
    float TargetValue;     // 目标值

    // ========== 函数指针 ==========
    float (*Calc)(struct __PID_TypeDef*, float, float);
    void (*RST)(struct __PID_TypeDef*);
} PID_TypeDef;
```

---

## 参数说明

### 基础参数

| 参数 | 说明 | 调参建议 |
|------|------|----------|
| `Kp` | 比例，决定响应速度 | 从小到大，直到振荡 |
| `Ki` | 积分，消除稳态误差 | 从0开始，逐渐增大 |
| `Kd` | 微分，抑制超调 | 有振荡时增加 |

### 高级参数

| 参数 | 说明 | 默认值建议 |
|------|------|------------|
| `Output_Max` | 输出限幅 | 根据执行器确定 |
| `DeadZone` | 误差死区，小于此值输出0 | 0(禁用) |
| `Integral_Max` | 积分项限幅 | Output_Max的50% |
| `EIS_Max` | 积分分离阈值 | 大值(禁用) |

---

## 初始化示例

```c
// 速度环PID
PID_TypeDef speed_pid = {
    .Kp = 20.0f,
    .Ki = 1.0f,
    .Kd = 0.0f,
    .Output_Max = 16000,
    .Integral_Max = 10000,
    .DeadZone = 0,
    .EIS_Max = 99999,
    .EAIS_Max = 99999,
};

// 角度环PID
PID_TypeDef angle_pid = {
    .Kp = 80.0f,
    .Ki = 0.0f,
    .Kd = 10.0f,
    .Output_Max = 500,
};
```

---

## 相关链接

- [[pid]] - PID模块
- [[Position_PID]] - 位置式PID
- [[Incremental_PID]] - 增量式PID
- [[HOME]] - 返回主页

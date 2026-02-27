# JY901_Init

> JY901 IMU初始化

#函数 #IMU #传感器 #APP

---

## 函数原型

```c
void JY901_Init(void);
```

---

## 参数

无

---

## 返回值

无

---

## 功能描述

初始化JY901九轴IMU传感器，包括：
1. 配置UART通信参数
2. 初始化数据缓冲区
3. 启动DMA接收

---

## 调用时机

在系统初始化阶段调用，UART外设初始化之后。

```c
void System_Init(void) {
    // UART初始化后
    JY901_Init();

    LOGINFO("JY901 IMU initialized");
}
```

---

## 通信配置

| 参数 | 值 |
|------|------|
| 波特率 | 115200 |
| 数据位 | 8 |
| 停止位 | 1 |
| 校验 | 无 |
| 协议 | 私有协议 |

---

## 使用示例

```c
#include "JY901.h"

void IMU_Setup(void) {
    // 初始化IMU
    JY901_Init();

    // 可选：零点校准
    rt_thread_mdelay(1000);  // 等待数据稳定
    Serial_JY61P_Zero_Yaw();  // Yaw轴校零
}
```

---

## 相关函数

| 函数 | 说明 |
|------|------|
| [[JY901_Process]] | 数据处理 |
| [[Serial_JY61P_Zero_Yaw]] | Yaw轴校零 |
| [[error_angle_calc]] | 角度误差计算 |

---

## 相关链接

- [[JY901]] - JY901模块
- [[JY901_Process]] - 数据处理函数
- [[imudata_t]] - IMU数据结构体
- [[bsp_uart]] - UART驱动
- [[HOME]] - 返回主页

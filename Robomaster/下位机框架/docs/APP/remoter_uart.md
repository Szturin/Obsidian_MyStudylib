# remoter_uart

> 遥控器通信模块

#APP #遥控器 #UART #WBUS

---

## 概述

| 属性 | 值 |
|------|------|
| 头文件 | `remoter_uart.h` |
| 源文件 | `remoter_uart.c` |
| 位置 | `RM_APP/remote/` |
| 协议 | WBUS (ET16S) |
| 波特率 | 100000 bps |

遥控器模块实现与ET16S遥控器的WBUS协议通信，解析摇杆、拨片、旋钮等控制数据。

---

## 数据结构

### [[wbus_rc_info_t]]

遥控器数据结构

```c
typedef struct {
    struct {
        int16_t ch1;   // 右摇杆横向 (左负右正)
        int16_t ch2;   // 右摇杆纵向 (下负上正)
        int16_t ch3;   // 左摇杆纵向 (下负上正)
        int16_t ch4;   // 左摇杆横向 (左负右正)

        int16_t SA;    // 拨片通道A
        int16_t SB;    // 拨片通道B
        int16_t SC;    // 拨片通道C
        int16_t SD;    // 拨片通道D
        int16_t SE;    // 拨片通道E
        int16_t SF;    // 拨片通道F
        int16_t SG;    // 拨片通道G
        int16_t SH;    // 拨片通道H

        int16_t LD;    // 左旋钮
        int16_t RD;    // 右旋钮
        int16_t LS;    // 左滑块
        int16_t RS;    // 右滑块
    } remote;
} wbus_rc_info_t;
```

**数值范围**:

| 类型 | 范围 | 中值 |
|------|------|------|
| 摇杆 (ch1-ch4) | -660 ~ +660 | 0 |
| 二段拨片 | 0 / 1 | - |
| 三段拨片 | 0 / 1 / 2 | 1 |
| 旋钮/滑块 | -660 ~ +660 | 0 |

---

## 全局变量

```c
extern wbus_rc_info_t wbus_rc;  // 全局遥控器数据
```

---

## 常量定义

```c
#define WBUS_BUFLEN 25  // WBUS数据帧长度
```

---

## API 函数

### [[RemoteInit]]

初始化遥控器

```c
wbus_rc_info_t* RemoteInit(void);
```

**返回值**: `wbus_rc_info_t*` - 遥控器数据指针

**示例**:
```c
wbus_rc_info_t *rc = RemoteInit();
```

---

### [[parse_wbus_data]]

解析WBUS协议数据

```c
void parse_wbus_data(wbus_rc_info_t *rc_wbus, uint8_t *buff);
```

**参数**:

| 参数 | 类型 | 说明 |
|------|------|------|
| `rc_wbus` | `wbus_rc_info_t*` | 遥控器数据结构指针 |
| `buff` | `uint8_t*` | 原始数据缓存(25字节) |

**调用时机**: UART接收完成回调中

**示例**:
```c
void UART1_RX_Callback(void) {
    parse_wbus_data(&wbus_rc, uart1_rx_dma_buffer);
}
```

---

## 使用流程

```mermaid
graph TD
    A[RemoteInit] --> B[UART DMA接收]
    B --> C[接收完成中断]
    C --> D[parse_wbus_data]
    D --> E[wbus_rc数据更新]
    E --> F[控制任务读取]
    F --> B
```

---

## 完整示例

### 初始化

```c
#include "remoter_uart.h"

wbus_rc_info_t *rc;

void Remote_Init(void) {
    rc = RemoteInit();

    // 启动UART DMA接收
    HAL_UART_Receive_DMA(&huart1, uart1_rx_dma_buffer, WBUS_BUFLEN);
}
```

### 数据解析（中断回调）

```c
void HAL_UART_RxCpltCallback(UART_HandleTypeDef *huart) {
    if (huart == &huart1) {
        parse_wbus_data(&wbus_rc, uart1_rx_dma_buffer);

        // 重新启动DMA接收
        HAL_UART_Receive_DMA(&huart1, uart1_rx_dma_buffer, WBUS_BUFLEN);
    }
}
```

### 控制任务中使用

```c
void Control_Task(void) {
    // 读取摇杆值
    float vx = rc->remote.ch2 * CHASSIS_VX_RC_SEN;  // 前后
    float vy = rc->remote.ch1 * CHASSIS_VY_RC_SEN;  // 左右
    float wz = rc->remote.ch4 * CHASSIS_WZ_RC_SEN;  // 旋转

    // 检查拨片状态
    if (rc->remote.SA == 0) {
        // 安全模式
        Motor_Stop_All();
    } else if (rc->remote.SA == 1) {
        // 正常模式
        Chassis_SetSpeed(vx, vy, wz);
    } else if (rc->remote.SA == 2) {
        // 特殊模式
        Chassis_Rotate();
    }

    // 使用旋钮微调
    float trim = rc->remote.LD * 0.001f;
}
```

---

## 通道映射建议

### 摇杆映射

| 通道 | 建议用途 | 说明 |
|------|----------|------|
| ch1 | 底盘左右 | 右摇杆X |
| ch2 | 底盘前后 | 右摇杆Y |
| ch3 | 云台俯仰 | 左摇杆Y |
| ch4 | 云台偏航/底盘旋转 | 左摇杆X |

### 拨片映射

| 通道 | 建议用途 |
|------|----------|
| SA | 总使能/安全开关 |
| SB | 底盘模式切换 |
| SC | 云台模式切换 |
| SD | 发射使能 |
| SE | 摩擦轮开关 |
| SF | 视觉模式 |

### 旋钮/滑块映射

| 通道 | 建议用途 |
|------|----------|
| LD | 底盘速度微调 |
| RD | 云台灵敏度微调 |

---

## WBUS协议简介

WBUS是一种串行总线协议，用于遥控器与接收机之间的通信。

| 特性 | 值 |
|------|------|
| 波特率 | 100000 bps |
| 数据位 | 8 |
| 停止位 | 2 |
| 校验 | 偶校验 |
| 帧长度 | 25字节 |
| 帧头 | 0x0F |

---

## 相关链接

- [[APP层概览]] - APP层总览
- [[cmd_task]] - 命令任务
- [[uart_task]] - 串口任务
- [[daemon]] - 守护模块(遥控器掉线检测)
- [[HOME]] - 返回主页

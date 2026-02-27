# RemoteInit

> 遥控器初始化

#函数 #遥控器 #通信 #APP

---

## 函数原型

```c
wbus_rc_info_t* RemoteInit(void);
```

---

## 参数

无

---

## 返回值

| 类型 | 说明 |
|------|------|
| `wbus_rc_info_t*` | 遥控器数据结构体指针 |

---

## 功能描述

初始化ET16S遥控器通信，包括：
1. 配置UART参数
2. 启动DMA+空闲中断接收
3. 初始化数据结构
4. 返回遥控器数据指针

---

## 通信配置

| 参数 | 值 |
|------|------|
| 协议 | WBUS |
| 波特率 | 100000 |
| 数据位 | 8 |
| 停止位 | 1 |
| 校验 | 偶校验 |
| 帧长度 | 25字节 |

---

## 调用时机

在系统初始化阶段调用：

```c
void CMD_InitQueues(void) {
    // 初始化遥控器
    wbus_rc_info_t *rc = RemoteInit();

    // 保存指针供后续使用
    remoteInfo = rc;
}
```

---

## 使用示例

```c
#include "remoter_uart.h"

wbus_rc_info_t *rc_data;

void Remote_Setup(void) {
    // 初始化并获取数据指针
    rc_data = RemoteInit();

    if (rc_data != NULL) {
        LOGINFO("Remote initialized");
    }
}

// 读取遥控器数据
void Read_Remote(void) {
    float ch1 = rc_data->ch1;  // -660 ~ 660
    float ch2 = rc_data->ch2;
    uint8_t sw_a = rc_data->SA;
    uint8_t sw_b = rc_data->SB;
}
```

---

## 返回数据结构

```c
typedef struct {
    int16_t ch1, ch2, ch3, ch4;  // 摇杆通道
    uint8_t SA, SB, SC, SD;       // 三档开关
    uint8_t SE, SF, SG, SH;       // 三档开关
    int16_t LD, RD;               // 旋钮
    int16_t LS, RS;               // 滑块
} wbus_rc_info_t;
```

---

## 相关链接

- [[remoter_uart]] - 遥控器模块
- [[parse_wbus_data]] - WBUS协议解析
- [[wbus_rc_info_t]] - 遥控器数据结构体
- [[bsp_uart]] - UART驱动
- [[HOME]] - 返回主页

[根目录](../CLAUDE.md) > **Robomaster**

# Robomaster 机器人项目文档

> RoboMaster 机甲大师赛相关的全部技术文档、API 手册、教学资料和官方手册

---

## 模块职责

集中管理 RoboMaster 机器人项目的所有文档资料，包括自研下位机框架的 API 文档、CAN 总线电机控制笔记、中科大电控基础教学 PDF、以及 DJI 官方手册。

---

## 目录结构

```
Robomaster/
├── 下位机框架/              # TEFControl_BaseLib API 文档 (核心)
│   ├── API_Manual.md       # API 总手册
│   └── docs/               # 按层级组织的详细文档
│       ├── HOME.md          # 文档首页/导航
│       ├── BSP/             # 板级支持包 (CAN/UART/DWT/PWM/LED)
│       ├── APP/             # 应用层 (Daemon/消息队列/环形缓冲/电机)
│       ├── TASK/            # 任务层 (底盘/云台/射击/命令/UART)
│       ├── Referee/         # 裁判系统 (通信/UI 绘制)
│       ├── DataStructures/  # 数据结构定义 (~20 个)
│       └── Functions/       # 函数接口文档 (~40 个)
├── CAN总线学习/
│   └── 常用电机应用/         # M3508 电机、C620 电调使用说明
├── DM_Motor/                # 达妙 DM-J3507 电机资料 (PDF)
├── Robomaster手册/          # DJI 官方手册 (PDF)
│   ├── 比赛规则手册
│   ├── 机器人制作规范手册
│   ├── 裁判系统用户手册/协议
│   └── 开发手册/ (开发板/电机/电调)
├── 中科大电控基础教学/        # 7 份教学 PDF
├── Simple OS 裸机任务调度器.md  # 基于 SysTick 的裸机调度器
└── d.md                     # (临时/空文件)
```

---

## 关键内容

### 下位机框架 (TEFControl_BaseLib) -- 最重要

三层架构：**BSP -> APP -> TASK**

- **BSP 层**: bsp_can (CAN 总线), bsp_uart (串口), bsp_dwt (精确计时), bsp_pwm, bsp_led
- **APP 层**: DJI 电机驱动/控制, Daemon 看门狗, 消息队列, 环形缓冲区, 电机定义
- **TASK 层**: 底盘任务, 云台任务, 射击任务, 命令任务, UART 任务, 裁判系统任务
- **裁判系统**: 数据接收解析, UI 绘制 (线/圆/矩形/浮点/整数/字符)
- **通信机制**: 发布-订阅模式 (CMD_Publish/CMD_Subscribe)

### CAN 总线电机

- M3508 直流无刷减速电机
- C620 无刷电机调速器

### Simple OS

基于 STM32 SysTick 定时器的周期性裸机任务调度器，提供 C++ 接口。

---

## 关键依赖与配置

- **MCU 平台**: STM32F4/H7 (HAL 库)
- **通信协议**: CAN 总线 (电机控制), UART/DMA (遥控器/裁判系统)
- **控制算法**: PID (位置式/增量式), 前馈控制
- **对应代码仓库**: TEFControl_BaseLib (本目录仅包含文档，实际代码在其他仓库)

---

## 相关文件清单

| 文件 | 说明 |
|------|------|
| `下位机框架/docs/HOME.md` | 文档中心首页，包含所有模块的导航链接 |
| `下位机框架/API_Manual.md` | API 总手册 |
| `下位机框架/docs/电机控制.md` | DJI 电机控制流程概述 |
| `下位机框架/docs/通信机制.md` | 发布-订阅通信模式说明 |
| `CAN总线学习/常用电机应用/M3508电机使用说明.md` | M3508 电机使用指南 |
| `Simple OS 裸机任务调度器.md` | 裸机调度器使用说明 |

---

## 变更记录 (Changelog)

| 日期 | 操作 | 说明 |
|------|------|------|
| 2026-02-28 | 新建 | 初始化架构师生成 |

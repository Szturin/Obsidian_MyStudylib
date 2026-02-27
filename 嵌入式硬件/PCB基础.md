---
tags:
  - PCB
  - 嵌入式/硬件
  - 学习笔记
aliases:
topic:
date: 2026-01-09 16:01
type:
---
Zfdgd
## 元器件数据手册入门[【入门篇】5-电路分析基础-元件数据手册_哔哩哔哩_bilibili](https://www.bilibili.com/video/BV1At421h7Ui?spm_id_from=333.788.videopod.episodes&vd_source=7026df729530ac261e29b43864230918&p=6)
![[Pasted image 20260107010025.png]]

- 多查数据手册
- 学好英语
## 电路原理[【入门篇】6-电路分析基础-电路定理_哔哩哔哩_bilibili](https://www.bilibili.com/video/BV1At421h7Ui?spm_id_from=333.788.player.switch&vd_source=7026df729530ac261e29b43864230918&p=7)

### 结点
[00:01:38.753](jv://?url=https://www.bilibili.com/video/BV1At421h7Ui/?spm_id_from=333.788.player.switchyu26vd_source=7026df729530ac261e29b43864230918yu26p=7&time=00:01:38.753&app=jump-video-extension)结点——实际电气连接
### 网络标签
网络标签之间有电气连接，简化连线，便于理解
[00:05:37.925](jv://?url=https://www.bilibili.com/video/BV1At421h7Ui/?spm_id_from=333.788.player.switchyu26vd_source=7026df729530ac261e29b43864230918yu26p=7&time=00:05:37.925&app=jump-video-extension)常见网络标签
![[Pasted image 20260107010815.png]]
### 支路，回路，网孔
### 基尔霍夫定律
![[Pasted image 20260107011643.png]]

## 看懂原理图
### 注释
![[Pasted image 20260107011954.png]]

[00:01:50.730](jv://?url=https://www.bilibili.com/video/BV1At421h7Ui/?spm_id_from=333.788.player.switchyu26vd_source=7026df729530ac261e29b43864230918yu26p=8&time=00:01:50.730&app=jump-video-extension)NC/NR/0Ω的含义
![[Pasted image 20260107012034.png]]

### USB、USB转串口电路
[00:06:50.992](jv://?url=https://www.bilibili.com/video/BV1At421h7Ui/?spm_id_from=333.788.player.switchyu26vd_source=7026df729530ac261e29b43864230918yu26p=8&time=00:06:50.992&app=jump-video-extension)
![[Pasted image 20260107012447.png]]

### DC DC、LDO电路

[00:08:16.817](jv://?url=https://www.bilibili.com/video/BV1At421h7Ui/?spm_id_from=333.788.player.switchyu26vd_source=7026df729530ac261e29b43864230918yu26p=8&time=00:08:16.817&app=jump-video-extension)
- DC-DC转换效率高，适用大功率电源，SY8120B
- LDO(线性稳压器)适合电路质量、纹波要求高,CJ78L05
![[Pasted image 20260107012613.png]]

### 单片机最小系统

### 电平转化电路（输出隔离）
电流输出隔离，提高输出能力
[00:11:38.602](jv://?url=https://www.bilibili.com/video/BV1At421h7Ui/?spm_id_from=333.788.player.switchyu26vd_source=7026df729530ac261e29b43864230918yu26p=8&time=00:11:38.602&app=jump-video-extension)
![[Pasted image 20260107013210.png]]

### 驱动电路

[00:12:22.748](jv://?url=https://www.bilibili.com/video/BV1At421h7Ui/?spm_id_from=333.788.player.switchyu26vd_source=7026df729530ac261e29b43864230918yu26p=8&time=00:12:22.748&app=jump-video-extension)
PWM波驱动电路![[Pasted image 20260107013304.png]]
### 原理图绘制规范
[00:13:23.504](jv://?url=https://www.bilibili.com/video/BV1At421h7Ui/?spm_id_from=333.788.player.switchyu26vd_source=7026df729530ac261e29b43864230918yu26p=8&time=00:13:23.504&app=jump-video-extension)
![[Pasted image 20260107013443.png]]
![[Pasted image 20260107013623.png]]

## PCB的结构与组成[【入门篇】8-PCB设计基础-PCB结构与组成_哔哩哔哩_bilibili](https://www.bilibili.com/video/BV1At421h7Ui?spm_id_from=333.788.player.switch&vd_source=7026df729530ac261e29b43864230918&p=9)
### PCB的结构和组成
![[Pasted image 20260107013753.png]]
![[Pasted image 20260107013805.png]]
![[Pasted image 20260107013811.png]]

### 铺铜
- 散热
![[Pasted image 20260107013853.png]]

![[Pasted image 20260107013924.png]]


### 过孔
![[Pasted image 20260107014018.png]]
![[Pasted image 20260107014025.png]]
- 通孔：最常用
- 盲孔：不影响其他层
- 埋孔：最大化布线效率，成本高
### 焊盘
![[Pasted image 20260107014217.png]]
- 通孔焊盘
- 表贴焊盘
![[Pasted image 20260107014233.png]]

### 丝印
![[Pasted image 20260107014243.png]]

### 阻焊
![[Pasted image 20260107014348.png]]
- 油墨层
- 铜腐蚀板没有阻焊层，容易短路
![[Pasted image 20260107014337.png]]

### PCB叠层结构
![[Pasted image 20260107014612.png]]
#### 信号层
- 双层板的信号层只有顶层和底层
#### 丝印层
- 底层和顶层
#### 阻焊层
- 注意与整板的阻焊层作区分，这里指的是将阻焊层裸露出来
![[Pasted image 20260107014726.png]]
#### 锡膏层
- 开钢网，回流焊
#### 多层
![[Pasted image 20260107014939.png]]
#### 机械层
![[Pasted image 20260107015008.png]]
#### 板框层
![[Pasted image 20260107014959.png]]
#### 3D外壳层
![[Pasted image 20260107015045.png]]

## 元件的符号与封装 [【入门篇】10-PCB设计基础-元件符号与封装_哔哩哔哩_bilibili](https://www.bilibili.com/video/BV1At421h7Ui?spm_id_from=333.788.player.switch&vd_source=7026df729530ac261e29b43864230918&p=11)

## PCB设计流程 [【入门篇】11-PCB设计基础-PCB设计流程_哔哩哔哩_bilibili](https://www.bilibili.com/video/BV1At421h7Ui?spm_id_from=333.788.player.switch&vd_source=7026df729530ac261e29b43864230918&p=12)
![[Pasted image 20260107015409.png]]

![[Pasted image 20260107015349.png]]

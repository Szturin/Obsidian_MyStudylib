[根目录](../../CLAUDE.md) > [source](../) > **_posts**

# 博客文章 (source/_posts)

> 69 篇已发布的 Hexo 技术博客文章源文件

---

## 模块职责

存放所有通过 Hexo 框架发布到 [turinblog.cn](http://www.turinblog.cn/) 的技术博客 Markdown 源文件。每篇文章包含 YAML Front Matter (title/date/tags/categories) 和正文。

---

## 文章分类统计

| 分类 | 篇数 | 占比 | 核心内容 |
|------|------|------|----------|
| 单片机开发 | 35 | 50.7% | 51/STM32/TI MCU、通信协议、蓝桥杯 |
| 竞赛项目 | 12 | 17.4% | 电赛、微机原理课程设计 |
| 编程基础 | 10 | 14.5% | C 语言、Python、Git、Hexo |
| 机器人与 AI | 7 | 10.1% | ROS2、深度学习、YOLO |
| 算法控制 | 3 | 4.3% | PID 算法、OpenCV |
| 其他 | 2 | 2.9% | 5G 基础 |

---

## 系列文章索引

### STM32 单片机系列 (18 篇) -- 最大系列

- 基础篇 (1-7): 工程创建、GPIO、中断、定时器、PWM、输入捕获、编码器
- 进阶篇 (8-11): AD/DA、DMA、串口、IIC-MPU6050
- HAL 库专题 (4 篇): CubeMX、时钟树、UART/DMA/ADC、工程模板
- 项目实战: PID 平衡小车

### 51 单片机系列 (6 篇)

AT24C02、DS18B20、串口通信、定时器中断 (2 篇)、红外通信

### 蓝桥杯单片机专题 (4 篇)

程序模板设计 (置顶)、客观题、第九届省赛题、考点复盘

### ROS2 系列 (4 篇)

基本概念、系统指令、节点编写、视觉医疗机器人

### 深度学习系列 (3 篇)

神经网络基础、TensorFlow-GPU 配置、YOLO 部署

### 其他

Git (4 篇)、C 语言 (5 篇)、Python (2 篇)、Hexo (2 篇)、TI MCU (2 篇)、电赛 (2 篇)、微机原理 (7 篇)、通信协议 (4 篇)

---

## 关键依赖与配置

- **博客框架**: Hexo (静态站点生成器)
- **部署地址**: http://www.turinblog.cn/
- **YAML 格式**: 每篇文章必须包含 `title`, `date`, `tags`, `categories` 字段
- **图片引用**: 使用 Hexo 的 `{% asset_img %}` 或相对路径

---

## 相关文件清单

| 文件/路径 | 说明 |
|-----------|------|
| `source/404/index.md` | 404 页面 |
| `source/about/index.md` | 关于页面 |
| `source/categories/index.md` | 分类页面 |
| `source/tags/index.md` | 标签页面 |
| `source/friends/index.md` | 友链页面 |
| `source/_data/link.yml` | 友链数据 |
| `source/_data/index.js` | 数据处理脚本 |

---

## 变更记录 (Changelog)

| 日期 | 操作 | 说明 |
|------|------|------|
| 2026-02-28 | 新建 | 初始化架构师生成 |

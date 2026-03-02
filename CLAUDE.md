# my_blog -- Obsidian 知识库

> **作者**: 石钊 | **学校**: 集美大学 通信工程 (2021-2026)
> **博客地址**: http://www.turinblog.cn/
> **定位**: 嵌入式开发学习笔记 + 竞赛经验 + 考研复试准备 + 个人知识管理

---

## 项目愿景

这是一个基于 Obsidian 的个人知识管理 Vault，核心内容包括：

1. **技术博客源文件** -- 69 篇已发布的 Hexo 博客文章，覆盖嵌入式/MCU/AI/竞赛
2. **RoboMaster 机器人** -- 下位机框架 API 文档、CAN 总线、电机控制、裁判系统
3. **考研复试准备** -- 7 大技术栈快速复盘文档 + 面试指南 + 简历材料
4. **毕业设计** -- 融合 U-Net/ResNet/LLM 的草书识别系统
5. **开发工具集** -- CC-Tools-Coder (Tauri 桌面应用，独立子项目)

**核心技术栈**: C/C++ (嵌入式), Python (AI/ML), STM32, RT-Thread, ROS2, TensorFlow, PID 控制

---

## 架构总览

```mermaid
graph TD
    ROOT["my_blog (Obsidian Vault)"]

    ROOT --> SOURCE["source/_posts<br/>69 篇博客文章"]
    ROOT --> RM["Robomaster<br/>机器人项目文档"]
    ROOT --> REVIEW["快速复盘<br/>7 大技术栈复盘"]
    ROOT --> RESUME["个人简历<br/>简历 + 面试指南"]
    ROOT --> RESEARCH["科研<br/>毕业设计(草书识别)"]
    ROOT --> HW["嵌入式硬件<br/>3D 打印 / PCB"]
    ROOT --> SW["软件编程<br/>CMake / Obsidian / Matlab"]
    ROOT --> DIARY["diary<br/>日记"]
    ROOT --> TPL["template<br/>Obsidian 模板"]
    ROOT --> CC["CC-Tools-Coder<br/>Tauri 桌面工具集"]
    ROOT --> SWTOOL["软件工具复盘学习<br/>Word 排版等"]

    RM --> RM_FW["下位机框架<br/>BSP/APP/TASK 三层架构"]
    RM --> RM_CAN["CAN 总线学习<br/>M3508/C620 电机"]
    RM --> RM_DOC["Robomaster 手册<br/>官方 PDF"]
    RM --> RM_EDU["中科大电控基础教学"]

    click SOURCE "./source/_posts/CLAUDE.md" "查看博客文章模块文档"
    click RM "./Robomaster/CLAUDE.md" "查看 Robomaster 模块文档"
    click REVIEW "./快速复盘/CLAUDE.md" "查看快速复盘模块文档"
    click RESUME "./个人简历/CLAUDE.md" "查看个人简历模块文档"
    click RESEARCH "./科研/CLAUDE.md" "查看科研模块文档"
    click CC "./CC-Tools-Coder/CLAUDE.md" "查看 CC-Tools-Coder 模块文档"
```

---

## 模块索引

| 模块 | 路径 | 文件数 | 说明 | CLAUDE.md |
|------|------|--------|------|-----------|
| 博客文章 | `source/_posts/` | 69 md | Hexo 博客源文件，覆盖 MCU/AI/竞赛/编程 | [链接](./source/_posts/CLAUDE.md) |
| Robomaster | `Robomaster/` | 100+ | 机器人下位机框架文档、电机、CAN、裁判系统 | [链接](./Robomaster/CLAUDE.md) |
| 快速复盘 | `快速复盘/` | 9 md | 考研复试 7 大技术栈速查手册 | [链接](./快速复盘/CLAUDE.md) |
| 个人简历 | `个人简历/` | 4 md + PDF/DOCX | 简历、面试指南、自荐信 | [链接](./个人简历/CLAUDE.md) |
| 科研 | `科研/` | 4 md | 毕设：草书识别 (U-Net + ResNet + LLM) | [链接](./科研/CLAUDE.md) |
| Linux开发/RDK_X5_Doc | `Linux开发/RDK_X5_Doc/` | 276 md | 地瓜机器人 RDK X5 官方文档 (BPU Bayes-e, 模型部署) | [链接](./Linux开发/RDK_X5_Doc/CLAUDE.md) |
| 嵌入式硬件 | `嵌入式硬件/` | 3 md | 3D 打印、PCB 基础、打印参数 | -- |
| 软件编程 | `软件编程/` | 3 md | CMake、Obsidian、Matlab | -- |
| CC-Tools-Coder | `CC-Tools-Coder/` | 独立项目 | Tauri 桌面工具集 (已有自己的 CLAUDE.md) | [链接](./CC-Tools-Coder/CLAUDE.md) |
| 日记 | `diary/` | 24 md | 2026 年日记 | -- |
| 模板 | `template/` | 4 md | Obsidian 笔记/日记/YAML 模板 | -- |

---

## 根目录散文件

| 文件 | 说明 |
|------|------|
| `0_博客内容总结与分析.md` | 69 篇博客文章的全面分析报告 |
| `1_文章快速索引.md` | 按分类的博客文章快速导航 |
| `2_博客数据统计分析.md` | 文章数量/语言/工具/时间轴统计 |
| `Claude Code 使用.md` | Claude Code 核心功能介绍笔记 |
| `Claude Code 实战开发（一）.md` | CC 实战：Skills/Tauri 开发经验 |
| `Claude Code 实战开发（二）.md` | CC 实战：Skill 与 MCP 协同机制 |
| `待办.md` | Dataview 驱动的待办事项 + 24 天逐日复试计划 |
| `嵌入式数据结构（浏览器打开）.html` | 嵌入式数据结构可视化页面 |
| `simple_chat代码详解.pdf` | AI 对话脚本代码详解文档 |
| `Simple OS 裸机任务调度器.pdf` | 裸机任务调度器说明文档 |

---

## 运行与开发

这是 Obsidian Vault，不是可执行的代码项目。使用方式：

1. **查看笔记**: 用 Obsidian 打开 `S:\0_Obsidian\my_study_library\my_blog` 目录
2. **发布博客**: `source/_posts/` 中的文章通过 Hexo 框架部署到 turinblog.cn
3. **CC-Tools-Coder**: 独立的 Tauri 桌面应用项目，参见其自身的 CLAUDE.md

### Obsidian 插件与工具

**已安装插件**:

| 插件 | 用途 | 使用场景 |
|------|------|---------|
| Dataview | 动态查询笔记数据 | 待办追踪、文件索引、进度统计 |
| Templater | 高级模板引擎 | 日记模板、笔记模板 |
| Calendar | 日历视图 | 日记导航 |
| Excalidraw | 手绘白板 | 架构图、流程图 |
| PDF Plus | PDF 阅读增强 | 论文阅读 |
| Obsidian Git | 版本控制 | 自动备份 |
| Copilot | AI 辅助 | 笔记搜索和问答 |
| Claudian | Claude Code 集成 | AI 编辑 |
| Mind Map | 思维导图 | 知识梳理 |
| Media Extended | 媒体增强 | 视频笔记 |
| Enhancing Export | 导出增强 | PDF/Word 导出 |
| Terminal | 内置终端 | 命令行操作 |

**附件目录**: `attachments/`

### 写作工具箱（AI 生成内容时灵活使用）

**Dataview 查询** — 动态数据展示：

```dataview
// 示例：按优先级列出未完成任务
TASK FROM "待办"
WHERE !completed AND priority = "高"
SORT due ASC
```

常用场景：
- 待办追踪（按 `due` / `priority` / `phase` 筛选）
- 文件索引（`TABLE file.name, file.mtime FROM "快速复盘"`）
- 进度统计（`TASK WHERE completed GROUP BY file.name`）

**LaTeX 数学公式** — 技术文档中的公式排版：

行内公式: `$E = mc^2$`，独立公式:

$$
H(z) = \frac{Y(z)}{X(z)} = \frac{b_0 + b_1 z^{-1}}{1 + a_1 z^{-1}}
$$

常用场景：
- DSP 公式（z 变换、DFT、滤波器传递函数）
- 控制算法（PID、卡尔曼滤波、LQR 状态方程）
- 深度学习（损失函数、注意力机制 $\text{Attention}(Q,K,V)=\text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$）

**Mermaid 图表** — 架构和流程可视化：

```mermaid
graph LR
    A[输入] --> B{处理} --> C[输出]
```

支持：flowchart、sequenceDiagram、gantt、classDiagram、stateDiagram 等。

**Callout 标注** — 重点提示：

> [!tip] 面试高频
> 这个知识点 100% 会被问到

> [!warning] 易错点
> 注意区分 xxx 和 yyy

**其他工具**：表格优先用 Markdown 原生格式，复杂查询用 Dataview TABLE；Canvas 用于可视化关联和架构梳理。

> **原则**：根据内容选最合适的表达方式。公式用 LaTeX，数据查询用 Dataview，流程用 Mermaid，重点用 Callout。不为炫技，为清晰。

---

## 编码规范

### 笔记命名规范

- 博客文章: `【系列名】-编号-标题.md` (如 `【stm32单片机】-4-定时器中断.md`)
- 日记: `YYYY-MM-DD.md`
- 快速复盘: `序号_主题快速复盘.md`
- 模板: 中文名 + 功能描述

### YAML Front Matter

博客文章使用 Hexo YAML 头部，Obsidian 笔记使用 tags/date/aliases 等元数据。

---

## AI 使用指引

### 内容特征

- 这是知识管理型仓库，不是代码项目。AI 辅助时应关注文档内容的准确性和关联性
- 博客文章包含大量嵌入式代码片段 (C/C++)，但代码是文档的一部分，不可独立编译
- `Robomaster/下位机框架/` 是 API 文档，对应的实际代码在其他仓库

### 关键知识领域

1. STM32 (标准库 + HAL 库) -- 最核心最深入
2. 嵌入式通信协议 (UART/IIC/SPI/CAN)
3. PID 控制算法 (串级/位置式/增量式)
4. RoboMaster 机器人电控
5. 深度学习 (TensorFlow/YOLO/ResNet)
6. RT-Thread RTOS

### 当前重点

作者正在准备**西安电子科技大学研究生复试** (新一代电子信息技术)，当前优先级：
- 高: DSP/模电/数电复习、复试面试准备、技术栈复盘
- 中: 毕业设计推进、实验室交接文档
- 低: Claude Code 学习、个人工具开发

---

## 变更记录 (Changelog)

| 日期         | 操作  | 说明                          |
| ---------- | --- | --------------------------- |
| 2026-02-28 | 新建  | 初始化架构师生成根级 CLAUDE.md 及模块级文档 |
| 2026-02-28 | 更新  | 补充完整插件列表、写作工具箱（Dataview/LaTeX/Mermaid/Callout）|

---

## 已知问题与清理建议

> 以下问题已识别，待用户确认后处理。

### 待清理文件

| 类型 | 文件 | 建议 |
|------|------|------|
| 临时文件 | `~$` 开头的 6 个 .docx 文件 | 删除 |
| 误生成 | `nul`（根目录 + CC-Tools-Coder） | 删除 |
| 空目录 | `嵌入式基础/`、`Linux学习/` | 删除 |
| 错位文件 | `科研/毕业设计/参考文献/` 下 3 个简历 .docx | 移至 `个人简历/` 或删除 |
| 残留 | `个人简历/s.docx`、`个人简历/文本.txt` | 确认后删除 |
| 残留 | `Robomaster/d.md`、`Robomaster/未命名.canvas` | 确认后删除 |
| 重复 PDF | `个人简历_研究生复试(1).pdf` | 与无括号版重复，删除 |
| 命名错误 | `[1]_LeCun2015...pdf.pdf` 双后缀 | 去掉多余 `.pdf` |

### 结构优化建议

1. **CC-Tools-Coder**: 编译产物 (target/) 约 25GB，建议 .gitignore 排除或项目独立
2. **毕业设计版本管理**: 保留最新 2 个版本，归档旧版本
3. **日期格式统一**: 全部使用 `YYYY-MM-DD`
4. **附件目录统一**: 子目录的 `attachments/` 考虑合并到根目录

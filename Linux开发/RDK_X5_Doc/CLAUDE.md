# Nexus X5 — RDK X5 远程开发枢纽系统

> **系统名称**: Nexus X5
> **当前版本**: v1.1.0 → [[Linux开发/RDK_X5_Doc/release_notes/v1.1|版本详情]]
> **定位**: 地瓜机器人 RDK X5 (Sunrise 5, BPU Bayes-e, 10 TOPS) 远程开发 & 模型部署
> **板子主机名**: `rdkx5-nexus`（mDNS: `rdkx5-nexus.local`）
> **SSH 别名**: `nexus`（兼容别名 `rdkx5`）

---

## 目录结构

```
Linux开发/RDK_X5_Doc/                    ← 开发工作区
├── CLAUDE.md                            ← 本文件（AI 上下文）
├── RDK X5 文档导航.md                    ← 276 篇官方文档索引入口
├── ssh_x5.sh                            ← SSH 封装脚本（使用别名 nexus）
├── update_ssh_config.sh                 ← WSL SSH 配置更新脚本
├── fix_ssh_config.ps1                   ← Windows SSH 配置修复脚本
├── pythonpath_setup.sh                  ← 板端 PYTHONPATH 配置脚本
├── motd_setup.sh                        ← 板子登录界面（哈基米 MOTD v3.1）
├── mirror_optimize.sh                   ← 镜像源优化（APT/pip/Docker）
├── cam_server.py                        ← PC 摄像头 MJPEG 服务器 (旧版，已迁移至 cambridge.server)
├── cam_discover.py                      ← 板端自动发现 (旧版，已迁移至 cambridge.discover)
├── remote_infer.py                      ← 一键推理 (旧版，已拆分至 cambridge.streamer + monitor)
├── inference_server.py                  ← 板端 TCP 推理服务（v1 方案，已废弃）
├── pc_client.py                         ← PC TCP 推理客户端（v1 方案，已废弃）
├── test_cam.py                          ← 摄像头连通性测试
├── test_can.py                          ← CAN 回环基础测试
├── test_rdkcan.py                       ← rdkcan 库 29 项综合测试
├── cam_autostart_setup.bat              ← PC CamServer 开机自启安装
├── cam_autostart_remove.bat             ← PC CamServer 开机自启卸载
├── rdkcan/                              ← rdkcan CAN 通信库源码
│   ├── __init__.py                      ←   包入口，v1.0.0，15 个公开 API
│   ├── bus.py                           ←   CANBus 类（核心收发封装）
│   ├── protocol.py                      ←   RoboMasterMotor 协议解析
│   └── utils.py                         ←   接口配置工具函数
├── release_notes/                       ← 版本记录
│   ├── v1.0.md                          ←   v1.0 发布说明
│   └── v1.1.md                          ←   v1.1 发布说明
└── rdk_doc_repo/                        ← GitHub 官方文档仓库
    └── docs/                            ←   276 篇 MD（分 01-10 章节）

Linux开发/nexus-x5/                      ← 开源发布仓库（32 个文件）
├── README.md                            ← 双语 README（中文 + English）
├── LICENSE                              ← MIT License
├── pyproject.toml                       ← Python 包配置
├── .gitignore                           ← Git 忽略规则
├── .github/workflows/ci.yml            ← GitHub Actions CI
├── rdkcan/                              ← CAN 通信库（4 文件）
├── cambridge/                           ← 摄像头图传 Python 库（7 文件 + 示例）
├── tools/                               ← 系统工具（ssh_x5/motd/mirror）
├── scripts/                             ← 部署脚本（setup_board/autostart/fix_ssh）
├── tests/                               ← 测试文件（CAN/Camera/rdkcan）
├── examples/                            ← 使用示例（CAN/Motor/Camera）
└── docs/                               ← 架构文档 + 子系统文档
    ├── architecture.md
    └── subsystems/                      ← 5 个子系统设计文档
```

---

## 板子硬件信息

| 参数 | 值 |
|------|-----|
| 芯片 | 旭日 5 (Sunrise 5) |
| BPU 架构 | Bayes-e (`--march bayes-e`) |
| AI 算力 | 10 TOPS (INT8) |
| CPU | 八核 Cortex-A55 |
| 内存 | 8GB LPDDR4x（实际 7080MB） |
| 存储 | 57GB eMMC（已用 ~15%） |
| 系统 | Ubuntu 22.04.5 LTS, kernel 6.1.83 |
| 镜像版本 | 3.1.1 |
| 主机名 | `rdkx5-nexus` |
| 网络 | 千兆以太网 + Wi-Fi |
| MAC | d0:62:47:6c:eb:32 |
| CAN 接口 | can0（TCAN4550 控制器，40PIN port #8） |

---

## SSH 连接方式（重要）

### Claude 沙盒限制

Claude Agent 运行在 Windows 沙盒中，**不能直接执行含绝对路径的命令**（如 `/etc/xxx`、`/home/xxx`），沙盒会拦截。

### 解决方案：WSL 桥接 + stdin 管道

**方式一：使用封装脚本（推荐）**

```bash
wsl -e bash "Linux开发/RDK_X5_Doc/ssh_x5.sh" "远程命令"
```

**方式二：直接管道（命令含绝对路径时用这个）**

```bash
echo '命令含/etc/xxx等绝对路径' | wsl -e ssh -o BatchMode=yes -o ConnectTimeout=5 nexus bash
```

**方式三：部署文件到板子**

```bash
# 先去 Windows 换行符，再管道传输
wsl -e bash -c "sed 's/\r$//' '本地文件路径' | ssh nexus 'cat > /远程路径 && chmod +x /远程路径'"
```

### SSH 配置

- **主机名**: `rdkx5-nexus`（hostname 已修改，avahi-daemon 广播）
- **SSH 别名**: `nexus`（推荐使用），`rdkx5`（兼容别名）
- **认证方式**: ED25519 密钥免密登录（私钥 `id_rdk_x5`）
- **mDNS**: `rdkx5-nexus.local` 自动解析（WSL 可用，Windows 不可靠）
- **StrictHostKeyChecking**: 已设为 no
- **默认用户**: `sunrise`（密码 `sunrise`），root 密码 `root`
- **Windows SSH**: 需通过 WSL 桥接，Windows 原生 mDNS 不可靠

### 多板区分

- **主机名唯一**: `rdkx5-nexus`（非出厂默认 `sunrise`）
- **SSH 密钥对**: 私钥 `id_rdk_x5` + 板子 `authorized_keys` 双向认证
- 同一 WiFi 下多板场景通过主机名 + 密钥精确匹配

### 常用远程命令模板

```bash
# 查看系统状态
wsl -e bash "Linux开发/RDK_X5_Doc/ssh_x5.sh" "uname -a && free -h && df -h /"

# 查看 BPU 状态
wsl -e bash "Linux开发/RDK_X5_Doc/ssh_x5.sh" "hrut_somstatus"

# 查看已安装包版本
wsl -e bash "Linux开发/RDK_X5_Doc/ssh_x5.sh" "dpkg -l | grep hobot"

# 运行 Python 脚本
wsl -e bash "Linux开发/RDK_X5_Doc/ssh_x5.sh" "cd ~/Robo_X5_Project && python3 script.py"

# rdkcan 快速自检
wsl -e bash "Linux开发/RDK_X5_Doc/ssh_x5.sh" "python3 -c 'from rdkcan import selftest; print(selftest(\"can0\"))'"
```

---

## 板子已有项目

### ~/Robo_X5_Project/ — 项目主目录

```
~/Robo_X5_Project/
├── can/                        ← CAN 通信相关
│   ├── rdkcan/                 ←   rdkcan 库（已部署 v1.0.0）
│   │   ├── __init__.py
│   │   ├── bus.py
│   │   ├── protocol.py
│   │   └── utils.py
│   ├── test_can.py             ←   CAN 回环基础测试
│   └── test_rdkcan.py          ←   rdkcan 29 项综合测试（28/29 通过）
├── cambridge/                  ← 摄像头图传 Python 库 (v1.0.0)
│   ├── __init__.py             ←   包入口，公开 API
│   ├── server.py               ←   PC 端 CamServer
│   ├── discover.py             ←   find_cam_server + RemoteCamera (零延迟)
│   ├── streamer.py             ←   ResultStreamer + Dashboard
│   ├── monitor.py              ←   SystemMonitor (CPU/温度/内存)
│   ├── tros.py                 ←   ROS2 节点封装
│   └── examples/
│       └── yolo_tros_node.py   ←   YOLO BPU 推理示例 (YOLOv5+v8)
└── face_detect_project/        ← 人脸情绪检测
    ├── main.py                 ←   BPU_Detect 类（YOLOv5 推理封装）
    ├── sever.py                ←   TCP 视频流发送器
    └── face_detect_demo_640.bin ←  7.4MB BPU 模型（8 类情绪检测）
```

**PYTHONPATH**: `$HOME/Robo_X5_Project/can`（已配置到 `.bashrc`，可直接 `from rdkcan import ...`）

### rdkcan 库（v1.0.0）

| 模块 | 功能 | 关键 API |
|------|------|----------|
| `bus.py` | SocketCAN 总线封装 | `CANBus(bitrate, channel, fd, loopback)` |
| `protocol.py` | RoboMaster 电调协议 | `RoboMasterMotor.pack_current()`, `.parse_feedback()` |
| `utils.py` | 接口配置工具 | `configure()`, `selftest()`, `list_interfaces()` |

**验证结果**: 回环自检 50 帧全部通过，774.8 fps；综合测试 28/29 通过。

### 已安装关键软件

| 软件 | 版本 |
|------|------|
| hobot-boot | 3.0.10 |
| hobot-dnn | 3.0.1（板端推理运行时） |
| bpu-infer-lib-x5 | 1.0.2（Python 高级推理接口） |
| tros-humble-base | 2.4.5 |
| tros-humble-dnn-node | 2.4.2 |
| OpenCV | 4.10.0 |
| NumPy | 1.26.4 |
| Python | 3.10 |
| python-can | 4.6.1（CAN 总线通信） |

---

## 镜像源配置（已优化）

| 工具 | 镜像 | 配置文件 |
|------|------|----------|
| APT (Ubuntu) | 清华 TUNA CDN | /etc/apt/sources.list |
| APT (ROS2) | 清华 TUNA CDN | /etc/apt/sources.list.d/ros2.list |
| APT (D-Robotics) | 官方 archive.d-robotics.cc | /etc/apt/sources.list.d/sunrise.list |
| pip | 清华 PyPI | ~/.config/pip/pip.conf |

---

## 关键技术要点

- **BPU 架构族**: bernoulli2 (X3), bayes (Ultra), **bayes-e (X5)**, nash-e (S100), nash-m (S100P)
- **模型格式**: ONNX (opset10/11) → .bin (`hb_mapper makertbin` + YAML config)
- **量化方案**: 主推 PTQ (训练后量化)，也支持 QAT，仅 INT8
- **推理 API**: hobot_dnn (BSP底层) / bpu_infer_lib (ModelZoo高级封装)
- **机器人 OS**: TogetheROS.Bot (基于 ROS2 Humble)
- **MOTD**: 已安装 v3.1 版（哈基米猫猫 + 系统信息 + 版本面板 + 升级提示）
- **CAN**: SocketCAN + python-can 4.6.1，rdkcan 库封装，RoboMaster C620/C610 电调协议

### Nexus X5 子系统架构

| 子系统 | 职责 | 核心组件 |
|--------|------|----------|
| **DevLink** | SSH 远程通道 | ssh_x5.sh, WSL 桥接, mDNS |
| **CamBridge** | 摄像头图传 Python 库 | CamServer, RemoteCamera, ResultStreamer, SystemMonitor |
| **rdkcan** | CAN 总线通信 | CANBus 类, RoboMasterMotor 协议, selftest |
| **SysForge** | 系统优化 | motd_setup.sh, mirror_optimize.sh, setup_board.sh |
| **DocHub** | 文档体系 | CLAUDE.md, 文档导航, rdk_doc_repo, 架构文档 |

---

## PC ↔ Board 摄像头图传 (cambridge 库)

### 架构

```
PC (python -m cambridge.server :9200) → MJPEG
    ↓
Board (RemoteCamera 自动发现, 后台线程零延迟读帧)
    ↓
BPU 推理 (YOLOv5/v8 自动识别)
    ↓
ResultStreamer :8080 → 浏览器 Dashboard (视频 + CPU/温度/FPS)
```

### 使用方式

```bash
# PC 端
python -m cambridge.server                   # 启动摄像头服务

# 板端: YOLO 推理示例
cd ~/Robo_X5_Project
python3 cambridge/examples/yolo_tros_node.py \
    --model /opt/hobot/model/x5/basic/yolov8_640x640_nv12.bin

# 浏览器
http://rdkx5-nexus.local:8080               # 实时标注 + 系统监控
```

### cambridge 库 API

```python
from cambridge import RemoteCamera, ResultStreamer, SystemMonitor

cam = RemoteCamera()                         # 自动发现 PC, 后台线程读帧
monitor = SystemMonitor(interval=1.0)
streamer = ResultStreamer(port=8080, monitor=monitor)
```

### PC 端开机自启

`cam_autostart_setup.bat`（位于 `scripts/`）创建 VBS 静默启动脚本到 Windows Startup 目录，开机自动后台运行 CamServer。

---

## 开源仓库 nexus-x5

位置: `Linux开发/nexus-x5/`（32 个文件，可直接 push 到 GitHub）

| 组件 | 文件数 | 说明 |
|------|--------|------|
| rdkcan | 4 | CAN 通信库（MIT License） |
| cambridge | 7+示例 | 摄像头图传 Python 库 (RemoteCamera/ResultStreamer/SystemMonitor) |
| tools | 3 | SSH/MOTD/镜像工具 |
| scripts | 4 | 部署脚本 + 开机自启 |
| tests | 3 | CAN/Camera/rdkcan 测试 |
| examples | 3 | 使用示例 |
| docs | 6 | 架构文档 + 5 个子系统文档 |
| 配置 | 4 | README/LICENSE/pyproject.toml/CI |

**CI**: GitHub Actions — ruff 代码检查 + protocol 单元测试（Python 3.10/3.11/3.12）

---

## AI 使用指引

- 文档来自 Docusaurus 框架，包含 `:::tip` / `:::caution` / `<Tabs>` 等 MDX 语法
- 图片引用为 OSS 外链 (`rdk-doc.oss-cn-beijing.aliyuncs.com`)，本地不含图片
- 核心模型部署流程: `07_Advanced_development/04_toolchain_development/intermediate/ptq_process`
- 板端推理示例: `04_Algorithm_Application/` 和 `03_Basic_Application/`
- **操作板子前务必先测试 SSH 连通性**: `wsl -e bash "Linux开发/RDK_X5_Doc/ssh_x5.sh" "echo ok"`
- **CAN 操作前启动接口**: `sudo ip link set can0 type can bitrate 1000000 && sudo ip link set up can0`

---

## Windows 换行符注意事项

所有在 Windows/Obsidian 中创建的脚本，部署到板子前**必须去除 `\r`**：

```bash
# 方法：管道去除
wsl -e bash -c "sed 's/\r$//' file.sh | ssh nexus 'cat > /remote/file.sh'"
```

---

## 变更记录

| 日期         | 操作       | 说明                                                                                              |
| ---------- | -------- | ----------------------------------------------------------------------------------------------- |
| 2026-03-02 | 新建       | git clone D-Robotics/rdk_doc 仓库，创建文档导航索引                                                        |
| 2026-03-02 | 更新       | SSH 连接方案(WSL桥接)、mDNS配置、MOTD v2、镜像源优化                                                            |
| 2026-03-02 | 更新       | 添加摄像头图传方案、板子完整状态信息、远程命令模板                                                                       |
| 2026-03-02 | **v1.0** | 系统命名 **Nexus X5**；创建 rdkx5 Skill、CamBridge 图传、release_notes 版本体系                                |
| 2026-03-02 | 更新       | 结果回传 MJPEG (:8080) + 系统监控 Dashboard；开机自启 bat                                                    |
| 2026-03-02 | **v1.1** | 主机名 `rdkx5` → `rdkx5-nexus`；rdkcan CAN 库部署；板端文件整理到 `~/Robo_X5_Project/`；nexus-x5 开源仓库打包；交互式部署脚本 |
| 2026-03-03 | **v1.2** | cambridge 重构为 Python 库（6 模块 + 示例）；RemoteCamera 后台线程零延迟；YOLOv8 BPU DFL 解码；rdkx5 Skill 更新         |

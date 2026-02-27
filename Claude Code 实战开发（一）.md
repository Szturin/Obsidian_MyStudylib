https://github.com/LSTM-Kirigaya/DiskRookie

1. 学习并认识skills，区分mcp，skills，plugins
2. 借助claude code开发了skills（readme, skills-factory, claude-app-studio）
3. 验证并优化了claude-app-studios skill（Tauri全栈应用开发skills，方便后续进行上位机/个人工具/分析统计工具等快速开发）
4. 开发claude对话分析工具demo


## Tauri Debug 与 Build 模式的区别

> [!question] 核心疑问
> **现象**：直接双击运行 `src-tauri/target/debug/` 下的 `.exe` 文件，发现应用打开了，但内容是一片空白（白屏）。
> **担心**：打包后的正式版 `.exe` 也会这样吗？如果给用户用也是白屏怎么办？

### 1. 原理图解

####  开发模式 (Development)
当运行 `npm run tauri dev` 时，Tauri 是“借用” Vite 本地服务器资源的。

```mermaid
graph LR
    A[Vite Server<br>localhost:5173] -->|提供前端资源<br>JS/CSS/HMR| B[Tauri 窗口<br>Debug EXE]
    B -->|API 调用| A
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#e1f5fe,stroke:#333,stroke-width:2px
````

#### ❌ 错误场景：直接运行 Debug EXE

如果不启动 Vite (npm run tauri dev)，直接双击 Debug EXE，它找不到资源服务器。

代码段

```
graph LR
    B[Tauri 窗口<br>Debug EXE] -.->|❌ 连接失败<br>找 localhost:5173| A[Vite Server<br>未运行]
    B -->|结果| C[⚪️ 白屏/无内容]
    style B fill:#ffcdd2,stroke:#333,stroke-width:2px
    style C fill:#fff,stroke:#333,stroke-width:1px,stroke-dasharray: 5 5
```

#### 📦 生产模式 (Production)

运行 `npm run tauri build` 后，资源被**内嵌**，不再依赖外部服务器。

代码段

```
graph TD
    subgraph EXE [最终打包的 EXE 文件]
        direction TB
        Rust[Rust 后端逻辑]
        Assets[内嵌前端资源<br>HTML / JS / CSS]
    end
    Rust <--> Assets
    style EXE fill:#e8f5e9,stroke:#333,stroke-width:2px
```

> [!success] 结论
> 
> **打包后的 EXE 不会白屏！** > 正式版是将前端资源编译并嵌入到二进制文件中的，它是独立运行的，不需要依赖外部的 Vite 服务器。

---

### 2. 解决方案与常用命令

#### 场景 A：开发阶段 (推荐)

始终使用 CLI 命令，这样可以获得**热重载 (HMR)** 功能，修改前端代码无需重启应用。

Bash

```
cd claude-session-studio
npm run tauri dev
```

#### 场景 B：测试最终效果 (构建)

如果想确认最终给用户的效果（验证没有白屏），请执行完整的构建流程。

```
cd claude-session-studio

# 1. 构建前端 (生成 dist 目录)
npm run build

# 2. 构建 Tauri 应用 (将 dist 内嵌并打包)
npm run tauri build
```

> [!info] 产物位置
> 
> 构建成功后，最终的可执行文件位于：
> 
> - **Windows**: `src-tauri/target/release/claude-session-studio.exe`
>     
> - **安装包**: `src-tauri/target/release/bundle/nsis/`
>



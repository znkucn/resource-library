# 软件工具

> 系统软件、开源工具、AI/远程/影音工具；按功能分类，记录官网、更新源、下载入口与备用源。

[← 返回总目录](../README.md)

共 **8** 个资源。

## 资源速览

| 资源名称 | 更新时间 | 许可类型 | 资源介绍 | 原始来源 |
|---|---|---|---|---|
| **agent-desktop** | 2027-01-01 | Apache-2.0 | 通过系统无障碍树让 AI 后台操作桌面应用，不抢鼠标、不依赖截图，自带 MCP。 | [项目地址](https://github.com/vercel-labs/agent-desktop) |
| **OpenClaw** | 2027-01-01 | MIT | 自托管个人 AI 助理网关，可接入 20+ 聊天渠道并执行命令、开浏览器、读写文件。 | [项目地址](https://github.com/openclaw/openclaw) |
| **Orca** | 2027-01-01 | MIT | 多 Agent 编排 / agent IDE：每个 bot 有独立角色、职责、记忆、技能与权限，可并发运行并支持手机端批复。 | [官网](https://orca.dev) |
| **FreeHand** | 2027-01-01 | MIT | 微软极简 agent harness：约 200 词运行环境 + 1 个 bash 工具，支持长上下文自管理。 | [项目地址](https://github.com/microsoft/FreeHand) |
| **Hyperframes** | 2027-01-01 | Apache-2.0 | 用 HTML/CSS/JS 确定性渲染 MP4，让 Agent 直接生成或修改视频画面。 | [项目地址](https://github.com/heygen-com/hyperframes) |
| **AutoClip** | 2027-01-01 | MIT | 本地优先的长视频自动切片工具，输出竖屏重构、字幕、封面与剪映/PR/达芬奇等工程。 | [官网](https://autoclip.tv) |
| **CrossDesk** | 2027-01-01 | GPL-3.0 | 轻量跨平台远程桌面，支持 Windows/macOS/Linux/iOS/Android 与 Web/CLI，带 MCP 可让 AI 操作远程设备。 | [官网](https://crossdesk.cn) |
| **Komi Store** | 2027-01-01 | Apache-2.0 | 把分散在多个代码托管平台 Releases 中的安装包整理成应用商店形态，帮助用户快速找到对应系统的安装文件并跟踪更新。 | [官网](https://www.komistore.app) |

## 详细说明

## AI 与 Agent（4）

### agent-desktop

- **一句话**：通过系统无障碍树让 AI 后台操作桌面应用，不抢鼠标、不依赖截图，自带 MCP。
- **能做什么 / 干什么用**：通过系统无障碍树让 AI 后台操作桌面应用，不抢鼠标、不依赖截图，自带 MCP。
- **怎么用**：按仓库说明接入 MCP 并运行服务，让 Agent 读取无障碍树后执行桌面操作。
- **适合场景**：桌面自动化、RPA、让 AI 操作本地软件。
- **不适合场景**：纯网页自动化，或完全不能授予桌面操作权限的环境。
- **来源类型**：GitHub 项目
- **来源 / 更新源**：https://github.com/vercel-labs/agent-desktop
- **版本 / 下载入口**：https://github.com/vercel-labs/agent-desktop/releases
- **最新 Release**：`v1.4.1`（2026-12-09），资产：agent-desktop-ffi-v1.4.1-aarch64-apple-darwin.tar.gz、agent-desktop-ffi-v1.4.1-aarch64-pc-windows-msvc.zip、agent-desktop-ffi-v1.4.1-aarch64-unknown-linux-gnu.tar.gz、agent-desktop-ffi-v1.4.1-x86_64-apple-darwin.tar.gz、agent-desktop-ffi-v1.4.1-x86_64-pc-windows-msvc.zip、agent-desktop-ffi-v1.4.1-x86_64-unknown-linux-gnu.tar.gz 等 13 个文件
- **许可**：Apache-2.0
- **时间**：收录 2026-12-27 · 条目更新 2027-01-01 · 上游更新 2026-12-30 · 最后检查 2027-01-01
- **标签**：桌面自动化、MCP、无障碍树

### OpenClaw

- **一句话**：自托管个人 AI 助理网关，可接入 20+ 聊天渠道并执行命令、开浏览器、读写文件；注意 shell 权限边界。
- **能做什么 / 干什么用**：自托管个人 AI 助理网关，可接入 20+ 聊天渠道并执行命令、开浏览器、读写文件。
- **怎么用**：按项目文档自托管部署，配置模型与聊天渠道；务必限制 shell 权限和可访问范围。
- **适合场景**：想把个人 AI 助理接到多个聊天工具、统一入口执行任务。
- **不适合场景**：不想维护服务端，或无法接受命令执行安全风险的环境。
- **来源类型**：GitHub 项目
- **来源 / 更新源**：https://github.com/openclaw/openclaw
- **版本 / 下载入口**：https://github.com/openclaw/openclaw/releases
- **最新 Release**：`v2026.12.26`（2027-01-01），资产：latest.json、OpenClaw-2026.12.26-amd64.AppImage、OpenClaw-2026.12.26-amd64.deb、OpenClaw-2026.12.26-arm64.dmg、OpenClaw-2026.12.26-arm64.dSYM.zip、OpenClaw-2026.12.26-arm64.zip 等 21 个文件
- **许可**：MIT
- **时间**：收录 2026-12-27 · 条目更新 2027-01-01 · 上游更新 2027-01-01 · 最后检查 2027-01-01
- **标签**：个人助理、Gateway、多渠道路由

### Orca

- **一句话**：多 Agent 编排 / agent IDE：每个 bot 有独立角色、职责、记忆、技能与权限，可并发运行并支持手机端批复。
- **能做什么 / 干什么用**：多 Agent 编排 / agent IDE：每个 bot 有独立角色、职责、记忆、技能与权限，可并发运行并支持手机端批复。
- **怎么用**：安装 Orca 后配置多个 bot、任务与权限，并发运行，在手机端或桌面端审批结果。
- **适合场景**：多 Agent 协作、并行处理开发/运营任务、需要人工审批的流程。
- **不适合场景**：只需单次简单对话，或不想管理多 Agent 权限与任务状态。
- **来源类型**：GitHub 项目
- **官网 / 首页**：https://orca.dev
- **来源 / 更新源**：https://github.com/stablyai/orca
- **版本 / 下载入口**：https://github.com/stablyai/orca/releases
- **最新 Release**：`v1.4.329`（2026-12-31），资产：install-orca-server.sh、latest-arm64.yml、latest-linux-arm64.yml、latest-linux.yml、latest-mac.yml、latest.yml 等 54 个文件
- **许可**：MIT
- **时间**：收录 2026-12-28 · 条目更新 2027-01-01 · 上游更新 2027-01-01 · 最后检查 2027-01-01
- **标签**：多 Agent、编排、Agent IDE

### FreeHand

- **一句话**：微软极简 agent harness：约 200 词运行环境 + 1 个 bash 工具，支持长上下文自管理；Alpha 且无沙箱，谨慎授权。
- **能做什么 / 干什么用**：微软极简 agent harness：约 200 词运行环境 + 1 个 bash 工具，支持长上下文自管理。
- **怎么用**：按仓库说明配置模型与 bash 环境，用最小工具循环执行任务。
- **适合场景**：实验或研究轻量 Agent 运行框架、学习 harness 设计。
- **不适合场景**：生产环境或无沙箱高权限使用（Alpha 且无沙箱，需谨慎授权）。
- **来源类型**：GitHub 项目
- **来源 / 更新源**：https://github.com/microsoft/FreeHand
- **版本 / 下载入口**：https://github.com/microsoft/FreeHand/releases
- **许可**：MIT
- **时间**：收录 2026-12-28 · 条目更新 2027-01-01 · 上游更新 2027-01-01 · 最后检查 2027-01-01
- **标签**：Agent Harness、LLM、命令行

## 影音媒体（2）

### Hyperframes

- **一句话**：用 HTML/CSS/JS 确定性渲染 MP4，让 Agent 直接生成或修改视频画面。
- **能做什么 / 干什么用**：用 HTML/CSS/JS 确定性渲染 MP4，让 Agent 直接生成或修改视频画面。
- **怎么用**：按项目文档编写 HTML/CSS/JS 动画，使用其命令行/渲染管线输出 MP4。
- **适合场景**：程序化视频、数据可视化动画、Agent 生成视频片段。
- **不适合场景**：需要复杂剪辑交互或实拍素材处理的传统剪辑流程。
- **来源类型**：GitHub 项目
- **来源 / 更新源**：https://github.com/heygen-com/hyperframes
- **版本 / 下载入口**：https://github.com/heygen-com/hyperframes/releases
- **最新 Release**：`v0.10.85`（2026-12-31），资产：hyperframes-agent-plugin.json、hyperframes-agent-plugin.sha256、hyperframes-agent-plugin.zip、hyperframes-lambda-handler.sha256、hyperframes-lambda-handler.zip、hyperframes-lambda-video-arm64.oci.tar 等 7 个文件
- **许可**：Apache-2.0
- **时间**：收录 2026-12-27 · 条目更新 2027-01-01 · 上游更新 2027-01-01 · 最后检查 2027-01-01
- **标签**：视频生成、HTML、渲染

### AutoClip

- **一句话**：本地优先的长视频自动切片工具，输出竖屏重构、字幕、封面与剪映/PR/达芬奇等工程。
- **能做什么 / 干什么用**：本地优先的长视频自动切片工具，输出竖屏重构、字幕、封面与剪映/PR/达芬奇等工程。
- **怎么用**：按项目文档在本地运行处理流程，导入长视频生成切片、字幕与剪辑工程文件。
- **适合场景**：口播或长视频批量切片、短视频二次分发。
- **不适合场景**：不需要切片，或要求全云端批量处理的大规模商业流水线。
- **来源类型**：GitHub 项目
- **官网 / 首页**：https://autoclip.tv
- **来源 / 更新源**：https://github.com/zhouxiaoka/autoclip
- **版本 / 下载入口**：https://github.com/zhouxiaoka/autoclip/releases
- **最新 Release**：`v1.8.5`（2026-12-31），资产：autoclip-1.8.5-cli-mcp.zip、AutoClip.Desktop_1.8.5_aarch64.app.tar.gz、AutoClip.Desktop_1.8.5_aarch64.app.tar.gz.sig、AutoClip.Desktop_1.8.5_aarch64.dmg、AutoClip.Desktop_1.8.5_x64-setup.exe、AutoClip.Desktop_1.8.5_x64-setup.exe.sig 等 10 个文件
- **许可**：MIT
- **时间**：收录 2026-12-28 · 条目更新 2027-01-01 · 上游更新 2026-12-31 · 最后检查 2027-01-01
- **标签**：视频切片、字幕、本地优先

## 远程工具（1）

### CrossDesk

- **一句话**：轻量跨平台远程桌面，支持 Windows/macOS/Linux/iOS/Android 与 Web/CLI，带 MCP 可让 AI 操作远程设备。
- **能做什么 / 干什么用**：轻量跨平台远程桌面，支持 Windows/macOS/Linux/iOS/Android 与 Web/CLI，带 MCP 可让 AI 操作远程设备。
- **怎么用**：在控制端与被控端安装对应客户端并建立连接；需要 AI 操作时通过 MCP 接入。
- **适合场景**：跨平台远程协助、远程办公、让 AI 操作远程设备。
- **不适合场景**：对安全合规要求极高、不能开放远程连接端口的场景（需自行评估）。
- **来源类型**：GitHub 项目
- **官网 / 首页**：https://crossdesk.cn
- **来源 / 更新源**：https://github.com/kunkundi/crossdesk
- **版本 / 下载入口**：https://github.com/kunkundi/crossdesk/releases
- **最新 Release**：`v1.7.14-1-20261228`（2026-12-28），资产：crossdesk-android-arm64-v1.7.14-1-20261228.apk、crossdesk-ios-arm64-unsigned-v1.7.14-1-20261228.ipa、crossdesk-ios-arm64-unsigned-v1.7.14-1-20261228.zip、crossdesk-linux-amd64-v1.7.14-1-20261228.deb、crossdesk-linux-arm64-v1.7.14-1-20261228.deb、crossdesk-macos-arm64-v1.7.14-1-20261228.pkg 等 13 个文件
- **许可**：GPL-3.0
- **时间**：收录 2026-12-28 · 条目更新 2027-01-01 · 上游更新 2026-12-30 · 最后检查 2027-01-01
- **标签**：远程桌面、跨平台、MCP

## 应用管理（1）

### Komi Store

- **一句话**：免费开源的跨平台应用商店，聚合 GitHub、Codeberg、Forgejo、Gitea 等平台 Releases 中的安装包，自动匹配系统与架构并支持下载、安装和更新追踪。
- **能做什么 / 干什么用**：把分散在多个代码托管平台 Releases 中的安装包整理成应用商店形态，帮助用户快速找到对应系统的安装文件并跟踪更新。
- **怎么用**：在官网或 GitHub Releases 下载对应平台安装包；Windows 也可使用 winget，macOS 可使用 Homebrew。安装后按应用内分类、搜索和更新提示使用。
- **适合场景**：经常从 GitHub Releases 下载开源软件、需要自动匹配安装包、希望统一管理更新或改善下载速度的用户。
- **不适合场景**：不能替代软件官网的安全核验，也不提供 iOS App Store 应用；安装前仍需核对原项目、发布者、签名与许可。
- **来源类型**：GitHub 项目
- **官网 / 首页**：https://www.komistore.app
- **来源 / 更新源**：https://github.com/komi-store/komi-store
- **版本 / 下载入口**：https://github.com/komi-store/komi-store/releases
- **原始来源地址**：https://v.douyin.com/B6MKdMACYu4/
- **最新 Release**：`v1.9.4`（2026-10-24）
- **许可**：Apache-2.0
- **时间**：收录 2027-01-01 · 条目更新 2027-01-01 · 上游更新 2027-01-01 · 最后检查 2027-01-01
- **标签**：应用商店、GitHub Releases、包管理、跨平台

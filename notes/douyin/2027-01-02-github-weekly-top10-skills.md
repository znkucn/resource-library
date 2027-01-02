# 本周最火的 10 个 GitHub 技能

- 来源：抖音 [AI研究员小艾](https://www.douyin.com/) 图文《本周最火的10个GitHub技能》
- 原链接：<https://v.douyin.com/bwqL7rJAN0M/>
- 作品 ID：`7721358950810016507`
- 解析日期：2027-01-02

## 结论

这份榜单混合了独立 Skill、Agent 框架、插件市场和完整应用，不能把 10 个项目都当成同一种“技能”安装。视频中的 Star 数是制作时口径，以下方 GitHub 仓库和实际核验日期为准。

| 名次 | 项目 | 实际类型与用途 | 收录判断 |
|---:|---|---|---|
| 1 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 开源 AI 视频编辑器，可用 HTML 生成 MP4，包含 Agent/MCP 能力 | 资源库已收录；体积和渲染依赖较重，暂不整包部署 |
| 2 | [mattpocock/skills](https://github.com/mattpocock/skills) | 需求追问、测试、重构、代码审查等工程技能 | 已收录并按子技能筛选，不重复添加 |
| 3 | [morluto/rea](https://github.com/morluto/rea) | 面向应用行为和原生二进制的逆向分析工具，包含 MCP/插件结构 | 只做公开索引；涉及逆向、原生依赖和较高安全边界，不接入日常 Agent |
| 4 | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 最小完整改动、减少过度设计的开发模式 | 已收录并拆分子技能，不重复添加 |
| 5 | [obra/superpowers](https://github.com/obra/superpowers) | 方案设计、任务拆分、TDD、审查和完成前验证框架 | 已收录；仅保留与现有流程互补的独立技能，避免 hooks 和路由重复 |
| 6 | [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | 完整 Agent 运行时、记忆、技能和多平台接入系统 | 只做公开索引；与现有记忆、自动化和模型网关重叠，且许可需单独核验，不整包替换 |
| 7 | [tt-a1i/archify](https://github.com/tt-a1i/archify) | 从想法、计划或代码库生成交互架构图，提供 Agent Skill 和 MCP Server | 新增收录；与代码架构梳理、PR 讲解和文档图相关，可单独评估 Skill/MCP |
| 8 | [cursor/plugins](https://github.com/cursor/plugins) | Cursor 插件规范与官方插件集合，包含 pstack 等目录 | 新增收录；主要面向 Cursor，pstack 等子项目需按各自目录和许可核验，不直接装入其他 Agent |
| 9 | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 面向编码 Agent 的 UI 审查、批评、审计和打磨技能 | 新增公开索引；适合与现有 UI/UX 设计技能配合，避免重复整包启用 |
| 10 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 整体视觉风格、配色、字体、布局和 UX 规则库 | 已收录，不重复添加 |

## 筛选规则

1. 已有相同能力的仓库只保留主入口，避免多个框架同时注入大量技能造成路由冲突。
2. 完整 Agent 平台、记忆系统、插件市场和带安装脚本的工具，先审计目录、许可证、依赖和 hooks，不直接覆盖现有环境。
3. 逆向分析、二进制处理、浏览器/电脑控制类项目只作为资料索引；确需使用时在隔离环境运行。
4. 架构图、文档处理、家庭网络、MCP 依赖审计等与当前项目直接相关、许可证清晰且可拆分为独立技能的项目优先试用。
5. 抖音图文里的功能描述属于作者整理，实际命令、支持平台和许可以上游 README、LICENSE 和版本发布页为准。

## 许可备注

- Hyperframes、Archify、Impeccable 在 GitHub 元数据中标记为 Apache-2.0；Archify 仓库还包含其他许可文件，具体按子目录确认。
- REA 标记为 MIT，但包含第三方组件、原生工具和免责声明，使用前需查看 `LICENSE`、`DISCLAIMER.md` 与 `THIRD_PARTY_NOTICES.md`。
- Hermes Agent 的 GitHub 许可字段为 `Other/NOASSERTION`，不能直接写成 MIT 或 Apache。
- Cursor Plugins 根目录未返回明确标准许可证，且各插件目录可能有独立条款。

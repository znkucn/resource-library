# AGENTS.md

本文件给维护本仓库的人和 AI Agent 明确修改边界，避免自动同步或批量生成时破坏公开目录结构与既定文案。

## 唯一数据源与生成物

- `resources.json` 是资源条目的唯一结构化数据源；`data/schema.json` 是字段契约。
- `README.md`、`catalog/*.md`、`dawnui/*.md` 由 `scripts/build.py` 生成，不要直接手改生成结果；需要调整格式时修改生成脚本。
- `data/dawnui.json` 与 GitHub 元数据由 `scripts/update.py` 刷新；自动任务只应更新可核验的公开元数据、检查时间和生成页面。
- 修改后至少运行：

```bash
python3 scripts/validate.py
python3 scripts/build.py
python3 -m json.tool resources.json >/dev/null
python3 -m json.tool data/schema.json >/dev/null
```

## 已定稿文案，未经明确要求不得改写

README 中的以下章节已经用户确认定稿：

- `## 建库初衷`
- `## 使用说明及免责提醒`

除非用户当次明确要求修改，否则不得重写、润色、调换顺序、删除、合并或改变其标题层级。日常新增资源、调整分类和刷新同步时间时，应保持这两段正文不变。

README 首页保持简洁：目录说明、最近同步时间、资源数/栏目数、机器可读文件入口和分类导航。不要未经确认重新加入大块专题入口、维护说明链接或完整资源表。

## 可以自动更新的内容

- 新增、更新、下架资源条目，但必须有公开来源并保留来源链接。
- GitHub Star、Release、提交时间、下载资产、许可和 `last_checked` 等自动抓取字段。
- 分类页、README 计数、二级分组锚点和 DawnUI 索引等生成内容。
- 修复失效链接、明显字段错误和 Markdown 格式问题。

新增条目时应：

1. 使用稳定且不重复的 `id`。
2. 选择已有一级分类：`software`、`design`、`tutorials`、`knowledge`。
3. 写清名称、分类、一句话说明、用途、来源类型、同步级别、链接、收录日期和许可。
4. 无法确认的许可、官网、版本或安全性标记为“待核实”，不要编造。
5. 不把视频口播中的 Star、版本、性能数字当作实时事实；能通过 API 或官网核验的再写入结构化字段。

## 时间字段口径

- `collected_at`：首次收录日期。
- 单条资源的 `updated_at`：条目说明、笔记或人工整理内容的更新日期；自动抓取元数据不应改写它。
- 根节点 `updated_at`：最近一次同步脚本或人工核验同步时间。
- `last_checked`：脚本检查上游元数据的时间。

## 禁止进入公开仓库的内容

不得提交、复制或引用：

- 密码、Token、SSH 私钥、Cookie、Webhook、邮箱授权码等凭据。
- 内网资源库、设备台账、内网拓扑、内网 IP/域名、远程访问入口和未公开服务配置。
- 仅属于个人 AI 盒子、NAS、智能家居或内部系统的私有路径与运维细节。
- 来自私有知识库、聊天记录、凭据表或内部数据库的非公开内容。

本仓库只接收公开资源链接、公开说明、许可信息和可对外展示的整理结果。

## Git 与发布安全

- 未经用户当次明确确认，不执行 `git push --force`、历史改写、分支删除、仓库删除、Workflow 权限扩大或 Secrets 修改。
- 用户要求“发布/同步”时，可以按确认范围提交并推送；否则先给出本地差异或预览。
- 提交信息保持简洁，例如 `docs: ...`、`chore: refresh resource index`、`feat: add <resource>`。
- GitHub Actions 机器人只创建自动刷新 PR，不直接推送 `main`；PR 创建前必须通过 `scripts/validate.py` 和生成文件一致性检查。
- 不得让机器人提交凭据、私有数据或未经生成校验的内容。

## AI 盒子与 GitHub 的关系

AI 盒子上的外网资源库可以保存更详细的视频拆解、实测记录和内部检索结构，但它不是本仓库的自动镜像。只有整理为公开、可核验、符合 `resources.json` 契约的内容，才能发布到 GitHub；内网资源库和内部资料不参与同步。

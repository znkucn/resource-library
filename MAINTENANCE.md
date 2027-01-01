# 维护说明

[← 返回总目录](README.md)

- 目录源数据：`resources.json`；字段说明见 `data/schema.json`。每条资源记录用途、使用方法、适用与不适用场景、来源、官网、更新源、版本/下载入口、备用源、许可、收录与更新时间。
- 自动更新：GitHub Actions 每天 UTC 20:30（北京时间 04:30）运行 `scripts/update.py`，刷新 GitHub 元数据、最新 Release 与 DawnUI 组件索引；也支持在 Actions 页手动触发。
- DawnUI 源码同步：`znkucn/dawnui` 的 `Sync upstream` 工作流每天 UTC 19:30（北京时间 03:30）调用 `merge-upstream`，把上游更新合并进 fork；随后 04:30 的索引任务刷新组件清单。
- 新增资源：在 `resources.json` 的 `resources` 数组加入条目并推送；下一次运行会自动补齐仓库星标、最近提交、最新 Release 与许可信息。
- 收录日期：`collected_at` 为首次收录时间；`updated_at` 为条目说明或笔记最后修改时间；GitHub 条目另显示上游最近推送日期，便于判断资源是否仍在维护。
- 许可提醒：本仓库以目录和元数据为主，不复制第三方源码到本仓库；各资源适用各自许可，尤其 `loong-model`、`cad-to-3d` 存在非商用限制，`CrossDesk` 为 GPL-3.0。

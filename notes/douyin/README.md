# 抖音视频总结笔记（个人收录笔记）

这里放抖音视频的个人收录笔记：不是搬运视频，而是记录「看了什么、记了什么、以后什么时候用得上」。

## 写法模板

文件名建议：`YYYY-MM-DD-作者-主题.md`

```markdown
# 标题：视频讲的核心主题

- 来源地址：https://v.douyin.com/...
- 作者：@作者名
- 收录日期：2027-01-01
- 笔记更新：2027-01-01
- 收录类型：抖音视频总结笔记
- 标签：动效、交互、配色

## 一句话总结

这条视频讲了什么，能解决什么问题。

## 核心内容

1. …
2. …
3. …

## 适合同步复用的点

- 什么场景能用：…
- 怎么用：…
- 不适合 / 注意：…

## 个人备注

自己实践后的补充、踩坑、待验证点。
```

## 在 `resources.json` 中登记

```json
{
  "id": "douyin-2027-01-01-example",
  "name": "视频主题",
  "section": "tutorials",
  "subcategory": "抖音视频总结笔记",
  "description": "一句话说明这条视频讲什么",
  "purpose": "看完能学会什么 / 能解决什么问题",
  "how_to_use": "先看笔记，再回原视频对应片段；需要时按笔记步骤实践",
  "suitable_for": "什么场景适合用",
  "not_suitable_for": "什么场景不适合",
  "source_type": "douyin_note",
  "sync": "none",
  "links": {
    "original": "https://v.douyin.com/...",
    "note": "notes/douyin/2027-01-01-作者-主题.md"
  },
  "collected_at": "2027-01-01",
  "updated_at": "2027-01-01"
}
```

约定：`source_type` 用 `douyin_note`，`sync` 用 `none`，不需要自动同步内容；`collected_at` 是收录日期，`updated_at` 是笔记最后修改日期。

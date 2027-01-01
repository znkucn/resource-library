# 抖音视频总结笔记（个人收录笔记）

这里放抖音视频的个人收录笔记：不是搬运视频，而是记录「看了什么、记了什么、以后什么时候用得上」。

## 教程类视频怎么归类

不是每条视频都要写长笔记，先按主要价值判断：

1. **教做法、步骤、原理或参数思路**：放入 `tutorials`（教程笔记），二级分类按主题写，例如「UI 动效教程」「软件操作教程」「设计规范教程」。如果有可复用步骤，再在本目录建立笔记文件。
2. **主要推荐某个工具、库、网站或安装包**：放入 `software` 或 `design`，不要因为来源是抖音就放进教程；抖音链接只作为 `links.original` 来源。
3. **只有灵感、案例盘点或情绪价值，没有可执行步骤**：可先只在 `resources.json` 登记一条简短记录，二级分类用「设计灵感」或对应主题；暂不强制写长笔记。
4. **同一视频既推荐工具又讲教程**：主分类按用户以后最可能查找的目的选择。例如“用某工具实现导航动效”，若重点是工具下载和能力，放工具类；若重点是动效原理和实现步骤，放教程类，并在描述中提到工具。

教程条目的 `source_type` 仍使用 `douyin_note`、`sync` 使用 `none`；没有独立笔记时可以不填 `links.note`，但应保留 `links.original`。

## 可视化预览约定

带效果演示的教程质量高于纯文字记录。尤其是 UI 动效、界面操作、交互流程、参数变化类内容，不能只写抽象描述；应按成本选择以下至少一种可视化形式：

1. **GIF 自动操作预览**：适合展示连续动效和操作路径，建议 5–15 秒、宽度约 360–480px，放到 `assets/demos/`。
2. **关键截图或前后对比图**：适合参数面板、状态差异、配置步骤；图片必须是自行重绘、自行操作生成或已获授权的素材。
3. **可交互 Demo**：适合需要点击、滚动、输入或拖动才能理解的机制，在 `demos/` 放原创单文件 HTML，并通过 GitHub Pages 提供可直接运行的地址。

笔记开头先给在线 Demo（如有）和 GIF/截图，再进入文字规律。GIF 只展示关键操作，不使用原视频文件或大段原始截帧。GitHub Markdown 不能直接运行页面脚本，因此不能只依赖 iframe；GIF/截图 + 在线 Demo 链接更稳。

资源条目可通过 `links.preview` 登记 GIF/截图、通过 `links.demo` 登记在线 Demo：

```json
"links": {
  "original": "https://v.douyin.com/...",
  "note": "notes/douyin/YYYY-MM-DD-作者-主题.md",
  "demo": "https://znkucn.github.io/resource-library/demos/xxx.html",
  "preview": "assets/demos/xxx-preview.gif"
}
```

GitHub Pages 地址形如 `https://<用户名>.github.io/<仓库名>/demos/<文件>.html`；未开启 Pages 时，仓库里的 HTML 链接主要用于查看源码，不能保证直接运行。概念、观点、清单类教程不强制做 Demo，但应在笔记中说明为什么不需要可视化。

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

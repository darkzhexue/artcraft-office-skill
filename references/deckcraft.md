# DeckCraft 0.20.0 深度参考

程序：`%LOCALAPPDATA%\Programs\ArtCraft\DeckCraft\deckcraft-cli.exe`
规模：**331 条命令**；`commands` 输出“id — 描述 — 参数摘要”，`describe <id>` 看完整参数。
原生格式 `.deckcraft`（全保真）、常用交付 `.pptx`。

## 1. CLI 入口

```text
info <file>                         幻灯片/版式/主题 JSON
render <file> [--slide N | --all] [--scale S] [--edit] [--transparent] OUT
render-transition <file> ...        过渡动画中间帧 PNG
convert <in> <out>                  按扩展名导出（pptx/pdf/png/deckcraft/md/outline/gif...）
run [--in FILE | --sample] [--cmd 'id={json}' | --cmd-file FILE]...
    [--save OUT] [--export OUT [--export-params JSON]] [--print]
commands [--filter TEXT]
describe <command.id>
mcp [--connect PORT] [--sample] [--automation-read-root DIR]... [--automation-write-root DIR]...
document.inspect / slide.inspect    可放在 run 里用 --print 打印
```

- **`run --cmd-file`**：UTF-8 一行一条 `id={json}`，`#` 整行注释、空行忽略；单行可到 16 MiB（可内嵌 base64 媒体）。
- `run` 不带 `--in` 默认新建带一张标题页的演示；要干净从 `file.new {"blank":true}` 开始（实测返回 `slides:0`）。
- 某条命令失败立即停止且**不保存**；`--print` 显示每步结果（`slide.new` 返回 `{id,index}`，`text.set`/`slide.notes` 成功返回 null）。
- `--save` 可存 `.pptx/.deckcraft/.pdf/.md`；`--export` 当前页 png/jpg 或整份 pdf/pptx/gif；细项用 `--export-params`。

## 2. 主题/模板/版式

### 合法主题（13 个，名字写错会静默忽略）
`DeckCraft`、`Harbor`、`Ember`、`Meadow`、`Nocturne`、`Paper`、`Coral Reef`、`Slate`、`Grayscale`、`Ocean`、`Sunset`、`Forest`、`Berry`

`design.themes` 还返回：
- 字体方案：Inter / Classic / Geometric / Editorial / Humanist / Friendly / Neutral / Office Compatible / Times / Arial
- 效果方案：DeckCraft / Soft / Crisp / Lift / Glow / Plain
- 颜色方案（含每套 hex 色值）

### 版式（`slide.new {layout}` 支持名称或 kind）
`title`、`titleAndContent`、`sectionHeader`、`twoContent`、`comparison`、`titleOnly`、`blank`、`contentWithCaption`、`pictureWithCaption`。

### Starter 模板（6 套，各 5 页）
`Briefing`（Harbor）、`Lesson`（Meadow）、`Pitch`（Ember）、`Field Notes`（Coral Reef）、`Quarterly`（Paper）、`Evening Talk`（Nocturne）。
```bash
deckcraft-cli run --cmd 'file.new={"template":"Quarterly"}' --save t.pptx
```
实测 Quarterly 页序：Title Slide/Title and Content/Section Header/Title and Content/Title Slide（内页文字为占位英文，需替换）。`slide.inspect` 可查 placeholder shape id（模板首张标题 id=258、副标题 259；每次新文档/模板 id 稳定但建议动态读取）。

## 3. 命令地图（按前缀）

### file（19）
`new`、`templates`、`open`、`adopt`、`openBytes`、`save`、`saveAs`、`saveTemplate`、`saveBytes`、`export`、`info`、`render`、`close`、`properties`、`recovery.*`、`revert`。
`file.export` 参数：`{path, format?:png|jpeg|pptx|deckcraft|outline|rtf|pdf|gif, slide?, all?, scale?, layout?:slides|notes|handouts, perPage?:1|2|3|4|6|9, paper?:letter|a4|legal|a3, orientation?:portrait|landscape, dpi?, slides?:[i]|"1-3,5", includeHidden?, textLayer?, frame?, transparentBackground?, width?:px 16-3840|small|medium|large|extraLarge, secondsPerSlide?:0.1-600, loop?}`。

### slide（22）
`new {layout?,at?,title?,body?}`、`fromOutline {text,markdown?}`、`duplicate/delete/move/go/next/previous/first/last`、`layout {layout,index?}`、`reset`、`notes {text|body,index?}`、`rename`、`hide {index?,hidden?}`、`selectRange/selectSlides`、`reuse {path|data,name?,slides?,keepFormatting?,at?}`、`inspect {index?}`、`actions`。
- `slide.new` 的 `body` 用 `\n` 自动分点。
- `slide.fromOutline`：`#` 标题开新页，`-` 列表项为 bullet（实测 3 个 `#` → 3 页）。

### insert / table / chart / picture
- `insert.table {rows,cols,rect?}`：插入后表格**自动成为选区**；填格用 `text.set {"text":"...","cell":[r,c]}`（实测 5×4 全部写入）；随后 `table.style {"style":"medium2-accent1"}` 可整表套样式（返回值 1=应用数）。
- `insert.chart {type?,rect?,categories?,series?:[{name,values}]}`：插入即选中；随后 `chart.options {title,legend:b|t|l|r,dataLabels,gridlines,palette,textColor}`、`chart.data`、`chart.type`。实测 column 双系列、中文标题/图例/数据标签/网格线正常。
- `insert.picture {path|data,name?,rect?}`、`insert.textBox {rect?,text?}`、`insert.shape/icon/wordArt/slideNumber/dateTime/hyperlink/audio/video/smartArt/zoom`。
- `table.*`：`insertRowAbove/Below`、`insertColumnLeft/Right`、`deleteRow/Column`、`merge/split`、`style/options/cellFill/borders/cellMargins/cellAlign/distributeRows/Columns/columnWidth/rowHeight/selectCells`。
- `chart.*`：`type/data/options`（只有 3 条，但对常用图够用）。

### shape / arrange
`shape.insert {preset,rect,text?}`、`shape.fill {color|none|gradient|picture|transparency,...}`、`shape.line`、`shape.effects`、`shape.quickStyle`、`shape.altText`、`shape.visible`、`shape.lock`、`shape.setBounds/move/resize/rotate/flip`、`shape.freeform/connect/merge`、`shape.presets`。
`arrange.bringToFront/bringForward/sendBackward/sendToBack/reorder/group/ungroup/regroup/align/distribute/rotateLeft/Right/flipHorizontal/Vertical/nudge`。
⚠ 没有 `format.fill`；形状填色用 `shape.fill`，文字格式用 `format.*`。

### text / format / design
- `text.set {id?,text,cell?}` 整块替换（保留首个 run 格式）；`text.edit {id?,at?,end?,cell?,notes?}` 进入编辑；`text.get`、`text.find/replace`、`text.insert/delete/select/selectAll/move`。
- `format.bold/italic/underline/strikethrough/superscript/subscript`、`format.font {family,eastAsia?,complexScript?}`、`format.size {size}`、`format.color {color}`、`format.fontDialog {family,size,bold,italic,underline,color,...}`、`format.align`、`format.bullets`、`format.numbering`、`format.indent/outdent`、`format.lineSpacing`、`format.paragraph {align,indentLeft,indentFirst,spaceBefore,spaceAfter,lineSpacing}`、`format.anchor {top|middle|bottom}`、`format.margins`、`format.autofit {mode:none|shrink|resize}`、`format.wrap`。
- `design.theme/colors/variant/fonts/effects/background/slideSize/headerFooter/ideas`。

### notes / transition / animation / review / show
`slide.notes`、`notes.placeholders`；`transition.set {kind,option?,duration?,index?}`、`transition.list`、`transition.timing`；`animation.set/add/remove/move/timing/options/clear/list/get`（`animation.add {effect,class?,option?,start?:onClick|withPrevious|afterPrevious,duration?,delay?,ids?}`）；`comment.add {text,x?,y?,id?}`、`comment.reply/delete/resolve/list`；`review.accessibility/spelling/compare/revisions/accept/reject/endCompare`；`show.setup/fromStart/fromCurrent`。

## 4. 实测工作流

### 从零搭 6 页经营汇报（`templates/deck.commands.txt` 完整可跑）

核心片段：
```text
file.new={"blank":true}
design.theme={"name":"Harbor"}
slide.new={"layout":"title","title":"2026 年第一季度经营分析","body":"数据部 · 2026 年 4 月"}
slide.new={"layout":"titleAndContent","title":"核心结论","body":"营业收入 1,238 万元，同比增长 12.4%\n毛利率 38.6%...\nB200 新品放量..."}
slide.new={"layout":"titleOnly","title":"关键指标"}
insert.table={"rows":5,"cols":4,"rect":[70,145,820,300]}
text.set={"text":"指标","cell":[0,0]}
...
table.style={"style":"medium2-accent1"}
slide.new={"layout":"titleOnly","title":"季度收入与利润趋势"}
insert.chart={"type":"column","rect":[110,145,740,330],"categories":["Q1","Q2","Q3","Q4"],"series":[{"name":"收入","values":[1101,1180,1238,1300]},{"name":"利润","values":[188,201,216,230]}]}
chart.options={"title":"单位：万元","legend":"b","dataLabels":true,"gridlines":true}
slide.new={"layout":"titleAndContent","title":"下季度计划","body":"..."}
slide.new={"layout":"sectionHeader","title":"谢谢","body":"Q&A"}
```
命令：
```bash
deckcraft-cli run --cmd-file deck.commands.txt --save deck.pptx --export deck.pdf --print
deckcraft-cli render deck.pptx --all --scale 1 pages/   # slide-01.png...960×540
```
实测视觉：Harbor 标题衬线字体正常，4 列 5 行表格蓝白样式正常，图表 2 系列 + 图例 + 数值标签清晰，无空白页/溢出。

### 大纲秒出初稿

```bash
# outline.md
# 2026 Q1 经营回顾
- 营业收入 1,238 万元，同比 +12.4%
- 毛利率 38.6%
# 核心动作
- 华东渠道升级
# 下季度计划
- 聚焦华北
```
用 Python 生成一行 `slide.fromOutline={"text":"...","markdown":true}` 写入 `--cmd-file`（注意 JSON 转义），`file.new {"blank":true}` + 主题先行；实测生成 3 页 Title and Content。

### 讲稿 + 切换 + 动画 + 多格式导出

```bash
deckcraft-cli run --in deck.pptx \
  --cmd 'slide.go={"index":1}' \
  --cmd 'slide.notes={"index":1,"text":"本页强调：收入稳增、毛利改善、新品放量。"}' \
  --cmd 'transition.set={"kind":"fade","duration":500,"index":1}' \
  --cmd 'animation.add={"effect":"fade","class":"entrance","ids":[262],"start":"afterPrevious","duration":500}' \
  --save deck-rich.pptx --print

deckcraft-cli run --in deck-rich.pptx \
  --cmd 'file.export={"path":"E:/work/deck-notes.pdf","format":"pdf","layout":"notes","paper":"a4"}' \
  --cmd 'file.export={"path":"E:/work/deck.gif","format":"gif","width":"small","secondsPerSlide":1,"loop":false,"slides":[0,1]}' \
  --print
```
实测：`slide.inspect` 能看到 `notes`、`transition{fade,500ms}`、`animations[{effect:fade,class:entrance,shape:262,start:afterPrevious,durationMs:500}]`；备注版 PDF 6 页 A4；GIF 640×360、2 帧。

### 套用 Starter 模板后替换文字

1. 先跑一次 `file.new {template:"Quarterly"}` + `slide.inspect {index:0}` 看 shape id 与文字。
2. 在同一 `--cmd-file` 中：
```text
file.new={"template":"Quarterly"}
slide.go={"index":0}
text.set={"id":258,"text":"2026 年第一季度经营分析"}
text.set={"id":259,"text":"数据部 · 2026 年 4 月"}
slide.go={"index":1}
slide.inspect={}
```
3. 保存前 `info` 核对页数、标题；逐页 `render` 看版式。

### 复用其它演示的页面

```bash
deckcraft-cli run --in target.pptx \
  --cmd 'slide.reuse={"path":"E:/work/source.pptx","slides":[1,3],"keepFormatting":false}' \
  --save out.pptx --print
```
`keepFormatting:false` 使用目标主题，`true` 保留源格式。

## 5. 坑与边界

- `file.new` 不带 `blank` 会多一张默认标题页；幻灯片数永远用 `info` 核对。
- 主题名不在 13 个列表里会**静默忽略**（不报错）。
- `table.style` 的合法值如 `medium2-accent1`、`light1-accent2`、`dark1-tx1`、`grid`、`none`；其他样式名可查 `table.style` / 现有主题。
- `text.set` 的 `cell` 仅在当前表格被选中时有效；插入表格后直接填，或先 `table.selectCells {from:[r,c],to:[r,c]}`。
- 没有 `comments.add`（是 `comment.add`）、没有 `slide.hidden`（是 `slide.hide`）、没有 `format.set`（用单项 `format.*` 或 `format.fontDialog`）。
- 富媒体（音频/视频/图标/智能图形）命令存在，但本 skill 未以真实素材逐项验证；交付前必须 `render` 看结果。
- 导出 PDF 用 DeckCraft 自带引擎，中文正常；不要转给 PdfCraft 添加中文（PdfCraft 标准字体不能新增中文）。
- 动画/切换写入 PPTX 后建议用 PowerPoint 或 DeckCraft GUI 再确认播放效果；CLI 只能验证结构与静态帧。

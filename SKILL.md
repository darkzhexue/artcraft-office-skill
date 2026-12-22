---
name: artcraft
description: 用本机 ArtCraft 四件套 CLI（WordCraft 文档 / DeckCraft 演示 / GridCraft 表格 / PdfCraft PDF）无窗口完成 AI 办公自动化：新建、编辑、转换、批量生成、邮件合并、批注修订、数据计算、图表、PDF 合并拆分/脱密/表单/OCR/PDF-A、MCP 接入与端到端验收。凡是要做 PPT / Word / Excel / PDF 或批量处理办公文件，默认先走这里，不要用 python-pptx / python-docx / openpyxl / reportlab / LibreOffice。
version: 2.0.0
author: darkzhexue
license: MIT
platforms: [windows, macos, linux]
metadata:
  hermes:
    tags: [documents, pptx, docx, xlsx, pdf, office, artcraft, automation, cli, mcp]
---

# ArtCraft 四件套：AI 办公自动化总纲

四个 Rust 单文件应用，**全部原生无头 CLI**，同一套“命令注册表”驱动 GUI / CLI / MCP。做办公文件先想这里。

| 应用 | CLI | 版本(实测) | 规模 | 产物 |
|---|---|---|---|---|
| WordCraft | `wordcraft-cli` | 0.21.0 | 685 条命令 | `.docx/.pdf/.md/.html/.txt/.rtf/.odt/.tex/.png` |
| DeckCraft | `deckcraft-cli` | 0.20.0 | 331 条命令、6 套 starter 模板 | `.pptx/.deckcraft/.pdf/.png/.gif/.md` |
| GridCraft | `gridcraft-cli` | 0.20.0 | 391 条命令、516 个函数 | `.xlsx/.csv/.html/.pdf/.json` |
| PdfCraft | `pdfcraft-cli` | 0.23.2 | 217 个工具 | `.pdf` 页面级加工/脱密/表单/归档 |

## 0. 程序位置（先看这里，旧路径已失效）

安装包默认装到**用户目录**，不是 `C:\Program Files`：

```text
%LOCALAPPDATA%\Programs\ArtCraft\WordCraft\wordcraft-cli.exe
%LOCALAPPDATA%\Programs\ArtCraft\DeckCraft\deckcraft-cli.exe
%LOCALAPPDATA%\Programs\ArtCraft\PdfCraft\pdfcraft-cli.exe
%LOCALAPPDATA%\Programs\ArtCraft\GridCraft\gridcraft-cli.exe
```

- 这四个目录已加入**用户 PATH**（新开的终端/新 ZCode 会话可直接 `wordcraft-cli` 等）。
- 同一目录下的 `<app>.exe` 是 GUI，一般不用；CLI 才是 agent 的主入口。
- Git Bash 用 `$LOCALAPPDATA/Programs/ArtCraft/WordCraft/wordcraft-cli.exe`；PowerShell 用 `$env:LOCALAPPDATA\...`。
- 完整文档与模板在 `references/`、`templates/`。**参数不确定先查注册表**，不要猜：
  - WordCraft：`wordcraft-cli commands --json`（685 条，含 params）
  - DeckCraft：`deckcraft-cli commands`、`deckcraft-cli describe <id>`
  - GridCraft：`gridcraft-cli commands --search X --json`、`gridcraft-cli functions --search X`
  - PdfCraft：`pdfcraft-cli tools`（217 个工具的 JSON Schema）

## 1. 四家语法不一样（最容易浪费时间的一步）

| 应用 | 最佳脚本写法 | 关键区别 |
|---|---|---|
| WordCraft | `run --script job.json`，脚本是**一个 JSON 对象**：`{file?, template?, commands:[{command,params}|id], save:[...]}` | `--cmd 'id={json}'` 也可；相对路径按脚本所在目录解析；`--save` 可重复写多格式 |
| DeckCraft | `run --cmd-file deck.commands.txt`，UTF-8 **一行一条** `id={json}` | 支持 `#` 注释；`--save out.pptx --export out.pdf`；`commands` 不查参数，`describe` 才查 |
| GridCraft | `run --script book.jsonl`，**一行一条** `id={json}`（不能多行 JSON） | 输出每步一行 JSON；`--out book.xlsx`；`--print A1:B3` 直接回显区域 |
| PdfCraft | `run --script steps.json --report`，脚本是 **JSON 数组** `[{tool,args},...]` | 状态只在**同一次脚本进程**里有效；`doc=1` 是会话内文档 id；`--report` 输出结构化结果 |

通用建议：**多步一律写脚本文件**，不要拼一长串 shell `--cmd`，避免引号/中文/换行转义问题。

## 2. 选谁做什么

```text
要 Word / 报告 / 合同 / 邮件合并 / 批注修订      → WordCraft
要 PPT / 汇报 / 从大纲出幻灯片 / 讲稿             → DeckCraft
要 Excel / 公式 / 透视表 / 图表 / 数据计算        → GridCraft
要改已有 PDF / 合并拆分 / 脱密 / 表单 / OCR / 归档 → PdfCraft
```

**跨应用黄金流向**：`GridCraft 算数据` → `WordCraft 写报告 / DeckCraft 做汇报` → `PdfCraft 做最终加工与安全处理`。
**中文 PDF 必须由 WordCraft / DeckCraft 导出**（PdfCraft 标准字体不能新增中文，见坑表）。

## 3. 五条实测可用的办公流水线

### A. 数据 → Excel 工作簿（GridCraft）

```bash
gridcraft-cli run --script book.jsonl --out report.xlsx
gridcraft-cli check report.xlsx --json     # 公式缓存值 + 往返保真校验
gridcraft-cli info report.xlsx --json
gridcraft-cli cat report.xlsx --range A1:F10 --formulas
```

`book.jsonl` 模板见 `templates/grid-workbook.jsonl`，实测覆盖：
多 sheet、`range.setValues`、公式填充、表格样式、冻结窗格、条件格式（dataBar）、数据校验（下拉）、原生图表、透视表、`file.exportPdf`。
- 列宽默认单位是**像素**，中文表头要用 `{"cols":"A:F","chars":16}`。
- `format:"Currency"` 会显示 `$`；人民币用 `code:"¥#,##0.00"`。
- 图表 range 只选“标签列 + 数值列”，不要把整张明细表塞进去。
- 透视表用 `insert.pivotTable`，`destination:"new"`，之后 `pivot.addField / pivot.refresh / pivot.list`。

### B. Markdown → Word 报告（WordCraft）

```bash
wordcraft-cli convert report.md report.docx         # 标题/列表/粗体/表格/引用都认
wordcraft-cli run --script polish.json --print      # 封面/页眉/页码/目录/严格校验
wordcraft-cli convert report.docx report.pdf
wordcraft-cli validate report.docx --json           # 结构完整性 (verdict: Pass)
wordcraft-cli render report.docx p1.png --page 1 --scale 1.2
```

实测可用的高级能力：
- **目录**：`references.toc {levels,title,pageNumbers,rightAlign,tabLeader,hyperlinks}`，页码自动算对（实测 1 页正文→目录页码 2）。
- **批注/修订**：先 `review.trackChanges {value:true}` 再改；`select.paragraph` + `review.newComment`；`convert out.docx out.pdf --markup` 生成带气泡的审阅版 PDF。
- **邮件合并**：`mailings.start {kind:"letters"}` → `mailings.recipients {path:"data.csv"}` → `mailings.insertField {field:"姓名"}` → `mailings.finish {path:"merged.docx"}`；实测 3 条记录自动分 3 页。
- **原生图表 / 图片**：`insert.chart`（column/bar/line/pie/...，中文与图例正常）、`insert.picture`。
- **文档比较**：`review.compare {"path":"new.docx","showIn":"new"}` 产出修订文档。
- 详细命令与坑见 `references/wordcraft.md`。

### C. 大纲/数据 → 演示文稿（DeckCraft）

```bash
deckcraft-cli run --cmd-file deck.commands.txt --save deck.pptx --export deck.pdf --print
deckcraft-cli render deck.pptx --all --scale 1 pages/     # 逐页 PNG，交付前必看
```

`deck.commands.txt` 模板见 `templates/deck.commands.txt`，实测覆盖：
`file.new {"blank":true}` → `design.theme` → `slide.new`（title/titleAndContent/titleOnly/sectionHeader）→ `insert.table` + `text.set {cell:[r,c]}` → `table.style` → `insert.chart` + `chart.options` → `slide.notes` → `transition.set` / `animation.add` → 导出 PPTX/PDF/备注 PDF/GIF。
- 最快路线：`slide.fromOutline {"text":"# 标题\n- 要点...","markdown":true}`（实测 3 个 `#` 标题 → 3 页）。
- 模板路线：`file.new {"template":"Quarterly"|"Briefing"|"Pitch"|...}`，先 `slide.inspect` 看 shape id，再用 `text.set {id,text}` 替换。
- 合法主题名只有 13 个（DeckCraft/Harbor/Ember/Meadow/Nocturne/Paper/Coral Reef/Slate/Grayscale/Ocean/Sunset/Forest/Berry），写错会静默忽略。
- 详细见 `references/deckcraft.md`。

### D. PDF 加工/脱密/表单/归档（PdfCraft）

```bash
pdfcraft-cli info in.pdf
pdfcraft-cli text in.pdf
pdfcraft-cli render in.pdf --page 1 --dpi 120 --out p1.png
pdfcraft-cli check in.pdf
pdfcraft-cli combine a.pdf b.pdf --out both.pdf
pdfcraft-cli extract in.pdf --pages 1,3-5 --out pick.pdf
pdfcraft-cli split in.pdf --every 10 --out-dir parts/
pdfcraft-cli audit suspect.pdf        # 发现假涂黑 exit 1；判退出码时别接管道
```

多步脚本（`run --script steps.json --report`）实测可做：
- **真脱密**：`doc_open` → `redact_mark {find:"1,238"}` → `redact_apply` → `doc_save` → 再 `audit`（exit 0，文本里该值消失）。
- **审阅/比对**：`comment_add {type:"highlight",find:"...",contents:"中文批注"}`、`doc_compare {doc:新版,other:旧版}`。
- **表单**：`form_add_field`（text/checkbox/combo/radio...）→ `form_fill` → `doc_save`；`form_fields` 复核。
- **归档**：`pdfa_convert {level:"2b"}` → `pdfa_verify`（实测从 2 个可修复项变为 compliant）；`accessibility_check`。
- **压缩/导出**：`doc_optimize / doc_reduce / doc_flatten / doc_export_office / doc_export_images / doc_export_text`。
- **改已有中文 PDF 文字**：用 `text_paragraphs` 取段号 → `text_edit {paragraph:N,text:"新中文段落"}`（实测成功且版式不破）；`text_replace` 常因字体子集 `missing_glyphs` 跳过，别优先用。
- 详细见 `references/pdfcraft.md`。

### E. 端到端组合（最像“AI 办公”）

```text
1. GridCraft 读入 CSV/明细 → 公式、透视表、图表 → report.xlsx + 关键数字
2. 用 `gridcraft-cli cat/eval` 取数 → 生成 Markdown 周报/月报
3. WordCraft: md → docx → 封面/目录/页眉 → pdf（中文正常）
4. DeckCraft: 同一份大纲 → 汇报 PPT + 备注版 PDF + GIF 预览
5. PdfCraft: 合并附件 → 加英文页码/水印 → 脱密审计 → PDF/A 归档/加密
6. 各端 render PNG 逐页看，WordCraft validate/strictReport，GridCraft check，PdfCraft check/audit
```

### F. 四件套交叉转换（文档↔PPT↔表格↔PDF）

四条主链路都已实测覆盖，**不是单条原生 convert，而是“提取结构 → 重建目标文件”**。一键脚本（纯本地标准库、不联网）：

```bash
PY=<skill目录>/scripts/office_convert.py
# 例如 ZCode：PY=~/.zcode/skills/artcraft/scripts/office_convert.py
python $PY docx2pptx  报告.docx  汇报.pptx --theme Harbor --pdf   # 文档 → 可编辑 PPT（含表格页）
python $PY pptx2docx  汇报.pptx  纪要.docx --images --pdf         # PPT → Word（要点/表格/图表数据/讲稿/截图附录）
python $PY xlsx2pptx  数据.xlsx  分析.pptx --theme Slate --pdf    # 表格 → PPT（数据表 + 原生图表）
python $PY xlsx2docx  数据.xlsx  报告.docx --pdf                  # 表格 → Word（保留货币/百分比显示）
python $PY docx2xlsx  报告.docx  表格集.xlsx                      # Word 表格 → Excel 多 sheet
python $PY pptx2xlsx  汇报.pptx  数据表集.xlsx                    # PPT 表格/图表 → Excel 多 sheet
python $PY pdf2docx   原件.pdf   可编辑.docx
python $PY pdf2pptx   手册.pdf   幻灯片.pptx
```

- 原生直转：Word/PPT/Excel → PDF；PDF → Word/PPT（PdfCraft `doc_export_office`）。
- 边界：**内容/结构保真，不是像素级版式保真**；长文→PPT 会分多页、表格默认节选、PPT 图表→Word 变成数据表、`--images` 才附幻灯片截图。细节、规则、无脚本手工链路见 [`references/cross-format.md`](references/cross-format.md)。
- 需要“版式完全不变”时只有视觉路线：每页先转 PNG 再整页嵌入目标文件（得到图片版，不可编辑）。

## 4. 自动化方式（按推荐顺序）

1. **脚本文件 + CLI（默认）**：一次进程跑完多步，可重复、可进 CI。复杂内容用 Python 生成 Markdown/JSONL/命令文件，再交给 CLI。
2. **MCP（长交互/工具调用）**：四家都带 `mcp` 子命令（stdio JSON-RPC）。实测初始化与 `tools/list` 均通：
   - WordCraft：`mcp --headless --automation-read-root DIR --automation-write-root DIR`（两 root 都必须给，19 个工具）
   - DeckCraft：`mcp --automation-read-root DIR --automation-write-root DIR`（25 个工具）
   - PdfCraft：`mcp --compact --automation-read-root DIR --automation-write-root DIR`（compact 17 个；完整 217 个）
   - GridCraft：`mcp`（0.20.0 **没有 `--headless` 参数**，默认无窗口；22 个工具）
3. **按需 MCP 桥接**：不想把 MCP 常驻注册进 Agent 时，用 `scripts/craft-mcp.mjs`（`node scripts/craft-mcp.mjs grid call evaluate_formula '{"formula":"=SUM(1,2,3)"}'`）。
4. **控制通道（只操作眼前 GUI 时）**：DeckCraft `mcp --connect PORT`、PdfCraft `pdfcraft-cli ui --control PORT ...`、WordCraft/GridCraft control 参数；只绑 localhost，token 不要写进命令行。
4. 批量循环：用 shell/Python 按文件循环，但**单个文件内的多步一定用一份脚本**；每次调用结束再 `info/check` 输出摘要，失败即停。

## 5. 交付纪律：产出必须回看

CLI 退出码 0 **不等于**内容正确；参数写错可能静默失效。最少做这三步：

```bash
# 1) 结构
wordcraft-cli info out.docx && wordcraft-cli validate out.docx --json
wordcraft-cli run --file out.docx --cmd file.strictReport --print   # 缺字/缺图会报
deckcraft-cli info out.pptx --json
gridcraft-cli check out.xlsx --json
pdfcraft-cli check out.pdf

# 2) 视觉
wordcraft-cli render out.docx page-1.png --page 1 --scale 1.2
deckcraft-cli render out.pptx --all --scale 1 pages/
pdfcraft-cli render out.pdf --page 1 --dpi 120 --out p1.png

# 3) 用 Read 工具真的看图（中文、溢出、空白页、遮挡），再交付
```

**重要渲染差异**：GridCraft 导出的 PDF 中文字体是**非嵌入 STSong-Light**，PdfCraft 的 `render` 不显示中文（看起来像丢字），但 `pdftoppm` 能正常显示，证明 PDF 本身有效。所以**检查 GridCraft PDF 请用 `pdftoppm -png -r 100 x.pdf out` 再读图**；WordCraft/DeckCraft 导出的中文 PDF 用 PdfCraft/自身 render 都正常。

## 6. 实测踩坑速查（v0.20–0.23）

| 坑 | 正确做法 |
|---|---|
| 旧文档里的 `C:\Program Files\...` | 实际在 `%LOCALAPPDATA%\Programs\ArtCraft\<App>\` |
| WordCraft `insert.coverPage` | 会插入 14 个固定空段；A4 长标题会把作者/日期挤到第 2 页。短标题可用；要可控就手写封面段 + `insert.pageBreak`（实测 2 页干净版） |
| WordCraft `design.watermark` | DOCX 里 VML 文本正确，但 0.21.0 的 PDF/PNG 渲染成字面 **DRAFT**。要 PDF 水印就别走它：用页眉文字或导出后 PdfCraft 加英文水印 |
| WordCraft `insert.table` 填格 | 最后一个格子之后再 `text.tab` 会自动**多建一行**；填完最后一格直接停 |
| WordCraft 表单控件 `developer.*` | 可创建但渲染粗糙、转 PDF 后表单字段数为 0；可填表单用 PdfCraft `form_*` |
| WordCraft `insert.hyperlink` / `table.cellFill` | 不存在；是 `insert.link` / `table.shading` |
| DeckCraft `file.new` 不带 blank | 默认带标题页；要精确控制从 `file.new {"blank":true}` 开始 |
| DeckCraft `format.set` / `format.fill` / `comments.add` / `slide.hidden` | 不存在；用 `format.fontDialog` 等单项、`shape.fill`、`comment.add`、`slide.hide` |
| DeckCraft 幻灯片数不对 | `info` 数一遍；主题名错误会静默回退 |
| GridCraft JSONL 写多行 JSON | 一行一条命令，否则解析报 `EOF while parsing` |
| GridCraft `home.freezePanes` | 不存在；是 `view.freezePanes` |
| GridCraft `home.formatCells` 的 `numFmt` 传对象 | 会报 invalid type；改用 `home.numberFormat` |
| GridCraft `--sample` 放 `info` | `--sample` 属于 `run`（`run --sample budget`），不属于 `info` |
| PdfCraft 分多次 `run` 用 `doc=1` | 每次新进程，状态不跨进程；多步写在同一份 `--script` |
| PdfCraft 添加中文文本 | `doc_watermark` / `doc_header_footer` / `page_add_text` / `doc_create from:text` 的标准字体只吃 WinAnsi，中文会报错；中文内容交给 WordCraft/DeckCraft 生成 |
| PdfCraft `text_replace` 没替换 | 看返回的 `skipped_by.missing_glyphs`；字体子集缺字就改用 `text_paragraphs`+`text_edit`，或回源 DOCX 改 |
| PdfCraft OCR 中文 | 内置 ocrs 只带 `en` 模型，Tesseract 未装；中文扫描件开箱 OCR 不可用 |
| 管道吞退出码 | 判 `pdfcraft-cli audit` 退出码时不要 `| head`，直接跑或重定向文件 |

## 7. 模板与深入参考

- 模板：`templates/word-report.md`、`templates/word-polish.json`、`templates/word-toc.json`、`templates/deck.commands.txt`、`templates/deck-outline.md`、`templates/grid-workbook.jsonl`、`templates/pdf-steps.json`
- 分应用手册：`references/wordcraft.md`、`references/deckcraft.md`、`references/gridcraft.md`、`references/pdfcraft.md`
- 交叉转换：`references/cross-format.md` + `scripts/office_convert.py`
- 全量 id 速查（离线）：`references/command-index.md`（Word 685 / Deck 331 / Grid 391 / Pdf 217）
- 集成/批处理/MCP：`references/integration.md`

## 8. 第一次接触清单

```bash
wordcraft-cli --version; deckcraft-cli --version; pdfcraft-cli --version; gridcraft-cli version
wordcraft-cli commands --json | head -30
deckcraft-cli describe slide.new
gridcraft-cli eval "=SUM(1,2,3)*2"             # → 12
pdfcraft-cli tools | head -30
```

需要精确参数时永远回到注册表（`commands/describe/tools`），本 skill 记录的是**已验证的工作流和坑**，不是替代注册表。

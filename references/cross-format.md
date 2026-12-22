# 四件套交叉转换（文档 ↔ 演示 ↔ 表格 ↔ PDF）

结论先说：**四条主链路都能覆盖，但不是“单条原生 convert”**。四家的原生格式边界是：
WordCraft 读文档、DeckCraft 读演示、GridCraft 读表格、PdfCraft 读 PDF；跨格式靠「**提取统一中间结构 → 重建目标文件**」。
本 skill 的 `scripts/office_convert.py` 已把常用 8 条链路封装成一条命令（纯本地、只用 Python 标准库、不联网）。

## 1. 覆盖矩阵（已实测）

| 方向 | 是否覆盖 | 实现 | 实测样例 |
|---|---|---|---|
| Word 文档 → PPT | ✅ | `docx2pptx`：WordCraft `convert docx→md` → 解析标题/段落/列表/表格 → DeckCraft `slide.new` + `insert.table` | `report-final.docx` → 5 页 PPT（封面 + 4 节，含表格页） |
| PPT → Word 文档 | ✅ | `pptx2docx`：DeckCraft `slide.inspect` → 标题/要点/表格/图表数据/讲稿 → Markdown → WordCraft `convert md→docx`；可选追加每页截图 | `deck-rich.pptx` → Word：正文 + 表格 + 图表数据表 + 讲稿 + 6 页截图附录 |
| Excel 表格 → PPT | ✅ | `xlsx2pptx`：GridCraft `cat --csv` 取显示值做表格 + `sheet.read` 取原值做 DeckCraft 原生图表 | `sales.xlsx` → 5 页：封面 + 2 表 + 2 图 |
| Excel 表格 → Word 文档 | ✅ | `xlsx2docx`：GridCraft `cat --csv`（保留货币/百分比显示格式）→ Markdown 表格 → WordCraft `convert` | `sales.xlsx` → Word：2 个工作表表格 |
| Word 表格 → Excel | ✅ | `docx2xlsx`：WordCraft `convert docx→md` → 抽取全部 Markdown 表格 → GridCraft 逐表建 sheet | `report.docx` → 1 个 `Table1` sheet（5×4） |
| PPT 表格/图表 → Excel | ✅ | `pptx2xlsx`：`slide.inspect` → table cells / chart series → GridCraft 多 sheet | `deck.pptx` → `关键指标` + `季度收入与利润趋势_chart` |
| PDF → Word | ✅（原生） | PdfCraft `doc_export_office`（`.docx`）；本脚本封装 `pdf2docx` | `report.pdf` → `pdf2doc.docx` |
| PDF → PPT | ✅（原生） | PdfCraft `doc_export_office`（`.pptx`，每页一页幻灯片） | `deck.pdf` → `pdf2deck.pptx` |
| Word/PPT/Excel → PDF | ✅（原生） | WordCraft `convert/exportPdf`、DeckCraft `--export`/`file.export`、GridCraft `file.exportPdf` | 均实测 |
| PPT → PDF（备注版/讲义版） | ✅ | DeckCraft `file.export {layout:"notes"|"handouts"}` | 6 页备注版 A4 |
| PDF → Excel | ⚠ 间接 | PdfCraft 抽文本/表格文本 → 人工/脚本清洗 → GridCraft 建表；无高保真原生表格识别 | 不做自动承诺 |

## 2. 一键脚本用法

```bash
PY=<skill目录>/scripts/office_convert.py
# 例如 ZCode：python ~/.zcode/skills/artcraft/scripts/office_convert.py ...
# 或先 cd 到 skill 根目录：python scripts/office_convert.py ...

python $PY docx2pptx  报告.docx  汇报.pptx --theme Harbor --pdf
python $PY pptx2docx  汇报.pptx  会议纪要.docx --images --pdf
python $PY xlsx2pptx  数据.xlsx  经营分析.pptx --theme Slate --pdf
python $PY xlsx2docx  数据.xlsx  数据报告.docx --pdf
python $PY docx2xlsx  报告.docx  表格集.xlsx
python $PY pptx2xlsx  汇报.pptx  数据表集.xlsx
python $PY pdf2docx   原件.pdf   可编辑.docx
python $PY pdf2pptx   手册.pdf   幻灯片.pptx
```

常用选项：
- `docx2pptx`：`--theme`（13 个合法主题名）、`--pdf`
- `pptx2docx`：`--images`（附录附幻灯片 PNG）、`--no-notes`（不带讲稿）、`--pdf`
- `xlsx2pptx`：`--sheet NAME`（只转一个表）、`--max-rows N`（默认 12）、`--theme`、`--pdf`
- `xlsx2docx`：`--sheet NAME`、`--max-rows N`（默认 60）、`--pdf`
- 依赖：Python 3.9+；CLI 默认识别 `%LOCALAPPDATA%\Programs\ArtCraft\<App>\`；也可用环境变量 `ARTCRAFT_WORD_CLI` / `ARTCRAFT_DECK_CLI` / `ARTCRAFT_GRID_CLI` / `ARTCRAFT_PDF_CLI` 指向 exe。
- 无 Python 时：Agent 仍可用 `references/` 里的原始 CLI 流程手工完成同样的事（见第 4 节）。

## 3. 各链路的转换规则（脚本实际做的事）

### docx2pptx（内容可编辑）
1. `wordcraft-cli convert in.docx tmp.md`（标题、列表、粗体、表格、引用都保留为 Markdown）。
2. 解析：第一个非空 `#` 作为封面标题；其后到第一个章节标题前的文字合并为副标题；若存在 `##`，每个 `##` 一节；否则后续每个 `#` 一节。
3. 每节文字 → `titleAndContent` 页（每页最多 8 条，超出加“（续）”）；表格 → 单独 `titleOnly` 页 + `insert.table` + `text.set {cell:[r,c]}` + `table.style medium2-accent1`。
4. 大表默认节选 **前 13 行 × 前 8 列**，标题注明总行/列；需要完整表请用 `docx2xlsx` 或原文档。
5. 输出 `pptx`；`--pdf` 时同一次 `deckcraft-cli run --save ... --export ...pdf` 导出 PDF。

### pptx2docx（内容可编辑）
1. `deckcraft-cli info in.pptx` 得到页数；一次 `run --in ... --cmd slide.inspect={index:i}` 批量取每页结构。
2. 第 1 页若为 `Title Slide` → 文档 `# 标题` + 副标题；其余页 `## 标题`。
3. 形状映射：
   - 文本框/内容占位符 → `- 要点`
   - `table` → Markdown 表格
   - `chart` → 用 `categories + series` 重建 Markdown 数据表（标注图表标题）
   - 图片 → `*[图片]*`（要保留画面用 `--images` 在文末追加幻灯片 PNG 附录）
4. 讲稿（`slide.notes`）→ 每节末尾引用块 `> 讲稿：...`（`--no-notes` 关闭）。
5. 产物 `docx`；`--pdf` 同步 WordCraft 转 PDF。

### xlsx2pptx（表格页 + 原生图表）
1. `gridcraft-cli info --json` 获取工作表清单与 `usedRange`。
2. 每个表：
   - 表格页：`gridcraft-cli cat --sheet S --range R --csv` 取**显示文本**（货币符号、百分比、千分位都保留）→ DeckCraft 表格页（默认最多 12 行 × 8 列）。
   - 图表页：`sheet.read` 取原值；只取「从 A 列起第一个连续非空列块」里的数值列；剔除量级明显不在同一尺度的列（总和 < 最大列 10%，避免把单价/数量和销售额混画）；1–3 个系列；类别 >6 用横向 `bar`，否则 `column`；自动设图表标题/图例/数值标签/网格线。
3. 输出封面 + 每表（数据表页 + 图表页）；`--sheet` 可只转一个表。

### xlsx2docx
1. 每表用 `cat --csv` 取显示文本（实测 `¥11,680.00`、`38.6%` 原样保留）；
2. 转 Markdown 表格 → WordCraft DOCX；超过 `--max-rows` 截断并加注说明；空表标“（空工作表）”。

### docx2xlsx / pptx2xlsx
- `docx2xlsx`：抽取全部 Markdown 表格，逐表一个 sheet（`Table1...`），首行加粗+蓝底白字+表格样式+列宽；无表格时生成 `文档内容` 兜底 sheet（类型/内容）。
- `pptx2xlsx`：抽取每页 `table` 与 `chart`，sheet 名取幻灯片标题（超 31 字符/重名自动处理）；无表无图时生成 `幻灯片内容` 兜底 sheet（页/标题/正文/备注）。

## 4. 不依赖脚本时的原始 CLI 链路（Agent 可直接执行）

```bash
# Word -> PPT（内容骨架）
wordcraft-cli convert in.docx outline.md
# 读 outline.md 的 #/##/-/表格，按 templates/deck.commands.txt 生成 slide.new / insert.table 命令文件
deckcraft-cli run --cmd-file deck.commands.txt --save out.pptx --export out.pdf

# PPT -> Word
deckcraft-cli run --in in.pptx --cmd 'document.inspect' --print
deckcraft-cli run --in in.pptx --cmd 'slide.inspect={"index":0}' --cmd 'slide.inspect={"index":1}' --print
# 按返回的 shapes[].text/table.cells/chart/notes 写 Markdown，再：
wordcraft-cli convert from-pptx.md out.docx

# Excel -> Word（表格）
gridcraft-cli info in.xlsx --json
gridcraft-cli cat in.xlsx --sheet Sheet1 --range A1:F9 --csv > table.csv
# 把 CSV 转成 Markdown 表格写入 report.md，再：
wordcraft-cli convert report.md out.docx

# Excel -> PPT
gridcraft-cli info in.xlsx --json
gridcraft-cli cat in.xlsx --sheet Sheet1 --range A1:F9 --csv
gridcraft-cli run --in in.xlsx --cmd 'sheet.read={"sheet":"Sheet1","range":"A1:F9"}' --print A1:F9
# 用显示值写 insert.table，用原值写 insert.chart，再 deckcraft-cli run --cmd-file ...

# PDF -> Word / PPT
pdfcraft-cli run --script pdf2office.json --report
# pdf2office.json:
# [{"tool":"doc_open","args":{"path":"E:/work/in.pdf"}},
#  {"tool":"doc_export_office","args":{"doc":1,"path":"E:/work/out.docx"}}]
```

## 5. 保真度与边界（必须知道的实话）

- **内容/结构保真 ≠ 版式保真**：以上都是「提取内容重新排版」。字体、母版、分栏、页眉页脚、SmartArt、公式、批注/修订、合并单元格样式、条件格式、透视表、动画时间轴等**不会逐像素保留**。
- **Word→PPT**：长段落会变成 bullet，长文档可能多页；表格只节选前 13×8；图片不嵌入（需要版式可走“截图路线”）。
- **PPT→Word**：图表保留数据表而非图形；图片默认仅标 `[图片]`；选 `--images` 才在文末附每页截图（6 页实测 4 页 Word：正文 2 页 + 截图 2 页）。讲稿保留。
- **Excel→PPT**：表格页默认节选前 12 行×8 列；图表用启发式选数值列（同量级系列）；复杂透视/多区表格可能跨块，请用 `--sheet` 或先整理成单块数据区。公式值以 `sheet.read` 计算结果为准（缓存值需正确）。
- **Excel→Word**：默认最多 60 行/表；保留显示格式（货币/百分比）；不包含图表对象。
- **docx/pptx→Excel**：只抽表格/chart 数据，不做合并单元格/格式完整映射；适合把文档里的表拿到表格里继续算。
- **PDF→Office**：PdfCraft `doc_export_office` 是文本重建，实测 PDF→MD 表格可能多出空列；复杂版式必须人工复核。PDF→PPT 是一页一张幻灯片（文本+基本布局），不是母版级还原。
- **完全保真/像素级**：只能走“每页转图片再嵌入”的视觉路线（Word 页 → PNG → PPT 全幅图片；PPT 每页 → PNG → Word 图片），得到的是不可编辑的图片版，但版式不变。优先用内容重构版，确需版式时再走视觉路线。
- 所有转换后请按主 skill 的验收纪律执行：`deckcraft info/render`、`wordcraft info/validate/render`、`gridcraft check/info`、`pdfcraft check`，并实际看图。

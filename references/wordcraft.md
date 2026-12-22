# WordCraft 0.21.0 深度参考

程序：`%LOCALAPPDATA%\Programs\ArtCraft\WordCraft\wordcraft-cli.exe`（已在用户 PATH）
命令总数：**685**。查询：`wordcraft-cli commands --json`（每项含 `id/label/location/mutates/params/shortcut`）。**没有 `describe` 子命令**。

## 1. CLI 入口

```text
convert <in> <out> [--markup] [--update-fields] [--strict] [--format wordml2003|flatopc]
        支持：docx / doc(只读) / pdf / odt / rtf / html / md / tex / txt / json / png / xml
info <file>            页数、字数、段落、属性 JSON
text <file>            纯文本
inspect <file>         结构 JSON（blocks / sections / parts / comments / selection…）
render <file> <out.png> [--page N] [--scale S] [--strict]
validate <file> [--json]   结构完整性；exit 0 通过，1 失败，2 未完成，3 用法/IO
run [--file F | --template T] [--script FILE|-] [--cmd 'id={json}' ...]
    [--save OUT ...] [--page N] [--scale S] [--print] [--author NAME]
commands [--json]
parity [--markdown]
mcp [--automation-read-root DIR --automation-write-root DIR] [--headless] [--when-closed ...] [--author NAME]
zotero <command> <file> ...   （需 Zotero 在跑）
```

`run --script job.json` 结构：

```json
{
  "file": "existing.docx",
  "commands": [
    {"command": "caret.docEnd"},
    {"command": "text.insert", "params": {"text": "追加内容", "paragraphs": true}}
  ],
  "save": ["out.docx", "out.pdf", "out.html"]
}
```

- `file` 与 `template` 可省略（空白文档）；脚本内相对路径按**脚本所在目录**解析。
- `save` 按扩展名识别格式，可多输出；`run --save` 可再追加输出。
- `--author NAME` 决定批注/修订作者；`--print` 打印每步游标/结果，便于排查。
- 编辑器 UI 的 `view.*`、`window.*`、`draw.*`、朗读类命令对 headless 办公无意义，忽略即可。

## 2. 命令地图（按用途）

### 文件/属性/导出
`file.new {template: blank|sample|letter|resume|report}`、`file.open`、`file.save`、`file.saveAs`、`file.close`、`file.info`、`file.properties {title,subject,author,keywords,comments,category,custom}`、`file.exportPdf {path,markup?,strict?}`、`file.exportPng {path,page?,scale?,markup?,strict?}`、`file.strictReport`、`file.encrypt {password}`、`file.protect {mode:none|readOnly|comments|trackedChanges}`、`review.restrict`。

> `validate` 是 CLI 子命令，不是 `file.validate` 命令。

### 文本与编辑
`text.insert {text, paragraphs?, raw?}`（`paragraphs:true` 每个 `\n` 一段；默认 false 时 `\n` 只是换行）、`text.newParagraph`、`text.lineBreak`、`text.tab`、`text.pageBreak`、`insert.pageBreak`、`insert.blankPage`、`text.delete`、`caret.docStart/docEnd/goto…`、`edit.goto {page|bookmark|paragraph}`（paragraph 1 基）、`select.paragraph/word/sentence/all`、`edit.find`、`edit.findNext/Previous`、`edit.replaceAll`、`edit.findReplace`、`edit.pasteSpecial`、`edit.copy/cut/paste`。

### 段落/样式/字体
`para.style {style}`、`para.heading1/2/3`、`para.normal`、`para.alignLeft/Center/Right/justify`、`para.spacing {before,after}`、`para.indent/outdent`、`para.lineSpacing {lines|pt,at?}`、`para.bullets/numbering`、`para.keepNext/keepLines`、`styles.create/modify/list/apply`、`format.bold/italic/underline/color/size/font/highlight/shading/clear`、`format.fontDialog {family,size,bold,italic,color,...}`、`design.theme`、`design.themeFonts/themeColors`、`design.watermark`（见坑）、`design.pageBorders`、`design.pageColor`。

### 页面/分节/页眉页脚
`layout.margins {preset|top,bottom,left,right}`、`layout.orientation {value:portrait|landscape}`、`layout.size {name|width,height}`、`layout.columns {count,space}`、`layout.break {kind:page|column|nextPage|continuous|evenPage|oddPage}`、`layout.pageSetup`、`insert.header {text,preset}`、`insert.footer {text,preset}`、`insert.pageNumber {position:top|bottom|current,align,format:"x of y"}`、`insert.createHeader/Footer`、`insert.removeHeader/Footer`、`layout.differentFirstPage`、`layout.pageNumberFormat`。

### 插入对象
`insert.table {rows,cols,style?}`、`table.fromText {separator,columns}`、`insert.picture {path|data,width?,alt?}`、`insert.chart {type,categories?,series?,title?,legend?,dataLabels?,width?,height?}`、`insert.textFromFile {path}`、`insert.link`、`insert.bookmark {name}`、`insert.crossReference {to,target,show?}`、`insert.field {instr,result?}`、`insert.dateField`、`insert.pageField`、`insert.symbol`、`insert.equation`、`insert.textBox`、`insert.shape`、`insert.smartArt`、`insert.dropCap`、`insert.wordArt`、`insert.signatureLine`、`insert.horizontalLine`。

### 表格
`table.insertRowAbove/Below`、`table.insertColumnLeft/Right`、`table.deleteRow/Column/Table`、`table.merge/split`、`table.style {style}`、`table.shading {color}`、`table.borders {kind,width?,color?}`、`table.cellAlign {value:topLeft|topCenter|...|bottomRight}`、`table.cellMargins`、`table.autofit {mode:contents|window|fixed}`、`table.columnWidth {width}`、`table.rowHeight`、`table.repeatHeader`、`table.sort {column,descending,header}`、`table.formula {formula:"=SUM(ABOVE)"}`、`table.toText`、`table.selectTable/Row/Column/Cell`。

**实测填表法**：`insert.table` 后光标自动进第一格 → `text.insert` → `text.tab` 跳到下一格 → 循环；**最后一格填完不要再按 `text.tab`**，否则会多建一行。随后 `table.selectTable` 可整表设样式/底纹/对齐。

### 引用/目录/脚注
`references.toc {levels?,title?,pageNumbers?,rightAlign?,tabLeader?:dot|hyphen|underscore|none,hyperlinks?}`、`references.updateToc`、`references.updateFields {all?}`、`references.footnote {text,mark?}`、`references.endnote`、`references.caption {label,text,position}`、`references.tableOfFigures`、`references.sources {add|remove|import}`、`references.citation {tag|source,pages}`、`references.bibliography`、`references.index`、`references.tableOfAuthorities`。

**实测目录**：在文档开头先 `insert.pageBreak` 制造封面/目录页，再 `caret.docStart` → `references.toc`；之后正文页码自动出现在目录中（1 页正文→页码 2）。

### 审阅/批注/修订/比较
`review.trackChanges {value:true|false}`、`review.newComment {text}`（作用于当前选区/段）、`review.reply {id,text}`、`review.comments`、`review.editComment/deleteComment/resolveComment`、`review.changes`、`review.acceptAll {stopTracking?}`、`review.rejectAll {stopTracking?}`、`review.accept/reject`、`review.nextChange/previousChange`、`review.compare {path|text,original?,author,showIn:"original|revised|new",level:"word|character",formatting?}`、`review.combine`、`review.wordCount`、`review.issues/suggestions`、`review.spelling`。

**实测审阅版 PDF**：`wordcraft-cli convert out.docx out-markup.pdf --markup` —— 修订插入显示彩色下划线/边框，批注显示在页边气泡。`review.compare` 实测能把修订版合成到新文档并输出 `changes:4`。

### 邮件合并
`mailings.start {kind:letters|emails|envelopes|labels|directory|normal}`、`mailings.recipients {path|csv|data,sheet?,encoding?,headers?,rows?,fields?}`（支持 `.csv/.tsv/.txt` 和 `.xlsx/.xlsm/.xls/.ods`；中文 CSV 建议 UTF-8 BOM）、`mailings.insertField {field}`、`mailings.preview`、`mailings.first/next/previous/last/goToRecord`、`mailings.filterRecipients/sortRecipients`、`mailings.checkErrors`、`mailings.finish {path?,records:"all"|"current",from?,to?}`、`mailings.printDocuments`、`mailings.envelopes {delivery,return?,size?}`、`mailings.labels {product,fromRecipients?}`。

**实测**：3 行 CSV + 2 个字段 → `mailings.finish` 产出 3 页合并文档；`mailings.checkErrors` 返回 `{"ok":true,"records":3,"unknownFields":[]}`。

### 设计/主题/水印
`design.theme {name}`、`design.themes`（列可选）、`design.themeFonts`、`design.themeColors`、`design.styleSet`、`design.paragraphSpacing`、`design.watermark {text,diagonal,color}`。
⚠ 0.21.0 `design.watermark` 写入 DOCX 的 VML 字段 `string="内部资料"` 是对的，但其自带 PDF/PNG 导出会把水印画成 **DRAFT**。若交付 PDF：改用页眉文字（如“内部资料 · 请勿外传”）或导出后用 PdfCraft 加英文水印；中文水印图可用背景图方案。

### 表单/控件（谨慎）
`developer.richText/plainText/picture/checkBox/comboBox/dropDown/datePicker/repeatingSection/control`、`developer.properties {control,title,tag,placeholder,items,...}`、`developer.toggleCheckBox/chooseItem/setDate/removeControl`。
⚠ 实测在 0.21.0 生成控件后 `render` 呈现较粗糙（下拉显示 “Pick an option.” 占位），导出 PDF 后 `pdfcraft-cli info` 的 `fields=0`。需要**可填写 PDF 表单**请用 PdfCraft `form_add_field` + `form_fill`（见 pdfcraft.md）。

### Agent / 文档 API 命令
`document.inspect {text?}`、`document.text`、`document.paragraph {path,story?}`、`document.layout`、`document.selection`、`document.setText {text}`、`file.closeDocument`。适合脚本里读取当前状态/做 diff。

## 3. 实测工作流

### 工作流 1：Markdown 报告 → 精美 DOCX/PDF

```bash
wordcraft-cli convert report.md report.docx
wordcraft-cli convert report.docx report.pdf
```

`report.md` 写法（详见 `templates/word-report.md`）：
- `# / ##` → 标题样式；`- ` → 项目符号；`1. ` → 编号；`**粗体**`、`*斜体*`、`` `code` ``、`| 表格 |`（表头底纹正常）；`> 引用` 只变成斜体段落（不是引用框）。
- 中文正常、A4、默认 1 页可容纳约一页报告；`report.docx` 实测 36 段/266 字/1 页，`render` 清晰，PDF Producer=WordCraft、tagged=true。

### 工作流 2：封面 + 页眉 + 页码（两种）

**A. 内置封面（仅建议短标题）**：
```json
{"commands":[
 {"command":"caret.docStart"},
 {"command":"insert.coverPage","params":{"title":"2026 Q1 经营分析","subtitle":"数据部","author":"2026 年 4 月"}},
 {"command":"insert.header","params":{"text":"内部资料 · 请勿外传"}},
 {"command":"insert.pageNumber","params":{"position":"bottom","align":"center","format":"x of y"}}
]}
```
⚠ `insert.coverPage` 固定插入 14 个空段（7 个在标题前、13 个在副标题后），A4 上 44pt 大标题若换行，作者/日期会被推到第 2 页。旧版“删第 1 段”只适用于短标题；不要依赖。

**B. 手工封面（长标题推荐，实测 2 页干净）**：
```json
{"file":"report.docx","commands":[
 {"command":"caret.docStart"},
 {"command":"text.insert","params":{"text":"2026 年第一季度经营分析报告\n财务与运营联合发布\n\n数据部 · 2026 年 4 月","paragraphs":true}},
 {"command":"insert.pageBreak"},
 {"command":"edit.goto","params":{"paragraph":1}},
 {"command":"select.paragraph"},
 {"command":"para.style","params":{"style":"Title"}},
 {"command":"edit.goto","params":{"paragraph":2}},
 {"command":"select.paragraph"},
 {"command":"para.style","params":{"style":"Subtitle"}},
 {"command":"edit.goto","params":{"paragraph":4}},
 {"command":"select.paragraph"},
 {"command":"para.style","params":{"style":"Normal"}},
 {"command":"insert.header","params":{"text":"内部资料 · 请勿外传"}},
 {"command":"insert.pageNumber","params":{"position":"bottom","align":"center","format":"x of y"}}
],"save":["report-final.docx","report-final.pdf"]}
```
结果：封面 1 页 + 正文 1 页，页眉/页码“Page 1 of 2 / 2 of 2”。

### 工作流 3：目录页

```json
{"file":"report.docx","commands":[
 {"command":"insert.pageBreak"},
 {"command":"caret.docStart"},
 {"command":"references.toc","params":{"levels":3,"title":"目录","pageNumbers":true,"rightAlign":true,"tabLeader":"dot","hyperlinks":true}},
 {"command":"insert.pageNumber","params":{"position":"bottom","align":"center","format":"x of y"}}
],"save":["report-toc.docx","report-toc.pdf"]}
```
实测目录列出 5 个标题，正文页码 2，目录页 Page 1 of 2，正文 Page 2 of 2。

### 工作流 4：修订 + 批注 + 审阅版 PDF

```json
{"file":"report.docx","commands":[
 {"command":"review.trackChanges","params":{"value":true}},
 {"command":"caret.docEnd"},
 {"command":"text.insert","params":{"text":"\n补充说明：以上数据已经财务负责人复核。","paragraphs":true}},
 {"command":"select.paragraph"},
 {"command":"review.newComment","params":{"text":"请确认复核人姓名与日期。"}}
],"save":["report-review.docx"]}
```
再 `wordcraft-cli convert report-review.docx report-review-markup.pdf --markup`。
实测：`review.comments` 返回 1 条中文批注；`review.changes` 返回插入修订；markup PDF 页面可见批注气泡。

### 工作流 5：邮件合并

CSV（UTF-8 BOM）：`姓名,公司,金额`

```json
{"commands":[
 {"command":"file.new","params":{"template":"blank"}},
 {"command":"mailings.start","params":{"kind":"letters"}},
 {"command":"mailings.recipients","params":{"path":"E:/work/recipients.csv"}},
 {"command":"text.insert","params":{"text":"尊敬的 "}},
 {"command":"mailings.insertField","params":{"field":"姓名"}},
 {"command":"text.insert","params":{"text":"：","paragraphs":false}},
 {"command":"text.newParagraph"},
 {"command":"text.insert","params":{"text":"贵公司本季度采购金额为 "}},
 {"command":"mailings.insertField","params":{"field":"金额"}},
 {"command":"text.insert","params":{"text":" 元，感谢支持。"}},
 {"command":"mailings.checkErrors"},
 {"command":"mailings.finish","params":{"path":"E:/work/merged.docx","records":"all"}}
],"save":["E:/work/merge-template.docx"]}
```
实测 3 条记录 → 3 页，每人一页；字段插入点即光标位置。

### 工作流 6：原生图表 / 图片

```json
{"commands":[
 {"command":"file.new","params":{"template":"blank"}},
 {"command":"text.insert","params":{"text":"销售趋势分析","paragraphs":true}},
 {"command":"insert.chart","params":{"type":"column","title":"季度收入与利润","data":{"categories":["Q1","Q2","Q3","Q4"],"series":[{"name":"收入","values":[1101,1180,1238,1300]},{"name":"利润","values":[188,201,216,230]}]},"legend":"bottom","dataLabels":true,"width":420,"height":260}},
 {"command":"insert.picture","params":{"path":"E:/work/cover.png","width":420,"alt":"说明"}}
],"save":["out.docx","out.pdf"]}
```
实测图表中文标题/图例/数据标签正常；图片以 media 内嵌，`file.strictReport` 通过（无缺字缺图）。

### 工作流 7：校验与回看

```bash
wordcraft-cli info out.docx                     # pages/paragraphs/words/properties
wordcraft-cli inspect out.docx                  # 全结构 JSON
wordcraft-cli validate out.docx --json          # verdict Pass, checks_run 列表
wordcraft-cli run --file out.docx --cmd file.strictReport --print
wordcraft-cli render out.docx p1.png --page 1 --scale 1.2
wordcraft-cli convert out.docx out.pdf --strict # 缺字/缺图直接 exit 3 不写文件
```

## 4. 其它格式转换与备注

- `convert` 支持 `docx/doc/pdf/odt/rtf/html/md/tex/txt/json/png/xml`；`--markup` 将批注/修订印到 PDF/PNG，HTML/MD/TXT 给批注列表；`--update-fields` 刷新域；`--strict` 仅对 pdf/png 输出。
- Markdown 转换实测 HTML/MD/TXT 正常（`report.html 3.6K`、`report.md 1.1K`、`report.txt 1K`）。
- 密码保护：`--password-file` / `WORDCRAFT_PASSWORD` 比命令行明文安全；`file.encrypt {password}` 加密保存，`file.save {password}` 可设保存密码。
- 默认纸张跟随系统区域（本机 A4）；跨机一致可设 `WORDCRAFT_REGION=en-US`。

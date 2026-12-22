# GridCraft 0.20.0 深度参考

程序：`%LOCALAPPDATA%\Programs\ArtCraft\GridCraft\gridcraft-cli.exe`
规模：**391 条命令**、**516 个函数**（14 类）。查询：`gridcraft-cli commands --json`、`gridcraft-cli commands --search chart`、`gridcraft-cli functions --search X --category Y`。

## 1. CLI 入口

```text
info <file> [--json]                  sheets / used ranges / tables / charts / names
convert <in> <out> [--sheet NAME]     xlsx/csv/tsv/json/html/pdf（按扩展名）
eval <formula> [--in FILE] [--sheet S] [--cell A1] [--json]
cat <file> [--range A1:D20] [--sheet S] [--formulas] [--csv]
check <file-or-dir>... [--json] [--tolerance 1e-9] [--max-report N]
                                     缓存值校验 + XLSX 往返保真；有差异 exit 1
run [--in FILE | --sample NAME] [--cmd 'id={json}']... [--script FILE.jsonl]
    [--out FILE] [--print RANGE] [--quiet]
commands [--json] [--search X]
functions [--json] [--search X] [--category C]
mcp [--connect PORT] [--in FILE | --sample NAME]   # 默认无窗口（见集成文档）
send <port> <method> [json]          # 控制通道
sandbox-check [--read PATH]... [--exec PATH]... [-- PROGRAM ARGS...]
version
```

**脚本语法硬规则**：`--script` 是 **JSONL**，一行一条 `id={json}` 或 `{"command":"id","params":{...}}`；空行/`#`/`//` 注释跳过；**无法解析跨行 JSON**。`run` 每步打印一行 JSON 结果；`--out` 保存；`--print A1:B5` 回显区域。

样本工作簿：`run --sample budget|sales|grades`（`--sample` 只在 `run` 上；`info --sample` 会报 unknown option）。

## 2. 命令地图（按前缀）

### file（13）
`file.new {sample?}`、`file.open {path|name,base64,password?,modifyPassword?,csvAsText?}`、`file.save {path?}`、`file.saveAs {path}`、`file.close`、`file.exportCsv {path,sheet?,values?}`、`file.exportHtml {path}`、`file.exportPdf {path?,sheets?:active|all,range?,fitToPage?}`、`file.properties {title,subject,author,company,keywords,description}`、`file.options`、`file.print/printPreview`。
`.xlsx` 默认；保存到 `.csv/.tsv/.json/.html/.pdf` 按扩展名导出。

### 编辑/选区/填充
`cell.set {cell,input,sheet?,array?}`、`cell.get`、`cell.toggleCheckbox`、`range.setValues {range,values,parse?}`、`range.fill {range,input}`、`selection.*`、`edit.goTo`、`edit.autoFill {source,target,mode?:series|alternate|copy|formats|values|extend|days|weekdays|months|years|linearTrend|growthTrend}`、`edit.fillSeries {range,direction,type,step,stop,dateUnit}`、`edit.flashFill`、`edit.find/replace`、`edit.pasteSpecial {what,operation,skipBlanks,transpose,link}`、`edit.clearContents/clearFormats/clearAll`。
- `range.setValues` 的字符串以 `=` 开头当公式；`parse:true`（默认）会把 `"05.04.2026"` 解析成日期、`"2.500"` 解析成数字；要原样文本用 `parse:false`（实测中文/日期串原样保留）。

### 格式（home）
`home.bold/italic/underline/fontName/fontSize/fontColor/fillColor`、`home.numberFormat {range?,format?:General|Number|Currency|Accounting|Short Date|Long Date|Time|Percentage|Fraction|Scientific|Text|code?}`、`home.formatCells {range,style}`、`home.cellStyle {range,name}`、`home.borders {range,preset,style,color}`、`home.alignLeft/Center/Right/Top/Middle/Bottom`、`home.wrapText`、`home.mergeCenter/mergeCells/unmergeCells`、`home.columnWidth {sheet?,cols?,width?(px)|chars?}`、`home.rowHeight {sheet?,rows?,height?(px)|points?}`、`home.autofitColumnWidth/autofitRowHeight`、`home.insertSheet/deleteSheet`、`home.formatAsTable {range,style,header?}`、`home.conditionalFormat {range,rule}`、`home.clearRules/manageRules`。

- **列宽默认是像素**：`{"cols":"A:F","width":16}` 只有 16px（中文表头会被截成 `##` 或丢字）；用 `{"cols":"A:F","chars":16}`。
- `format:"Currency"` 使用区域货币符号（本机显示 `$`）；人民币用 `code:"¥#,##0.00"`（实测显示 `¥12,345.60`）；百分比 `code:"0.0%"`。
- `home.formatCells` 的 `numFmt` 传对象会报 `invalid type: map, expected a string`；数字格式优先用 `home.numberFormat`。
- 条件格式 `rule.type`：`dataBar`、`colorScale`、`iconSet`、`cellIs`、`containsText`、`duplicate`、`top10`、`aboveAverage`、`formula` 等；实测 dataBar 成功（`{"type":"dataBar","color":"#2E75B6"}`）。

### sheet / 视图 / 打印
`sheet.rename {sheet?|name}`、`sheet.activate {sheet:index|name}`、`sheet.read`、`sheet.moveColumns/tabColor/hide/unhide/next/previous`。
`view.freezePanes {sheet?,cell?}`（**不是 `home.freezePanes`**；`{"cell":"A2"}` 冻结首行，实测返回 `freeze:[1,0]`）、`view.freezeTopRow/FirstColumn/unfreezePanes`、`view.gridlines/headings/showZeros/zoom`。
`pageLayout.orientation/size/margins/printArea/printTitles/scaleToFit/headerFooter/pageSetup`。

### 表格/图表/图片/透视表
- `insert.table {range?,header?,style?,name?}` / `home.formatAsTable`：实测 `TableStyleMedium2`、表名 `SalesTable`，`info` 显示 columns/range/style。
- `insert.chart {range?,type?:column|bar|line|pie|doughnut|area|scatter|bubble|radar|combo|histogram|waterfall|funnel|treemap|sunburst|boxWhisker|stock,subtype?,title?,at?:"H2",width?,height?}`。
  `chart.set/changeType/addElement/quickLayout/changeColors/selectData/setValuesRange/formatSelection/delete/move`。
  ⚠ 图表 `range` 只包含**标签列 + 数值列**；把整张 6 列明细表传给 `insert.chart` 会把每个数值列都当成系列（实测 5 个系列）。先做一张 `区域|销售额` 小汇总表再画。
- `insert.pivotTable {source?,destination?:"new"|"Sheet!H3",name?,rows?,columns?,values?:[field|{field,func,name}],filters?,replace?}` → `{id,name,sheet,anchor,fields}`；后续 `pivot.addField/removeField/moveField/valueSettings/filter/sort/group/layout/subtotals/refresh/fields/fieldList/collapse/delete`。实测 source `明细!A1:D9` + rows `["区域"]` + columns `["产品"]` + values 销售额 → 在 Sheet1 生成 6 行透视表，Grand Total 27600 正确。
- `insert.picture {path|base64,mime?,at?,width?,height?,alt?,mode?,placement?}`、`insert.shape {kind,at?,width?,height?,text?,fill?,line?}`、`insert.textBox`、`insert.sparkline {range,location,type?,markers?}`、`insert.link`。

### 公式/数据
- `formulas.evaluate {formula,cell?}`、`formulas.autoSum`、`formulas.defineName`、`formulas.createFromSelection`、`formulas.tracePrecedents/...`、`formulas.calculationOptions`。
- `data.sort {range?,header?,keys:[{column,order,by?,customList?}],orientation?}`、`data.filter`、`data.filterBy {column,values?,blanks?,custom?,top?,aboveAverage?,clear?}`、`data.validation {range?,type,operator?,formula1,formula2?,dropdown?,inputTitle?,inputMessage?,errorStyle?,errorTitle?,errorMessage?,clear?}`、`data.validationList`、`data.removeDuplicates`、`data.textToColumns`、`data.subtotal`、`data.goalSeek {set,to,changing}`、`data.solver {objective,goal?,value?,variables,constraints?,...}`、`data.scenarioAdd/Show/Summary`、`data.fromTextCsv {path|text,delimiter?,sheet?}`、`data.getData {path|text}`、`data.refreshAll`。

**函数库**（`functions --json` 实测 516 个）：
`Statistical 110 / MathTrig 80 / Financial 55 / Engineering 54 / Text 48 / Compatibility 43 / Lookup 37 / DateTime 25 / Information 22 / Logical 19 / Database 12 / Cube 7 / Web 3 / AddIn 1`。
常用：`SUM/SUMIF/SUMIFS/AVERAGE/COUNTIF/XLOOKUP/INDEX/MATCH/IF/IFS/IFERROR/ROUND/PMT/IRR/NPV/TEXT/DATE/EOMONTH`。

### 审阅/保护/自动化
`review.newComment {cell?,text,author?}`、`review.resolveComment/deleteComment/...`、`review.protectSheet {password?,...}`、`review.protectWorkbook`、`review.checkAccessibility`、`review.workbookStatistics`。
`macro.record/run/decrease`、`automate.recordActions/newScript/runScript/allScripts/trustScripts`、`python.set {cell?,code,output?}`、`python.output`。
`document.inspect` → sheets/selection/names/tables/charts/dirty/trust/history。

## 3. 实测：完整销售工作簿

见 `templates/grid-workbook.jsonl`（可直接跑）。核心结构：

```jsonl
file.new={}
sheet.rename={"name":"销售数据"}
range.setValues={"range":"A1:F1","values":[["日期","区域","产品","单价","数量","销售额"]]}
range.setValues={"range":"A2:F9","values":[["2026-01-05","华东","A100",120,30,null],...],"parse":false}
range.setValues={"range":"F2","values":[["=D2*E2"]]}
edit.autoFill={"source":"F2","target":"F2:F9","mode":"copy"}
home.bold={"range":"A1:F1","on":true}
home.fontColor={"range":"A1:F1","color":"#FFFFFF"}
home.fillColor={"range":"A1:F1","color":"#1F4E79"}
home.numberFormat={"range":"F2:F9","format":"Currency"}
home.columnWidth={"cols":"A:F","chars":16}
view.freezePanes={"cell":"A2"}
home.conditionalFormat={"range":"F2:F9","rule":{"type":"dataBar","color":"#2E75B6"}}
insert.table={"range":"A1:F9","style":"TableStyleMedium2","name":"SalesTable"}
home.insertSheet={"name":"汇总看板"}
sheet.activate={"sheet":"汇总看板"}
range.setValues={"range":"A1:B4","values":[["区域","销售额"],["华东",11680],["华北",9585],["华南",6335]]}
insert.chart={"range":"A1:B4","type":"column","title":"各区域销售额","at":"G2","width":520,"height":340}
file.save={"path":"E:/work/sales.xlsx"}
file.exportPdf={"path":"E:/work/sales.pdf","sheets":"all","fitToPage":true}
```

实测结果：
- `gridcraft-cli run --script book.jsonl --out sales.xlsx`
- `gridcraft-cli eval "=SUM('销售数据'!F2:F9)" --in sales.xlsx` → `27600`
- `gridcraft-cli cat sales.xlsx --sheet 汇总看板 --range A1:B3 --formulas` 正常
- `gridcraft-cli check sales.xlsx --json`：14 个公式单元格全部 matched，0 mismatch，各 roundTrip 类别 equal。
- 导出 PDF 2 页（明细 + 汇总/图表），用 `pdftoppm` 渲染中文正常。

## 4. 其它实用配方

### 从 CSV 直接生成工作簿
```bash
gridcraft-cli convert raw.csv raw.xlsx
gridcraft-cli convert raw.xlsx raw.html
gridcraft-cli run --cmd 'file.open={"path":"E:/work/raw.xlsx"}' --cmd 'data.filter={"range":"A1:F9"}' --cmd 'data.sort={"range":"A1:F9","header":true,"keys":[{"column":"F","order":"desc"}]}' --out sorted.xlsx
```
或 `data.fromTextCsv` / `data.getData` 导入新 sheet 表格。

### 下拉校验
```jsonl
data.validation={"range":"E2:E9","type":"list","formula1":"\"高,中,低\"","dropdown":true,"inputTitle":"优先级","inputMessage":"请选择高/中/低"}
```
`info` 的 `validations` 会从 0 变 1；`data.validationList {cell:"E2"}` 可读选项。

### 条件格式与格式
```jsonl
home.conditionalFormat={"range":"F2:F9","rule":{"type":"dataBar","color":"#2E75B6"}}
home.conditionalFormat={"range":"F2:F9","rule":{"type":"cellIs","operator":"greaterThan","value":4000,"style":{"fill":"#C6EFCE","font":{"color":"#006100"}}}}
home.numberFormat={"range":"B1","code":"¥#,##0.00"}
home.numberFormat={"range":"B2","code":"0.0%"}
```

### 透视表
```jsonl
insert.pivotTable={"source":"明细!A1:D9","destination":"new","name":"PivotSales","rows":["区域"],"columns":["产品"],"values":[{"field":"销售额","func":"sum","name":"销售额合计"}]}
pivot.list={}
```
实测输出行=区域、列=产品、值=销售额合计，含 Grand Total。`pivot.refresh` 在源数据改动后刷新。

### 校验与检查
```bash
gridcraft-cli info sales.xlsx --json
gridcraft-cli cat sales.xlsx --sheet 销售数据 --range A1:F9 --csv
gridcraft-cli check sales.xlsx --json
gridcraft-cli eval "=A1" --in sales.xlsx --sheet 销售数据
```

## 5. 坑与边界

| 现象 | 原因/解决 |
|---|---|
| `run --script` 报 `EOF while parsing a list` | JSON 被写成多行；一行一条命令 |
| 中文表头变 `##` 或截断 | `home.columnWidth` 用了 `width`(px) 太小；改 `chars` |
| 金额显示 `$` | 区域货币；用 `code:"¥#,##0.00"` |
| `home.freezePanes` unknown command | 用 `view.freezePanes` |
| `home.formatCells` 报 invalid type | `numFmt` 不要传对象；改用 `home.numberFormat` |
| 图表出现 5 个系列 | range 给太大，把单价/数量/销售额全画了；只选汇总表两列 |
| 导出 PDF 中文字在 PdfCraft render 里消失 | PDF 用非嵌入 STSong-Light；PDF 有效，用 `pdftoppm` 渲染检查（Poppler 有系统字体回退） |
| `gridcraft-cli info --sample` | `--sample` 是 `run` 的参数；先 `run --sample sales --save x.xlsx` 再看 |
| `gridcraft-cli mcp --headless` 报 unknown option | 0.20.0 的 `mcp` 默认就是无窗口；直接 `gridcraft-cli mcp` |
| 打开受密码保护工作簿 | `file.open` 支持 `password` / `modifyPassword` / `readOnly:true`；CSV 想保留原文本用 `csvAsText:true` 或 `range.setValues ... parse:false` |

> 复杂 VBA/外部数据连接/全部 Excel 365 动态数组特性不在“已实测”范围；生成后请用 `check` + 真实 Excel 打开复核关键公式。

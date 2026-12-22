# 集成、批处理与验收（ArtCraft 四件套）

## 1. MCP 服务：实测矩阵（v0.20–0.23）

四家 CLI 都内置 MCP stdio 服务；已实测 `initialize` + `tools/list` 成功。

| 应用 | 启动命令 | 工具数 | 实测备注 |
|---|---|---|---|
| WordCraft | `wordcraft-cli mcp --headless --automation-read-root DIR --automation-write-root DIR` | 19 | 两个 root 必须同时给，否则拒绝启动；无窗口 |
| DeckCraft | `deckcraft-cli mcp --automation-read-root DIR --automation-write-root DIR` | 25 | 进程内无窗口；可加 `--sample`；`--connect PORT` 驱动运行中 GUI（不能与 roots 同用） |
| PdfCraft | `pdfcraft-cli mcp --compact --automation-read-root DIR --automation-write-root DIR` | compact 约 17（完整 217） | `--compact` 只列核心工具 + `tool_search`/`tool_call`，省 token；`--root DIR` 额外限制 |
| GridCraft | `gridcraft-cli mcp` | 22 | 0.20.0 **没有 `--headless` 参数**，默认就是无窗口进程内引擎；`--connect PORT` 才连 GUI |

常用工具名（实测 tools/list）：
- WordCraft：`list_commands`、`execute`、`batch`、`new_document`、`open_document`、`save_document`、`type_text`、`select_text`、`inspect_document`、`render_page`、`insert_table`…
- DeckCraft：`list_commands`、`run_command`、`batch`、`new_presentation`、`open_presentation`、`save_presentation`、`export`、`inspect_document`…
- GridCraft：`execute_command`、`list_commands`、`inspect_workbook`、`read_range`、`write_range`、`set_cell`、`get_cell`、`evaluate_formula`、`format_range`、`insert_chart`、`create_table`、`sort_range`、`filter`、`new_workbook`、`open_workbook`、`save_workbook`、`undo`、`redo`、`screenshot`、`list_functions`…
- PdfCraft compact：`doc_open`、`doc_info`、`doc_save`、`doc_close`、`page_render`、`text_extract`、`text_find`、`doc_combine`…（其余经 `tool_search`/`tool_call`）

配置示例（ZCode MCP 项，路径写绝对路径）：

```json
{
  "command": "C:\\Users\\<you>\\AppData\\Local\\Programs\\ArtCraft\\WordCraft\\wordcraft-cli.exe",
  "args": ["mcp", "--headless",
           "--automation-read-root", "E:\\work\\in",
           "--automation-write-root", "E:\\work\\out"]
}
```

不带窗口的 MCP `roots` 语义：**读写分开，省略哪类就不给哪类权限**；路径会展开符号链接，不允许 `..`。

本 skill 自带桥接脚本 `scripts/craft-mcp.mjs`：同时搜索 `%LOCALAPPDATA%\Programs\ArtCraft\<App>` 和旧 `C:\Program Files\<App>`，按需拉起任意 app 的 MCP：

```bash
S=<skill目录>/scripts/craft-mcp.mjs
node $S grid tools
node $S grid call evaluate_formula '{"formula":"=SUM(1,2,3)*2"}'
node $S pdf tools --arg --compact --arg --automation-read-root=E:/work --arg --automation-write-root=E:/work
```

## 2. 控制通道（只建议操作“用户眼前 GUI”时）

- DeckCraft：`mcp --connect 7990`；或 `deckcraft-cli app` 子命令；GUI 以 `--control` 启动。
- PdfCraft：`pdfcraft-cli ui --control PORT --control-token-file FILE <method> key=value...`（inspect/click/key/command/screenshot/quit…）；令牌文件权限受限。
- WordCraft / GridCraft：CLI 也有 `--connect`/`send` 等控制通道（GridCraft `send <port> <method> [json]`）。
- 一律 **localhost**；token 不写命令行、不对外监听。
- 绝大多数办公自动化用**无头 CLI**更稳、更可重复，不需要 GUI。

## 3. 批处理模式

### 原则
- **一个文件内的多步 = 一份脚本**；跨文件才循环。
- 每步的返回值解析 JSON，不要只看退出码；失败即停，输出摘要。
- 路径用绝对路径或相对于脚本目录；Windows JSON 中反斜杠要 `\\`，或统一用 `/`。
- 输入输出分目录（`in/`、`out/`），不改原文件；PDFCraft/PhotoCraft 类工具有的拒绝覆盖同名输出。

### Python 批量生成 Word 报告骨架
```python
import json, subprocess, pathlib
import os
W = os.path.expandvars(r"%LOCALAPPDATA%\Programs\ArtCraft\WordCraft\wordcraft-cli.exe")
work = pathlib.Path(r"E:\work\reports"); work.mkdir(exist_ok=True)
for row in csv_rows:  # 从 GridCraft 导出的 CSV 读取
    md = work / f"{row['id']}.md"
    md.write_text(f"# {row['title']}\n\n- 收入：{row['revenue']}\n", encoding="utf-8")
    subprocess.run([W, "convert", str(md), str(work / f"{row['id']}.docx")], check=True)
    subprocess.run([W, "convert", str(work / f"{row['id']}.docx"), str(work / f"{row['id']}.pdf")], check=True)
```

### PowerShell 批量检查/转换
```powershell
$P = "$env:LOCALAPPDATA\Programs\ArtCraft\PdfCraft\pdfcraft-cli.exe"
Get-ChildItem .\in\*.pdf | ForEach-Object {
  & $P check $_.FullName
}
# 多步加工（水印/优化/脱密等）用 Python/shell 为每个文件生成一份 steps.json：
# [{"tool":"doc_open","args":{"path":"..."}}, {"tool":"doc_optimize","args":{"doc":1,"path":"...","preset":"mobile"}}, {"tool":"doc_save","args":{"doc":1,"path":"..."}}]
# 再执行：& $P run --script steps-001.json --report
```

### 批量 Excel 检查
```bash
gridcraft-cli check ./out --json           # 全目录校验，任一差异 exit 1
pdfcraft-cli batch ./inbox --steps convert,ocr,optimize --out-dir ./out --recursive
```

## 4. 端到端“AI 办公”模板

### 周报/月报流水线
1. **算数**：GridCraft 读 CSV/明细 → 公式/透视 → `cat/eval/exportCsv` 取结果。
2. **成文**：Python 用 f-string 生成 Markdown（数字来自 GridCraft，避免手抄）→ WordCraft `convert md docx` → `run polish.json` 加封面/页眉/目录 → `convert docx pdf`。
3. **汇报**：同一份 Markdown 转成 outline（`#` 页、`-` 要点）→ DeckCraft `slide.fromOutline` + 主题 + 图表 → `save pptx` + `export pdf` + 备注版 PDF。
4. **归档**：PdfCraft 合并报告+演示+附件 → 页码标签/英文水印（如需）→ 脱密审计 → PDF/A → 加密（如需）。
5. **验收**：逐页 render 读图；`wordcraft validate/strictReport`、`gridcraft check`、`pdfcraft check/audit`。

### 合同/标书/审阅流水线
- 用 WordCraft 写初稿（Markdown → DOCX）→ `review.trackChanges` 开启修订 → 插入修改/批注 → `convert --markup` 出审阅版 PDF。
- 或对两版 DOCX 用 `review.compare` 合成修订；对 PDF 用 PdfCraft `doc_compare` / `doc_compare_mark`。
- 最终交付前 `doc_hidden_info` + `doc_remove_hidden`（清元数据/隐藏内容），敏感词用 `redact_mark` + `redact_apply` 真删除，再用 `audit` 复查。

### 批量合同/通知生成
- WordCraft 邮件合并：CSV/XLSX 收件人 → 模板字段 → `mailings.finish`（每个记录成页）。
- 或 WordCraft 用 `insert.textFromFile`/脚本循环生成每份 DOCX → WordCraft 转 PDF → PdfCraft `doc_bates_multi` 连续 Bates 编号。

### 表格→文档联动
- GridCraft 算出的值用 `gridcraft-cli cat --csv` 或 `eval` 拿 JSON/文本。
- 生成 WordCraft `insert.chart` 数据或 PDF 表格文字，勿用截图糊弄；需要时导出 PDF 用 `pdftoppm` 转 PNG 插入。

## 5. 环境与故障排查

| 症状 | 检查 |
|---|---|
| 命令找不到 | 用绝对路径 `%LOCALAPPDATA%\Programs\ArtCraft\<App>\<app>-cli.exe`；PATH 需新开终端才生效 |
| 旧 skill 指向 `C:\Program Files` | 2026-12 起 MSI 默认装用户目录；不要按旧路径调用 |
| 中文文件名/路径乱码 | 文件保存 UTF-8；Git Bash 下用正斜杠或正确引号；JSON 内路径用 `E:/work/x.docx` |
| 进程报 `未知选项` | 各版本参数有差异；先 `--help` / 查 `commands`；如 GridCraft 0.20 `mcp` 不接受 `--headless` |
| 多步脚本第二步失败 | PdfCraft 必须同一脚本；DeckCraft/GridCraft 多步写同一 `--cmd-file`/JSONL；WordCraft 同一 JSON 脚本 |
| 输出文件没生成 | 检查上一步是否报错（run 遇错不保存）；检查输出目录存在且可写 |
| 渲染中文缺失 | 区分 PDF 本身 vs 渲染器：PdfCraft render 不显示 GridCraft 非嵌入 CJK，用 `pdftoppm` 复核；Word/Deck PDF 正常 |
| 冷启动慢 | Rust 单文件 50–300 MB，首次索引字体慢；批量时合并为一份脚本，减少进程数 |

## 6. 交付验收清单（照着勾）

- [ ] 文件确实存在且可重新打开：`info` 退出 0、读取结构正常
- [ ] WordCraft：`validate --json` 为 Pass；`strictReport` 无缺字/缺图；PDF 页数合理
- [ ] DeckCraft：`info` 页数与预期一致（无多余空白首/尾页）；逐页 `render` 无文字溢出/遮挡
- [ ] GridCraft：`check --json` 公式 0 mismatch；关键汇总与源数据手算一致；列宽/币种正确
- [ ] PdfCraft：`check` ok；需要脱密时 `audit` exit 0；需要归档时 `pdfa_verify` compliant
- [ ] 视觉：所有关键页面已转 PNG 并用 Read 实际看过（中文、字体、表格线、图表标签、批注气泡）
- [ ] 内容：敏感信息/批注/修订状态符合交付意图；不把审阅版当终稿
- [ ] 生成脚本与中间文件留存到工作目录，方便复现/修改

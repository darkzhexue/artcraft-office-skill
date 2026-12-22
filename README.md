# ArtCraft Office Skill

一个给 AI Agent 用的开源 Skill：通过本机 **ArtCraft 四件套 CLI**（WordCraft / DeckCraft / GridCraft / PdfCraft）完成 Word、PowerPoint、Excel、PDF 的新建、编辑、转换与批量处理。

- **纯本地**：四个应用都是原生 Rust 程序，无窗口、无 Office 依赖、无账号、无遥测；Skill 和脚本不发起任何网络请求。
- **原生 CLI 驱动**：不依赖 `python-pptx` / `python-docx` / `openpyxl` / `reportlab` / LibreOffice。
- **可交叉转换**：Word ↔ PPT ↔ Excel ↔ PDF，附一键脚本（纯 Python 标准库）。
- **经过实测**：基于 2026-12 的 WordCraft 0.21.0、DeckCraft 0.20.0、PdfCraft 0.23.2、GridCraft 0.20.0，覆盖 1624 个命令/工具 id。

> 社区制作的非官方 Skill，与 ArtCraft / storytold 没有隶属关系。四个应用来自 [storytold](https://github.com/storytold)（[getartcraft.com](https://getartcraft.com)）。

## 能做什么

| 场景 | 能力 |
|---|---|
| Word 文档 | Markdown → DOCX/PDF、封面、目录、页眉页脚、原生图表/图片、批注修订、审阅版 PDF、邮件合并、文档比较 |
| 演示文稿 | 从零生成/大纲生成/模板套用、主题、表格、图表、讲稿、切换/动画、备注版 PDF、GIF |
| 电子表格 | 多 sheet、公式与自动填充、表格样式、条件格式、数据校验、原生图表、透视表、公式校验 |
| PDF | 合并/拆分/抽取、水印/页眉页脚、真脱密与假涂黑审计、表单创建/填充、批注、比较、PDF/A、无障碍检查、加密、压缩、导出 Office |
| 交叉转换 | DOCX→PPTX、PPTX→DOCX、XLSX→PPTX、XLSX→DOCX、DOCX→XLSX、PPTX→XLSX、PDF→DOCX/PPTX |
| Agent 集成 | 4 个应用的 MCP stdio 服务、按需 MCP 桥接脚本、控制通道说明 |

完整命令索引在 [`references/command-index.md`](references/command-index.md)（WordCraft 685 / DeckCraft 331 / GridCraft 391 / PDF 217）。

## 安装

### 1. 安装四个桌面应用（CLI 随应用自带）

从官方仓库下载并安装：

- [WordCraft](https://github.com/storytold/wordcraft)
- [DeckCraft](https://github.com/storytold/deckcraft)
- [GridCraft](https://github.com/storytold/gridcraft)
- [PdfCraft](https://github.com/storytold/pdfcraft)

Windows 安装后 CLI 默认位于：

```text
%LOCALAPPDATA%\Programs\ArtCraft\WordCraft\wordcraft-cli.exe
%LOCALAPPDATA%\Programs\ArtCraft\DeckCraft\deckcraft-cli.exe
%LOCALAPPDATA%\Programs\ArtCraft\PdfCraft\pdfcraft-cli.exe
%LOCALAPPDATA%\Programs\ArtCraft\GridCraft\gridcraft-cli.exe
```

建议把四个目录加入用户 `PATH`，或直接用绝对路径。macOS / Linux 也可使用官方对应版本，脚本支持通过环境变量指定 CLI 路径。

### 2. 安装这个 Skill

**ZCode**（二选一，取决于 Agent 读取哪个 skills 目录）：

```powershell
git clone https://github.com/darkzhexue/artcraft-office-skill.git "$env:USERPROFILE\.zcode\skills\artcraft"
# 如使用 .agents 目录：复制到 "$env:USERPROFILE\.agents\skills\artcraft"
```

**Claude Code / 其它支持 `SKILL.md` 的 Agent**：

```bash
git clone https://github.com/darkzhexue/artcraft-office-skill.git ~/.claude/skills/artcraft
```

或者下载本仓库 ZIP，解压后把**整个文件夹**（包含 `SKILL.md`、`references/`、`templates/`、`scripts/`）放到 Agent 的 skills 目录；在支持文件夹上传的 Agent 里直接拖入 `artcraft` 文件夹。重启 Agent 后生效。

### 3. 可选依赖

- **Python 3.9+**：仅 `scripts/office_convert.py` 交叉转换脚本需要，只用标准库；没有 Python 时 Agent 仍可按 `references/cross-format.md` 的原始 CLI 步骤执行。
- **Node.js**：仅按需 MCP 桥接脚本 `scripts/craft-mcp.mjs` 需要。

## 快速开始

直接对 Agent 说：

```text
用 artcraft skill：
- 把 D:\work\Q1报告.docx 做成一份汇报 PPT，带关键指标表格
- 把这份 PPT 整理成会议纪要 Word，附讲稿和每页截图
- 把 销售数据.xlsx 做成分析 PPT，并生成一份数据报告 Word
- 把这份 Word 里的所有表格提取到 Excel
- 合并这几个 PDF，做脱密检查，再转成 PDF/A
```

交叉转换脚本也可以直接跑：

```bash
python scripts/office_convert.py docx2pptx 报告.docx 汇报.pptx --theme Harbor --pdf
python scripts/office_convert.py pptx2docx 汇报.pptx 纪要.docx --images --pdf
python scripts/office_convert.py xlsx2pptx 数据.xlsx 分析.pptx --theme Slate --pdf
python scripts/office_convert.py xlsx2docx 数据.xlsx 报告.docx --pdf
python scripts/office_convert.py docx2xlsx 报告.docx 表格集.xlsx
python scripts/office_convert.py pptx2xlsx 汇报.pptx 数据表集.xlsx
python scripts/office_convert.py pdf2docx 原件.pdf 可编辑.docx
python scripts/office_convert.py pdf2pptx 手册.pdf 幻灯片.pptx
```

无 Python 时，Agent 会按 Skill 里的说明直接调用四个 CLI 完成同样的事。

## 仓库结构

```text
SKILL.md                  主技能说明（Agent 入口）
README.md                 本文件
LICENSE                   MIT
references/
  wordcraft.md            WordCraft 0.21 深度参考与实测配方
  deckcraft.md            DeckCraft 0.20 深度参考与实测配方
  gridcraft.md            GridCraft 0.20 深度参考与实测配方
  pdfcraft.md             PdfCraft 0.23 深度参考与实测配方
  cross-format.md         四件套交叉转换矩阵、规则与边界
  integration.md          MCP、批处理、跨应用流水线与验收清单
  command-index.md        1624 个命令/工具 id 离线速查
scripts/
  office_convert.py       本地交叉转换脚本（标准库，无网络）
  craft-mcp.mjs           按需调用 Craft app MCP 的桥接脚本
templates/
  word-report.md          Word 报告 Markdown 模板
  word-polish.json        手工封面 + 页眉 + 页码脚本
  word-toc.json           目录页脚本
  deck.commands.txt       6 页经营汇报 DeckCraft 命令文件
  deck-outline.md         DeckCraft 大纲模板
  grid-workbook.jsonl     GridCraft 销售工作簿脚本
  pdf-steps.json          PdfCraft 样式/审计步骤模板
```

## 已知边界与实测坑

- **交叉转换是内容/结构重构，不是像素级版式迁移**：长文档会拆多页 PPT、表格默认节选、PPT 图表转 Word 变成数据表、复杂母版/SmartArt/公式/批注修订/透视表样式不会原样保留。要原版式只能“每页转 PNG 后整页嵌入”的视觉路线。
- **PdfCraft 标准字体不能新增中文**：水印/页眉/`page_add_text` 的中文会报错；中文 PDF 由 WordCraft / DeckCraft 生成。已有中文段落可用 `text_paragraphs` + `text_edit` 改写。
- **WordCraft `design.watermark` 在 0.21.0 导出 PDF 会渲染成 `DRAFT`**（DOCX 内 VML 文本正确），PDF 水印用页眉文字或导出后处理。
- **GridCraft 导出的中文 PDF 用 PdfCraft render 不显示中文**（非嵌入字体），PDF 本身有效；用 `pdftoppm` 等带系统字体回退的渲染器查看。
- **PdfCraft 内置 OCR 只有英文模型**，中文扫描件开箱 OCR 不可用。
- **PDF → Excel 无高保真原生支持**，只能抽取文本后清洗。

更多坑、参数和验收方法都在 `SKILL.md` 与 `references/` 中。

## 本地 / 隐私说明

本仓库只包含文本指令和本地脚本，不包含任何凭据、账号或网络请求。四个 CLI 在本机处理文件。若你的 Agent 使用云端模型，提示词/文件仍可能离开本机——需要严格数据不出域时，请使用本地或私有化部署的模型。

## 参与贡献

欢迎提交 Issue / PR 补充新版本命令、更多转换配方或修复踩坑记录。请附上应用版本与最小复现步骤。

## License

[MIT](LICENSE) © 2026 darkzhexue

ArtCraft / WordCraft / DeckCraft / GridCraft / PdfCraft 的名称与代码归其上游作者所有。

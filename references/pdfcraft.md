# PdfCraft 0.23.2 深度参考

程序：`%LOCALAPPDATA%\Programs\ArtCraft\PdfCraft\pdfcraft-cli.exe`
规模：**217 个自动化工具**（`pdfcraft-cli tools`，每个都有 JSON Schema）。CLI 单步子命令适合简单操作；多步必须用 `run --script`。

## 1. CLI 入口

```text
info <file.pdf> [--password PW]               文档摘要 JSON（页面/元数据/书签/表单/加密/PDF-A）
render <file.pdf> --page N [--dpi 96] --out x.png  （png/jpg/tif/pam）
text <file.pdf> [--page N]                    阅读顺序文本（页间换页符）
edit <in.pdf> --out out.pdf [--rotate 1,3:90] [--delete 2,4] [--move 5:1]
      [--insert-blank 1] [--title T] [--author A]   （选项按顺序执行，页号基于前一步）
combine <a.pdf> <b.pdf> ... --out combined.pdf
extract <in.pdf> --pages 1,3,5-8 --out out.pdf
split <in.pdf> (--every N | --before 3,7 | --bookmarks?) [--out-dir DIR]
check <files or dirs...> [--timeout 20] [--dpi 36] [--json out.json]
audit <file.pdf> [--password PW]              发现假涂黑 exit 1，干净 exit 0
batch <files/dirs...> --steps convert,ocr,optimize --out-dir DIR
      [--recursive] [--root DIR] [--stop-on-error] [--ppi 150] [--quality 60]
      [--dpi 300] [--language en] [--ocr-all-pages] [--skip-text-pages]
tools                                         全部工具 + JSON Schema
run <tool> key=value ... [--root DIR]         单工具；key=value 的值按 JSON 解析
run --script steps.json [--root DIR] [--report]
mcp [--root DIR] [--compact] [--automation-read-root DIR] [--automation-write-root DIR]
ui --control PORT (--control-token-file FILE | --control-token TOKEN) <method> ...
```

`steps.json`：

```json
[
  {"tool":"doc_open","args":{"path":"E:/work/in.pdf"}},
  {"tool":"text_find","args":{"doc":1,"query":"total"}},
  {"tool":"doc_save","args":{"doc":1,"path":"E:/work/out.pdf"}}
]
```

- **状态只存在于一次 `run` 进程内**：`doc=1` 是 `doc_open` 在本次脚本中返回的会话 id；另起一次 `run` 用 `doc=1` 会报 `no open document with id 1`。
- `--report` 输出一个 JSON 文档：`{ok, steps:[{step,tool,status,result|error}]}`；默认遇错停止后续步骤（`status:"skipped"`）。
- `--root DIR` 限制脚本读写目录；MCP/agent 用 `--automation-read-root` / `--automation-write-root`（省略=该类不授权）。
- 编辑在内存中，`doc_save` 才落盘；保存到原路径是增量更新（保留原始字节/签名）。
- 判断 `audit` 退出码不要接管道（`| head` 后 `$?` 恒 0）。

## 2. 217 个工具地图（重点）

### 文档/页面
`doc_open/doc_create/doc_save/doc_close/doc_list/doc_info/doc_inspect/doc_set_info/doc_rename`、`doc_combine`、`doc_create_multiple {mode:"combine"|"separate",paths,pages?,out|out_dir}`、`doc_split {doc,out_dir,every?,before?,bookmarks?,max_mb?}`、`page_extract {doc,pages,out?,separate?,delete?}`、`page_delete/move/rotate/reverse/duplicate/replace/insert_blank/insert_file`、`page_add_text/page_add_image`、`content_list/update/copy/delete`、`page_render/model_render/render_preview`、`doc_export_images/doc_export_all_images/doc_export_text/doc_export_office`。
- `doc_create {from:"blank"|"images"|"text",...}`：`from:text` 只用 Helvetica/WinAnsi，**中文会报错**；`from:images` 可把 PNG/JPEG 等图片逐页合成 PDF。
- `doc_combine` 支持 PDF/图片/TXT，以及通过已安装 LibreOffice 转 Office；本机未确认 LibreOffice，Office 文件优先用 WordCraft/DeckCraft 先导 PDF。

### 文本读取/修改
`text_extract {doc,pages?,rect?,format?:"text"|"html"}`、`text_find {doc,query,limit?,start_page?}`、`text_word_count`、`text_paragraphs {doc,page}`、`text_lines`、`text_styles`、`text_replace {doc,find,replace,case_sensitive?,whole_words?,all?,pages?}`、`text_edit {doc,page,paragraph?|line?,text,...}`、`text_edit_layout`、`text_fonts/text_font_files/text_font_import`。

**中文 PDF 改写实测**：
```json
[
  {"tool":"doc_open","args":{"path":"E:/work/report.pdf"}},
  {"tool":"text_paragraphs","args":{"doc":1,"page":1}},
  {"tool":"text_edit","args":{"doc":1,"page":1,"paragraph":2,"text":"一、核心结论\n本季度公司实现营业收入 1,300 万元"}},
  {"tool":"doc_save","args":{"doc":1,"path":"E:/work/report-edited.pdf"}}
]
```
- `text_edit` 保留段落位置/字号/颜色并重新换行，实测中文成功且不破坏版面。
- `text_replace` 对 WordCraft 导出的子集字体 PDF 会返回 `replaced:0, skipped_by:{missing_glyphs:n}`（数字/中文都可能缺）；优先 `text_paragraphs + text_edit`。

### 装饰/页眉页脚/水印
`doc_header_footer {doc,header_left/center/right,footer_left/center/right,tokens,font_size,color,pages?,replace?,shrink?,start_number?}`、`page_number {doc,from,to,style:decimal|upper-roman|lower-roman|upper-alpha|lower-alpha|none,prefix?,start?}`（这是**页码标签**，不是画在页上的数字）、`doc_watermark {text|file,opacity,rotation,scale,behind,pages?,replace?,color?,font_size?}`、`doc_background`、`doc_printer_marks`、`doc_backdrops`、`doc_remove_marks`。
- tokens：`<<1>>` 页码、`<<n>>` 总页数、`<<1 of n>>`、`<<Page 1 of n>>`、日期 `<<m/d/yyyy>>` 等、Bates 编号。
- ✅ 实测英文可用：`CONFIDENTIAL` 水印 + `Page <<1>> of <<n>>` 页脚。
- ❌ 实测中文新文本失败：`doc_watermark {text:"内部资料"}` 报 `the standard fonts can't draw "内" (U+5185); only Western European characters can be added as text for now`。同样的标准字体限制也适用于 `doc_header_footer`、`page_add_text`、`doc_create from:text`。
- 中文 PDF 的水印/页眉请回 WordCraft/DeckCraft 生成（页眉文字），或导出后仅用 PdfCraft 加英文水印/页码。

### 脱密/隐藏信息/安全
`doc_audit_redactions {doc}`、`redact_mark {doc,find?|words?|regex?|pattern?|rect?|whole_pages?,fill?,pages?}`、`redact_apply {doc,pages?}`、`redact_clear`、`doc_hidden_info {doc}`、`doc_remove_hidden {doc,categories?}`、`doc_flatten {comments?,fields?}`、`doc_protect {doc,open_password?,permissions_password?,printing?,copy?,changes?,compatibility?,encrypt_metadata?}`、`doc_unprotect`、`doc_revisions`、`js_document_scripts/js_run/js_enabled`。

**实测真脱密流程（必须按此顺序）**：
```json
[
  {"tool":"doc_open","args":{"path":"E:/work/report.pdf"}},
  {"tool":"redact_mark","args":{"doc":1,"find":"1,238","fill":"#000000"}},
  {"tool":"redact_apply","args":{"doc":1}},
  {"tool":"doc_save","args":{"doc":1,"path":"E:/work/report-redacted.pdf"}}
]
```
验证：`pdfcraft-cli text report-redacted.pdf` 中 “1,238” 消失；`pdfcraft-cli audit report-redacted.pdf` exit 0、count 0。常用 `pattern`：phone/email/credit-card/ssn/date/iban；也可 `words` 批量词或 `rect` 框选。
`doc_hidden_info` 列出 metadata/attachments/comments/form-fields/hidden-text/hidden-layers/bookmarks/links-actions-scripts/private-data 计数；`doc_remove_hidden` 不传 categories 即 Sanitize 全部（下一次 save 全量重写）。

### 表单/签名
`form_fields {doc}`、`form_fill {doc,values}`、`form_detect_fields {doc,pages?,add?}`、`form_add_field {doc,name,type:text|date|checkbox|radio|combo|list|button|image|signature,page,rect,options?,editable?,group?}`、`form_focus/form_reset/form_delete_field/form_set_props/form_tab_order`、`form_merge_data`、`doc_export_data/doc_import_data`、`sign_document/sign_list/sign_trust/sign_windows_ids/sign_id_create`。

**实测表单**：`doc_create {from:"blank",pages:1}` → `form_add_field` 新增文本/复选框/下拉 → `form_fill {values:{"full_name":"Alice","agree":true,"dept":"Engineering"}}` → `doc_save`；`info` 显示 `fields:3`。
数字签名需要 `.p12/.pfx` 或 Windows 证书存储；本机未配置签名证书，未实测签章外观。
注意：WordCraft `developer.*` 产出的 DOCX 导出 PDF 后 `fields=0`，可填表单请直接用 PdfCraft 创建。

### 审阅/批注/比较
`comment_add {doc,page,type:note|highlight|underline|strikeout|replace|rectangle|oval|textbox|stamp|...,find?,contents?,author?,color?,all?}`、`comment_list/reply/edit/delete/mark/lock/summarize`、`comments_hide`。
`doc_compare {doc:新版,other:旧版,limit?,visual?}` → `{changes,replaced,inserted,deleted,old_words,new_words,identical}`；`doc_compare_report/doc_compare_mark`。
实测：高亮 “1,238” + 中文批注内容成功，`annotations:1`；`doc_compare` 对脱密前后报告准确报出 1 处 deleted。

### OCR / 扫描
`ocr_status`、`ocr_recognize {doc,pages?,language?,dpi?,engine?,output_mode:"searchable"|"editable",out?,skip_text_pages?,force_ocr?,auto_rotate?,deskew?,denoise?,binarize?,region?,strategy?}`、`ocr_words`、`ocr_review_apply`、`ocr_dictionary`、`ocr_recognize_files`、`page_enhance_scan/page_enhance_camera`。

实测 `ocr_status`：内置 `ocrs` 可用；`tesseract` 未安装；可用语言**只有 `en`**。对图片 PDF 跑 `ocr_recognize {language:"en",output_mode:"searchable"}` 可加隐藏文本，但扫描件若是中文，识别结果会乱码/噪声；**中文扫描件开箱 OCR 不可用**（需另装 Tesseract 及 chi_sim 模型后再看引擎是否接入）。
`output_mode:"editable"` 需 `out` 新文件路径（不能覆盖源/已存在）。

### 标准/无障碍/优化/转换
- `pdfa_convert {doc,level:"2b"|"3b"}`、`pdfa_verify {doc,level}`。实测 report.pdf 先 verify：`compliant:false`（2 个可修复 issue：缺 PDF/A 标识、无输出 intent）；convert 后 `compliant:true`、`output_intents:["sRGB IEC61966-2.1"]`、`pdfa:"PDF/A-2b"`。
- `accessibility_check`（32 规则）、`accessibility_autotag_apply`、`accessibility_figures/set_alt/tags/fix/...`。实测 tagged WordCraft PDF：24 passed / 2 failed / 5 manual。
- `doc_optimize {doc,path,preset:"standard"|"mobile",compatibility?,discard?,color/gray/mono?,target_bytes?}`、`doc_reduce {doc,path}`、`doc_audit_space`、`doc_flatten`。实测 72,480→62,502 bytes（文字/字体 PDF 压缩空间有限）；纯图 PDF 才有明显收益。
- `doc_export_office {doc,path}`：按扩展名导出 `.docx/.pptx/.html/.rtf/.md`；`doc_export_text`、`doc_export_images {folder,format,dpi,pages?}`、`doc_export_data`。
  实测 PDF→docx/md/txt 成功；MD 的表格会拆出空列（PDF 视觉布局重建的局限），**版式还原不保真**，重要文档回源 DOCX/PPTX。
- `doc_bates_multi`（多文件 Bates 编号）、`doc_fix_hairlines`、`doc_convert_colours`、`doc_initial_view`、`standards_remove_id`、`xfa_to_static`、`doc_inspect`。

## 3. 实测工作流

### 侦察 / 合并 / 抽取 / 拆分
```bash
P=pdfcraft-cli
$P info report.pdf
$P text report.pdf
$P render report.pdf --page 1 --dpi 120 --out p1.png
$P check report.pdf
$P combine report.pdf deck.pdf --out combined.pdf   # 实测 7 页、2 个顶层书签
$P extract combined.pdf --pages 1,6-7 --out pick.pdf # 实测 3 页
$P split combined.pdf --every 3 --out-dir parts/   # combined-p1-3.pdf 等
```
`--pages` 接受 `1,3,5-8`，超过总页数会直接报错不写文件。

### 加英文页眉页脚/水印/元数据
```json
[
  {"tool":"doc_open","args":{"path":"E:/work/report.pdf"}},
  {"tool":"doc_watermark","args":{"doc":1,"text":"CONFIDENTIAL","color":"C00000","opacity":0.15,"rotation":45,"behind":true}},
  {"tool":"doc_header_footer","args":{"doc":1,"header_right":"Internal Use Only","footer_center":"Page <<1>> of <<n>>","font_size":9,"color":"#666666"}},
  {"tool":"doc_set_info","args":{"doc":1,"key":"Title","value":"Q1 2026 Business Review"}},
  {"tool":"doc_save","args":{"doc":1,"path":"E:/work/styled.pdf"}}
]
```
`doc_set_info` 可设 Title/Author/Subject/Keywords 或自定义属性。

### 表单创建与填充
```json
[
  {"tool":"doc_create","args":{"from":"blank","pages":1,"width":595,"height":842,"name":"form"}},
  {"tool":"form_add_field","args":{"doc":1,"page":1,"name":"full_name","type":"text","rect":[72,100,400,130]}},
  {"tool":"form_add_field","args":{"doc":1,"page":1,"name":"agree","type":"checkbox","rect":[72,150,90,168]}},
  {"tool":"form_add_field","args":{"doc":1,"page":1,"name":"dept","type":"combo","rect":[72,190,300,220],"options":["Sales","Engineering","Finance"]}},
  {"tool":"form_fill","args":{"doc":1,"values":{"full_name":"Alice Zhang","agree":true,"dept":"Engineering"}}},
  {"tool":"doc_save","args":{"doc":1,"path":"E:/work/form.pdf"}}
]
```
`rect` 为左上原点 points `[x0,y0,x1,y1]`。

### 保护/加密
```json
[
  {"tool":"doc_open","args":{"path":"E:/work/report.pdf"}},
  {"tool":"doc_protect","args":{"doc":1,"open_password":"open-secret","permissions_password":"owner-secret","printing":"high","copy":false,"changes":"comment-fill-sign"}},
  {"tool":"doc_save","args":{"doc":1,"path":"E:/work/protected.pdf"}}
]
```
之后不带密码 `pdfcraft-cli info protected.pdf` 报 “protected by a password”，`info --password open-secret` 正常。密码不要写进共享脚本/命令行，优先交互或受限文件。

### OCR 英文扫描件
```json
[
  {"tool":"doc_open","args":{"path":"E:/work/scan.pdf"}},
  {"tool":"ocr_recognize","args":{"doc":1,"language":"en","output_mode":"searchable"}},
  {"tool":"doc_save","args":{"doc":1,"path":"E:/work/scan-ocr.pdf"}}
]
```
对英文扫描页可加可搜索层；中文扫描页当前不适用。

### PDF/A 归档
```json
[
  {"tool":"doc_open","args":{"path":"E:/work/report.pdf"}},
  {"tool":"pdfa_verify","args":{"doc":1,"level":"2b"}},
  {"tool":"pdfa_convert","args":{"doc":1,"level":"2b"}},
  {"tool":"pdfa_verify","args":{"doc":1,"level":"2b"}},
  {"tool":"doc_save","args":{"doc":1,"path":"E:/work/report-pdfa.pdf"}}
]
```

## 4. 坑与边界

- **不能新增中文文本**：`doc_watermark/doc_header_footer/page_add_text/doc_create from:text` 使用标准字体只支持 WinAnsi；报错后后续步骤会被 skipped，连 `doc_save` 都不执行。中文成品先用 WordCraft/DeckCraft 生成。
- **`text_replace` vs `text_edit`**：前者受嵌入字体子集限制，可能 `missing_glyphs` 跳过；后者按段落重排已有中文，实测稳定。
- **`doc_export_office` 是重建不是高保真逆转换**：PDF→MD 表格可能多空列，复杂版式需人工审。
- **OCR 仅英文模型**：`ocrs` 内置只有 `en`；tesseract 不存在；不要声称能直接 OCR 中文。
- **多步状态**：分进程 `doc=1` 必失败；脚本里 `doc_open` 返回 id 后再用。
- **`--root` / `--automation-*-root`**：给 agent 用时显式设根目录；省略即不授权该类。
- **`audit` 退出码**：发现假涂黑 exit 1，干净 exit 0；不要接管道。
- 视觉验证：PdfCraft `render` 对自身工具处理过的 PDF 正常；对 GridCraft 导出的非嵌入 CJK PDF 不显示中文，改用 `pdftoppm`。

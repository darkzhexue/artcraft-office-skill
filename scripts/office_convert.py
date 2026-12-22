#!/usr/bin/env python3
"""Local office format bridge for the ArtCraft CLI suite (stdlib only).

Converts between Word / PowerPoint / Excel / PDF by driving the installed
WordCraft / DeckCraft / GridCraft / PdfCraft CLIs. No network access.

Usage:
  python office_convert.py docx2pptx IN.docx OUT.pptx [--theme Harbor] [--pdf]
  python office_convert.py pptx2docx IN.pptx OUT.docx [--images] [--pdf]
  python office_convert.py xlsx2pptx IN.xlsx OUT.pptx [--theme Harbor] [--sheet NAME] [--max-rows 12] [--pdf]
  python office_convert.py xlsx2docx IN.xlsx OUT.docx [--sheet NAME] [--max-rows 60] [--pdf]
  python office_convert.py docx2xlsx IN.docx OUT.xlsx
  python office_convert.py pptx2xlsx IN.pptx OUT.xlsx
  python office_convert.py pdf2docx  IN.pdf  OUT.docx
  python office_convert.py pdf2pptx  IN.pdf  OUT.pptx

Requires Python 3.9+ and the four Craft CLIs installed (default:
%LOCALAPPDATA%\\Programs\\ArtCraft\\<App>\\<app>-cli.exe, or on PATH).
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

APP = {
    "word": ("WordCraft", "wordcraft-cli.exe"),
    "deck": ("DeckCraft", "deckcraft-cli.exe"),
    "grid": ("GridCraft", "gridcraft-cli.exe"),
    "pdf": ("PdfCraft", "pdfcraft-cli.exe"),
}


def find_cli(app: str) -> str:
    folder, exe = APP[app]
    env_key = f"ARTCRAFT_{app.upper()}_CLI"
    candidates = [
        os.environ.get(env_key),
        os.environ.get("CRAFT_BIN") if app == "word" else None,
        str(Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "ArtCraft" / folder / exe),
        str(Path("C:/Program Files") / folder / exe),
        str(Path("C:/Program Files/ArtCraft") / folder / exe),
        exe,
    ]
    for c in candidates:
        if not c:
            continue
        if os.path.isabs(c) and os.path.exists(c):
            return c
        if not os.path.isabs(c):
            from shutil import which

            w = which(c)
            if w:
                return w
    raise SystemExit(
        f"Cannot find {exe}. Install the ArtCraft app or set {env_key} to its full path."
    )


def cli(app: str, *args: str, check: bool = True) -> str:
    cmd = [find_cli(app), *map(str, args)]
    p = subprocess.run(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if check and p.returncode != 0:
        raise RuntimeError(
            f"{APP[app][1]} failed ({p.returncode}): {' '.join(map(str, args))}\n"
            f"{p.stderr.strip() or p.stdout.strip()}"
        )
    return p.stdout


def jline(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def write_utf8(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def md_escape(text) -> str:
    if text is None:
        return ""
    s = str(text).replace("\r\n", "\n").replace("\r", "\n")
    return s.replace("\\", "\\\\").replace("|", "\\|").replace("\n", " ")


def md_table(rows: list[list]) -> str:
    if not rows:
        return ""
    width = max(len(r) for r in rows)
    norm = []
    for r in rows:
        r = list(r) + [""] * (width - len(r))
        norm.append(r)
    out = ["| " + " | ".join(md_escape(c) for c in norm[0]) + " |"]
    out.append("| " + " | ".join("---" for _ in range(width)) + " |")
    for r in norm[1:]:
        out.append("| " + " | ".join(md_escape(c) for c in r) + " |")
    return "\n".join(out)


def clean_inline(s: str) -> str:
    s = s.strip()
    s = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    s = s.replace("**", "").replace("__", "").replace("`", "")
    s = re.sub(r"(?<!\*)\*(?!\*)", "", s)
    return s.strip()


def split_md_row(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    cells, cur, esc = [], [], False
    for ch in s:
        if esc:
            cur.append(ch)
            esc = False
        elif ch == "\\":
            esc = True
        elif ch == "|":
            cells.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
    cells.append("".join(cur).strip())
    return cells


def _is_block_start(line: str) -> bool:
    s = line.strip()
    return bool(
        re.match(r"^#{1,6}\s", s)
        or re.match(r"^[-*+]\s+", s)
        or re.match(r"^\d+[.)]\s+", s)
        or s.startswith(">")
        or s.startswith("```")
    )


def parse_markdown(md: str):
    lines = md.splitlines()
    blocks = []
    i = 0
    while i < len(lines):
        raw = lines[i]
        s = raw.strip()
        if not s:
            i += 1
            continue
        m = re.match(r"^(#{1,6})\s*(.*)$", s)
        if m:
            blocks.append({"type": "heading", "level": len(m.group(1)), "text": clean_inline(m.group(2))})
            i += 1
            continue
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-{2,}", lines[i + 1]):
            rows = [split_md_row(s)]
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_md_row(lines[i]))
                i += 1
            width = max(len(r) for r in rows)
            rows = [r + [""] * (width - len(r)) for r in rows]
            blocks.append({"type": "table", "rows": rows})
            continue
        if re.match(r"^[-*+]\s+", s):
            blocks.append({"type": "bullet", "text": clean_inline(re.sub(r"^[-*+]\s+", "", s))})
            i += 1
            continue
        if re.match(r"^\d+[.)]\s+", s):
            blocks.append({"type": "bullet", "text": clean_inline(re.sub(r"^\d+[.)]\s+", "", s))})
            i += 1
            continue
        if s.startswith(">"):
            blocks.append({"type": "quote", "text": clean_inline(s.lstrip(">").strip())})
            i += 1
            continue
        if s.startswith("```"):
            i += 1
            code = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code.append(lines[i])
                i += 1
            i += 1
            blocks.append({"type": "paragraph", "text": " ".join(code).strip()})
            continue
        para = [s]
        i += 1
        while i < len(lines) and lines[i].strip() and not _is_block_start(lines[i]):
            para.append(lines[i].strip())
            i += 1
        blocks.append({"type": "paragraph", "text": clean_inline(" ".join(para))})
    return blocks


# ---------------------------------------------------------------- docx -> pptx


def build_deck_commands(deck) -> str:
    """deck = {"title": str, "subtitle": str, "slides": [{"title": str, "blocks": [...]}]}"""
    lines = ['file.new={"blank":true}', f'design.theme={jline({"name": deck["theme"]})}']
    lines.append(
        "slide.new="
        + jline({"layout": "title", "title": deck["title"] or "演示文稿", "body": deck.get("subtitle", "")})
    )
    for slide in deck["slides"]:
        title = slide.get("title") or "内容"
        text_items = slide.get("items", [])
        if text_items:
            chunks = [text_items[i : i + 8] for i in range(0, len(text_items), 8)] or [[]]
            for ci, chunk in enumerate(chunks):
                stitle = title if ci == 0 else f"{title}（续）"
                lines.append(
                    "slide.new="
                    + jline({"layout": "titleAndContent", "title": stitle, "body": "\n".join(chunk)})
                )
        for table in slide.get("tables", []):
            rows = table["rows"]
            total_r, total_c = len(rows), max((len(r) for r in rows), default=0)
            shown = [r[:8] for r in rows[:13]]
            shown = [r + [""] * (max((len(x) for x in shown), default=0) - len(r)) for r in shown]
            rcount, ccount = len(shown), max((len(r) for r in shown), default=0)
            if rcount == 0 or ccount == 0:
                continue
            ttitle = title
            if total_r > rcount or total_c > ccount:
                ttitle += f"（表：共 {total_r} 行 {total_c} 列，节选）"
            else:
                ttitle += "（表）"
            lines.append("slide.new=" + jline({"layout": "titleOnly", "title": ttitle}))
            height = min(330, max(150, 42 + rcount * 40))
            lines.append(
                "insert.table="
                + jline({"rows": rcount, "cols": ccount, "rect": [70, 145, 820, height]})
            )
            for r, row in enumerate(shown):
                for c, val in enumerate(row):
                    if str(val).strip():
                        lines.append("text.set=" + jline({"text": str(val), "cell": [r, c]}))
            lines.append('table.style={"style":"medium2-accent1"}')
        if not text_items and not slide.get("tables"):
            lines.append("slide.new=" + jline({"layout": "titleOnly", "title": title}))
    return "\n".join(lines) + "\n"


def docx_blocks_to_deck(blocks, source_name: str, theme: str):
    title, title_idx = "", -1
    for idx, b in enumerate(blocks):
        if b["type"] == "heading" and b["level"] == 1 and b["text"].strip():
            title, title_idx = b["text"].strip(), idx
            break
    if title_idx < 0:
        for idx, b in enumerate(blocks):
            if b["type"] == "heading" and b["text"].strip():
                title, title_idx = b["text"].strip(), idx
                break
    if not title:
        title = Path(source_name).stem
    # Section heading level: prefer H2 if present after title, otherwise next H1.
    rest = blocks[title_idx + 1 :] if title_idx >= 0 else blocks
    has_h2 = any(b["type"] == "heading" and b["level"] == 2 and b["text"].strip() for b in rest)
    sec_level = 2 if has_h2 else 1
    subtitle_parts = []
    sections = []
    current = None
    for b in rest:
        if b["type"] == "heading":
            txt = b["text"].strip()
            if not txt:
                continue
            if b["level"] <= sec_level:
                current = {"title": txt, "items": [], "tables": []}
                sections.append(current)
                continue
            # lower-level heading: keep as bullet-ish text
            target = current or {"title": "概述", "items": [], "tables": []}
            if current is None:
                sections.append(target)
                current = target
            target["items"].append(txt)
            continue
        if current is None:
            if b["type"] == "paragraph":
                t = b["text"].strip()
                if t and t != title and t not in subtitle_parts:
                    subtitle_parts.append(t)
            elif b["type"] == "table":
                current = {"title": "概述", "items": [], "tables": []}
                sections.append(current)
                current["tables"].append({"rows": b["rows"]})
            else:
                t = b.get("text", "").strip()
                if t and t != title:
                    subtitle_parts.append(t)
            continue
        if b["type"] == "table":
            current["tables"].append({"rows": b["rows"]})
        else:
            t = b.get("text", "").strip()
            if t:
                current["items"].append(t)
    if not sections:
        sections = [{"title": "内容", "items": subtitle_parts or ["（无可提取的正文内容）"], "tables": []}]
        subtitle_parts = []
    return {
        "title": title,
        "subtitle": " · ".join(subtitle_parts),
        "theme": theme,
        "slides": sections,
    }


def cmd_docx2pptx(args):
    src = Path(args.input).resolve()
    out = Path(args.output).resolve()
    with tempfile.TemporaryDirectory(prefix="artcraft_") as td:
        tmp = Path(td)
        md = tmp / "doc.md"
        cli("word", "convert", str(src), str(md))
        blocks = parse_markdown(md.read_text(encoding="utf-8", errors="replace"))
        deck = docx_blocks_to_deck(blocks, src.name, args.theme)
        cmdfile = tmp / "deck.commands.txt"
        write_utf8(cmdfile, build_deck_commands(deck))
        out.parent.mkdir(parents=True, exist_ok=True)
        run_args = ["run", "--cmd-file", str(cmdfile), "--save", str(out)]
        if args.pdf:
            run_args += ["--export", str(out.with_suffix(".pdf"))]
        cli("deck", *run_args)
    print(f"wrote {out} ({len(deck['slides'])} content sections)")
    if args.pdf:
        print(f"wrote {out.with_suffix('.pdf')}")
    return 0


# ---------------------------------------------------------------- pptx inspect -> docx / xlsx


def deck_theme_name(theme: str) -> str:
    valid = [
        "DeckCraft", "Harbor", "Ember", "Meadow", "Nocturne", "Paper", "Coral Reef",
        "Slate", "Grayscale", "Ocean", "Sunset", "Forest", "Berry",
    ]
    return theme if theme in valid else "Harbor"


def inspect_pptx(pptx: Path):
    info = json.loads(cli("deck", "info", str(pptx)))
    slides = []
    ids = list(range(len(info.get("slides", []))))
    for start in range(0, len(ids), 40):
        chunk = ids[start : start + 40]
        cargs = ["run", "--in", str(pptx), "--print"]
        for i in chunk:
            cargs += ["--cmd", "slide.inspect=" + jline({"index": i})]
        out = cli("deck", *cargs)
        found = {}
        for line in out.splitlines():
            if "slide.inspect" not in line or "→" not in line:
                continue
            payload = line.split("→", 1)[1].strip()
            try:
                d = json.loads(payload)
            except Exception:
                continue
            if isinstance(d, dict) and "index" in d:
                found[d["index"]] = d
        slides.extend(found.get(i, {}) for i in chunk)
    return info, slides


def _slide_text_lines(shape):
    txt = (shape.get("text") or "").strip()
    if not txt:
        return []
    return [ln.strip() for ln in txt.replace("\r", "\n").split("\n") if ln.strip()]


def pptx_to_markdown(pptx: Path, include_notes: bool = True):
    info, slides = inspect_pptx(pptx)
    lines = []
    first = slides[0] if slides else {}
    first_is_title = first.get("layout") == "Title Slide"
    doc_title = first.get("title") if first_is_title and first.get("title") else pptx.stem
    lines.append(f"# {doc_title}")
    lines.append("")
    start = 1 if first_is_title else 0
    if first_is_title:
        subtitle = []
        for sh in first.get("shapes", []):
            if sh.get("placeholder") in ("title", "ctrTitle"):
                continue
            subtitle.extend(_slide_text_lines(sh))
        if subtitle:
            lines.extend(["\n".join(subtitle), ""])
    for i, sl in enumerate(slides[start:], start=start + 1):
        title = sl.get("title") or f"第 {i} 页"
        lines.append(f"## {title}")
        lines.append("")
        for sh in sl.get("shapes", []):
            kind = sh.get("kind")
            if kind == "placeholder" and sh.get("placeholder") in ("title", "ctrTitle"):
                continue
            if kind == "table" and sh.get("table"):
                rows = sh["table"].get("cells") or []
                if rows:
                    lines.append(md_table(rows))
                    lines.append("")
            elif kind == "chart" and sh.get("chart"):
                ch = sh["chart"]
                cats = ch.get("categories") or []
                series = ch.get("series") or []
                rows = [["类别"] + [s.get("name") or f"系列{j+1}" for j, s in enumerate(series)]]
                for r, cat in enumerate(cats):
                    row = [cat]
                    for s in series:
                        vals = s.get("values") or []
                        row.append(vals[r] if r < len(vals) else "")
                    rows.append(row)
                if len(rows) > 1 and series:
                    label = ch.get("title") or "图表数据"
                    lines.append(f"**{label}**")
                    lines.append("")
                    lines.append(md_table(rows))
                    lines.append("")
            elif kind == "picture":
                lines.append("*[图片]*")
                lines.append("")
            else:
                for ln in _slide_text_lines(sh):
                    lines.append(f"- {ln}")
                if _slide_text_lines(sh):
                    lines.append("")
        notes = (sl.get("notes") or "").strip() if include_notes else ""
        if notes:
            lines.append("> 讲稿：" + notes.replace("\n", " "))
            lines.append("")
    return "\n".join(lines).rstrip() + "\n", len(slides)


def _append_slide_images(docx: Path, pptx: Path):
    with tempfile.TemporaryDirectory(prefix="artcraft_img_") as td:
        folder = Path(td) / "pages"
        folder.mkdir()
        cli("deck", "render", str(pptx), "--all", "--scale", "1", str(folder) + os.sep)
        pngs = sorted(folder.glob("slide-*.png"))
        if not pngs:
            return
        script = {"file": str(docx), "commands": [
            {"command": "caret.docEnd"},
            {"command": "text.newParagraph"},
            {"command": "text.insert", "params": {"text": "附录：幻灯片预览", "paragraphs": True}},
            {"command": "select.paragraph"},
            {"command": "para.heading1"},
        ]}
        for p in pngs:
            script["commands"].append({"command": "caret.docEnd"})
            script["commands"].append({"command": "text.newParagraph"})
            script["commands"].append({"command": "insert.picture", "params": {"path": str(p), "width": 420}})
        sf = Path(td) / "append.json"
        write_utf8(sf, json.dumps(script, ensure_ascii=False, indent=2))
        cli("word", "run", "--script", str(sf), "--save", str(docx))


def cmd_pptx2docx(args):
    src = Path(args.input).resolve()
    out = Path(args.output).resolve()
    md, count = pptx_to_markdown(src, include_notes=not args.no_notes)
    with tempfile.TemporaryDirectory(prefix="artcraft_") as td:
        tmp = Path(td)
        mdf = tmp / "from_pptx.md"
        write_utf8(mdf, md)
        out.parent.mkdir(parents=True, exist_ok=True)
        cli("word", "convert", str(mdf), str(out))
    if args.images:
        _append_slide_images(out, src)
    if args.pdf:
        cli("word", "convert", str(out), str(out.with_suffix(".pdf")))
    print(f"wrote {out} ({count} slides -> Word)")
    if args.pdf:
        print(f"wrote {out.with_suffix('.pdf')}")
    return 0


# ---------------------------------------------------------------- xlsx helpers


def grid_info(xlsx: Path):
    return json.loads(cli("grid", "info", str(xlsx), "--json"))


def grid_values(xlsx: Path, sheet: str, rng: str):
    arg = "sheet.read=" + jline({"sheet": sheet, "range": rng})
    out = cli("grid", "run", "--in", str(xlsx), "--cmd", arg)
    for line in out.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            d = json.loads(line)
        except Exception:
            continue
        if d.get("command") == "sheet.read":
            return d.get("result", {}).get("values") or []
    return []


def grid_display_csv(xlsx: Path, sheet: str, rng: str):
    out = cli("grid", "cat", str(xlsx), "--sheet", sheet, "--range", rng, "--csv")
    return list(csv.reader(io.StringIO(out)))


def _num(v):
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, str):
        s = v.strip().replace(",", "")
        if not s:
            return None
        pct = s.endswith("%")
        if pct:
            s = s[:-1].strip()
        try:
            n = float(s)
            return n / 100.0 if pct else n
        except ValueError:
            return None
    return None


def _trim_rows(rows, max_rows=None, max_cols=None):
    rows = [list(r) for r in rows]
    while rows and all(str(c).strip() == "" for c in rows[-1]):
        rows.pop()
    while rows and any(str(r[-1]).strip() == "" for r in rows if r):
        if all(len(r) <= 1 or str(r[-1]).strip() == "" for r in rows):
            for r in rows:
                if r:
                    r.pop()
        else:
            break
    if max_rows and len(rows) > max_rows:
        rows = rows[:max_rows]
    if max_cols:
        rows = [r[:max_cols] for r in rows]
    width = max((len(r) for r in rows), default=0)
    rows = [r + [""] * (width - len(r)) for r in rows]
    return rows


def _col_letter(n: int) -> str:
    s = ""
    while n > 0:
        n, rem = divmod(n - 1, 26)
        s = chr(65 + rem) + s
    return s


def write_grid_workbook(out: Path, sheets):
    """sheets = list of (name, rows). Uses parse:false to preserve text, except numeric cells."""
    lines = ["file.new={}"]
    tmp = out.with_suffix(".tmp.xlsx")
    for idx, (name, rows) in enumerate(sheets):
        if idx == 0:
            lines.append("sheet.rename=" + jline({"name": name}))
        else:
            lines.append("home.insertSheet=" + jline({"name": name}))
            lines.append("sheet.activate=" + jline({"sheet": name}))
        if rows:
            lines.append("range.setValues=" + jline({"range": "A1", "values": rows}))
            ncols = max(len(r) for r in rows)
            last = f"A1:{_col_letter(ncols)}1"
            lines.append("home.bold=" + jline({"range": last, "on": True}))
            lines.append("home.fillColor=" + jline({"range": last, "color": "#1F4E79"}))
            lines.append("home.fontColor=" + jline({"range": last, "color": "#FFFFFF"}))
            lines.append("home.columnWidth=" + jline({"cols": f"A:{_col_letter(ncols)}", "chars": 16}))
            lines.append("insert.table=" + jline({"range": f"A1:{_col_letter(ncols)}{len(rows)}", "style": "TableStyleMedium2"}))
    lines.append("file.save=" + jline({"path": str(tmp)}))
    with tempfile.TemporaryDirectory(prefix="artcraft_") as td:
        sf = Path(td) / "book.jsonl"
        write_utf8(sf, "\n".join(lines) + "\n")
        cli("grid", "run", "--script", str(sf))
    out.parent.mkdir(parents=True, exist_ok=True)
    if tmp.exists():
        tmp.replace(out)


def cmd_xlsx2docx(args):
    src = Path(args.input).resolve()
    out = Path(args.output).resolve()
    info = grid_info(src)
    sheets = info.get("sheets") or []
    if args.sheet:
        sheets = [s for s in sheets if s.get("name") == args.sheet]
        if not sheets:
            raise SystemExit(f"sheet not found: {args.sheet}")
    title = info.get("title") or src.stem
    lines = [f"# {title}", "", f"来源：`{src.name}` · 工作表 {len(sheets)} 个", ""]
    for sh in sheets:
        name = sh["name"]
        rng = sh.get("usedRange") or "A1"
        rows = grid_display_csv(src, name, rng)
        total = len(rows)
        trimmed = _trim_rows(rows, max_rows=args.max_rows)
        lines.append(f"## 工作表：{name}")
        lines.append("")
        if not trimmed or all(all(str(c).strip() == "" for c in r) for r in trimmed):
            lines.append("（空工作表）")
            lines.append("")
            continue
        lines.append(md_table(trimmed))
        lines.append("")
        if total > len(trimmed):
            lines.append(f"*注：共 {total} 行，此处展示前 {len(trimmed)} 行，完整数据见原工作簿。*")
            lines.append("")
    with tempfile.TemporaryDirectory(prefix="artcraft_") as td:
        mdf = Path(td) / "from_xlsx.md"
        write_utf8(mdf, "\n".join(lines).rstrip() + "\n")
        out.parent.mkdir(parents=True, exist_ok=True)
        cli("word", "convert", str(mdf), str(out))
    if args.pdf:
        cli("word", "convert", str(out), str(out.with_suffix(".pdf")))
    print(f"wrote {out} ({len(sheets)} sheets -> Word)")
    if args.pdf:
        print(f"wrote {out.with_suffix('.pdf')}")
    return 0


def _sheet_chart_data(raw_rows):
    rows = _trim_rows(raw_rows)
    if len(rows) < 2:
        return None
    header = rows[0]
    data = rows[1:]
    # first contiguous column block starting at col 0 (up to first entirely blank column)
    ncols = len(header)
    block_end = ncols
    for c in range(ncols):
        if all(str(r[c]).strip() == "" for r in data):
            block_end = c
            break
    if block_end < 2:
        return None
    series_cols = []
    for c in range(1, block_end):
        col = [r[c] for r in data]
        nums = [_num(v) for v in col]
        numeric = [v for v in nums if v is not None]
        if len(numeric) >= max(2, len(data) // 2):
            series_cols.append(c)
    if not series_cols:
        return None
    # Prefer series on a comparable scale (avoids plotting 单价/数量 next to 销售额),
    # while keeping multi-series reports such as 收入/成本/利润.
    scores = {}
    for c in series_cols:
        nums = [_num(r[c]) for r in data]
        scores[c] = sum(abs(v) for v in nums if v is not None)
    top = max(scores.values()) if scores else 0
    if top > 0:
        kept = [c for c in series_cols if scores[c] >= top * 0.10]
        if kept:
            series_cols = kept
    series_cols = series_cols[:3]
    cats = []
    for i, r in enumerate(data[:12]):
        cat = str(r[0]).strip()
        cats.append(cat if cat else f"行{i+1}")
    series = []
    for c in series_cols:
        vals = []
        for r in data[:12]:
            n = _num(r[c])
            vals.append(n if n is not None else None)
        nm = str(header[c]).strip() or f"列{_col_letter(c+1)}"
        series.append({"name": nm, "values": vals})
    if not any(any(v is not None for v in s["values"]) for s in series):
        return None
    return cats, series


def cmd_xlsx2pptx(args):
    src = Path(args.input).resolve()
    out = Path(args.output).resolve()
    info = grid_info(src)
    sheets = info.get("sheets") or []
    if args.sheet:
        sheets = [s for s in sheets if s.get("name") == args.sheet]
        if not sheets:
            raise SystemExit(f"sheet not found: {args.sheet}")
    theme = deck_theme_name(args.theme)
    title = info.get("title") or src.stem
    lines = ['file.new={"blank":true}', "design.theme=" + jline({"name": theme})]
    lines.append(
        "slide.new="
        + jline({"layout": "title", "title": title, "body": "工作表：" + "、".join(s["name"] for s in sheets)})
    )
    chart_count = 0
    for sh in sheets:
        name = sh["name"]
        rng = sh.get("usedRange") or "A1"
        rows = grid_display_csv(src, name, rng)
        total_rows = len(rows)
        shown = _trim_rows(rows, max_rows=args.max_rows, max_cols=8)
        if shown and not all(all(str(c).strip() == "" for c in r) for r in shown):
            rcount, ccount = len(shown), max(len(r) for r in shown)
            ttitle = name + (f"（前 {rcount} 行）" if total_rows > rcount else "")
            lines.append("slide.new=" + jline({"layout": "titleOnly", "title": ttitle}))
            height = min(330, max(150, 42 + rcount * 40))
            lines.append(
                "insert.table="
                + jline({"rows": rcount, "cols": ccount, "rect": [70, 145, 820, height]})
            )
            for r, row in enumerate(shown):
                for c, val in enumerate(row):
                    if str(val).strip():
                        lines.append("text.set=" + jline({"text": str(val), "cell": [r, c]}))
            lines.append('table.style={"style":"medium2-accent1"}')
        raw = grid_values(src, name, rng)
        chart = _sheet_chart_data(raw)
        if chart:
            cats, series = chart
            ctype = "bar" if len(cats) > 6 else "column"
            names = " / ".join(s["name"] for s in series)
            ctitle = f"{name} · {names}"
            lines.append("slide.new=" + jline({"layout": "titleOnly", "title": f"{name} · 数据图表"}))
            lines.append(
                "insert.chart="
                + jline({"type": ctype, "rect": [100, 135, 760, 350], "categories": cats, "series": series})
            )
            lines.append(
                "chart.options="
                + jline({"title": ctitle, "legend": "b" if len(series) > 1 else None, "dataLabels": True, "gridlines": True})
            )
            chart_count += 1
    if len(lines) <= 3:
        lines.append("slide.new=" + jline({"layout": "titleOnly", "title": "（无可用数据）"}))
    with tempfile.TemporaryDirectory(prefix="artcraft_") as td:
        cf = Path(td) / "deck.commands.txt"
        write_utf8(cf, "\n".join(lines) + "\n")
        out.parent.mkdir(parents=True, exist_ok=True)
        run_args = ["run", "--cmd-file", str(cf), "--save", str(out)]
        if args.pdf:
            run_args += ["--export", str(out.with_suffix(".pdf"))]
        cli("deck", *run_args)
    print(f"wrote {out} ({len(sheets)} sheets, {chart_count} charts)")
    if args.pdf:
        print(f"wrote {out.with_suffix('.pdf')}")
    return 0


# ---------------------------------------------------------------- docx / pptx -> xlsx


def _sheet_name(raw: str, used: set) -> str:
    s = re.sub(r"[\[\]:*?/\\]", "_", raw).strip() or "Sheet"
    s = s[:31]
    base, i = s, 2
    while s in used:
        suffix = f"_{i}"
        s = s[: 31 - len(suffix)] + suffix
        i += 1
    used.add(s)
    return s


def cmd_docx2xlsx(args):
    src = Path(args.input).resolve()
    out = Path(args.output).resolve()
    with tempfile.TemporaryDirectory(prefix="artcraft_") as td:
        mdf = Path(td) / "doc.md"
        cli("word", "convert", str(src), str(mdf))
        blocks = parse_markdown(mdf.read_text(encoding="utf-8", errors="replace"))
    tables = [b["rows"] for b in blocks if b["type"] == "table"]
    used = set()
    sheets = []
    for i, rows in enumerate(tables, 1):
        sheets.append((_sheet_name(f"Table{i}", used), rows))
    if not sheets:
        # fallback: document outline as a single sheet
        rows = [["类型", "内容"]]
        for b in blocks:
            if b["type"] == "heading":
                rows.append([f"H{b['level']}", b["text"]])
            elif b.get("text"):
                rows.append([b["type"], b["text"]])
        if len(rows) == 1:
            rows.append(["info", "（文档没有可提取的表格或正文）"])
        sheets.append((_sheet_name("文档内容", used), rows))
    write_grid_workbook(out, sheets)
    print(f"wrote {out} ({len(sheets)} sheets)")
    return 0


def cmd_pptx2xlsx(args):
    src = Path(args.input).resolve()
    out = Path(args.output).resolve()
    info, slides = inspect_pptx(src)
    used = set()
    sheets = []
    for si, sl in enumerate(slides, 1):
        stitle = sl.get("title") or f"Slide{si}"
        for sh in sl.get("shapes", []):
            if sh.get("kind") == "table" and sh.get("table"):
                rows = sh["table"].get("cells") or []
                if rows:
                    sheets.append((_sheet_name(stitle, used), rows))
            elif sh.get("kind") == "chart" and sh.get("chart"):
                ch = sh["chart"]
                cats = ch.get("categories") or []
                series = ch.get("series") or []
                rows = [["类别"] + [s.get("name") or f"系列{j+1}" for j, s in enumerate(series)]]
                for r, cat in enumerate(cats):
                    row = [cat]
                    for s in series:
                        vals = s.get("values") or []
                        row.append(vals[r] if r < len(vals) else None)
                    rows.append(row)
                if len(rows) > 1:
                    sheets.append((_sheet_name(stitle + "_chart", used), rows))
    if not sheets:
        rows = [["页", "标题", "正文", "备注"]]
        for si, sl in enumerate(slides, 1):
            texts = []
            for sh in sl.get("shapes", []):
                if sh.get("kind") == "placeholder" and sh.get("placeholder") in ("title", "ctrTitle"):
                    continue
                if sh.get("kind") == "table" or sh.get("kind") == "chart":
                    continue
                texts.extend(_slide_text_lines(sh))
            rows.append([si, sl.get("title") or "", "\n".join(texts), (sl.get("notes") or "").strip()])
        sheets.append((_sheet_name("幻灯片内容", used), rows))
    write_grid_workbook(out, sheets)
    print(f"wrote {out} ({len(sheets)} sheets)")
    return 0


# ---------------------------------------------------------------- pdf -> docx / pptx


def pdf2office(src: Path, out: Path):
    steps = [
        {"tool": "doc_open", "args": {"path": str(src)}},
        {"tool": "doc_export_office", "args": {"doc": 1, "path": str(out)}},
    ]
    with tempfile.TemporaryDirectory(prefix="artcraft_") as td:
        sf = Path(td) / "pdf.json"
        write_utf8(sf, json.dumps(steps, ensure_ascii=False, indent=2))
        cli("pdf", "run", "--script", str(sf), "--report")
    print(f"wrote {out}")


def cmd_pdf2docx(args):
    pdf2office(Path(args.input).resolve(), Path(args.output).resolve())
    return 0


def cmd_pdf2pptx(args):
    pdf2office(Path(args.input).resolve(), Path(args.output).resolve())
    return 0


# ---------------------------------------------------------------- main


def main(argv=None):
    ap = argparse.ArgumentParser(description="ArtCraft local office format bridge (no network)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def add_common(p, pdf=False, theme=False):
        p.add_argument("input")
        p.add_argument("output")
        if pdf:
            p.add_argument("--pdf", action="store_true", help="also export a PDF next to the output")
        if theme:
            p.add_argument("--theme", default="Harbor", help="DeckCraft theme name (default Harbor)")

    p = sub.add_parser("docx2pptx", help="Word -> PowerPoint (editable slides + tables)")
    add_common(p, pdf=True, theme=True)

    p = sub.add_parser("pptx2docx", help="PowerPoint -> Word (titles, bullets, tables, charts, notes)")
    add_common(p, pdf=True)
    p.add_argument("--images", action="store_true", help="append rendered slide images as an appendix")
    p.add_argument("--no-notes", action="store_true", help="omit speaker notes from the Word document")

    p = sub.add_parser("xlsx2pptx", help="Excel -> PowerPoint (table slides + native charts)")
    add_common(p, pdf=True, theme=True)
    p.add_argument("--sheet", help="only convert one sheet")
    p.add_argument("--max-rows", type=int, default=12, help="max data rows per slide table (default 12)")

    p = sub.add_parser("xlsx2docx", help="Excel -> Word (one table per worksheet)")
    add_common(p, pdf=True)
    p.add_argument("--sheet", help="only convert one sheet")
    p.add_argument("--max-rows", type=int, default=60, help="max rows per table (default 60)")

    p = sub.add_parser("docx2xlsx", help="Word tables -> Excel sheets")
    add_common(p)

    p = sub.add_parser("pptx2xlsx", help="PowerPoint tables/charts -> Excel sheets")
    add_common(p)

    p = sub.add_parser("pdf2docx", help="PDF -> Word (via PdfCraft doc_export_office)")
    add_common(p)

    p = sub.add_parser("pdf2pptx", help="PDF -> PowerPoint (via PdfCraft doc_export_office)")
    add_common(p)

    args = ap.parse_args(argv)
    fn = {
        "docx2pptx": cmd_docx2pptx,
        "pptx2docx": cmd_pptx2docx,
        "xlsx2pptx": cmd_xlsx2pptx,
        "xlsx2docx": cmd_xlsx2docx,
        "docx2xlsx": cmd_docx2xlsx,
        "pptx2xlsx": cmd_pptx2xlsx,
        "pdf2docx": cmd_pdf2docx,
        "pdf2pptx": cmd_pdf2pptx,
    }[args.cmd]
    try:
        return fn(args) or 0
    except Exception as e:
        print(f"error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

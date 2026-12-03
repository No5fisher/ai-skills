#!/usr/bin/env python3
"""把 Buffett Lens 的 Markdown 报告排成投行式 PDF。

用法：python3 make_pdf.py report.md output.pdf
依赖：reportlab（pip install reportlab）。中文字体：优先使用系统中的 TrueType CJK 字体，
找不到时用 reportlab 内置的 STSong-Light（无需字体文件）。

报告开头用 --- 包裹的元数据块生成第 1 页仪表盘，字段：
company ticker exchange date price currency label oneliner confidence
thesis / kpis / watch / risks（列表，用 "- " 开头；kpis 写成 "名称: 数值"）
元数据块之后的正文按 Markdown 渲染：# ## ### 标题、段落、- / 1. 列表、| 表格 |、> 引用、代码块（三个反引号围起）、**粗体**、---。
"""
import os, re, sys
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table,
                                TableStyle, PageBreak, Preformatted, HRFlowable)

NAVY = colors.HexColor("#14284B"); GOLD = colors.HexColor("#B08D3C"); INK = colors.HexColor("#1E2329")
MUTED = colors.HexColor("#5C6470"); LINE = colors.HexColor("#D5D9DE"); BAND = colors.HexColor("#F3F4F6")


def register_fonts():
    cands = ["/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc", "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
             "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf", "/System/Library/Fonts/STHeiti Medium.ttc",
             "/Library/Fonts/Arial Unicode.ttf", "C:/Windows/Fonts/msyh.ttc", "C:/Windows/Fonts/simhei.ttf"]
    for p in cands:
        if os.path.exists(p):
            try:
                kw = {"subfontIndex": 0} if p.endswith(".ttc") else {}
                pdfmetrics.registerFont(TTFont("CJK", p, **kw))
                return "CJK"
            except Exception:
                pass
    pdfmetrics.registerFont(UnicodeCIDFont("STSong-Light"))
    return "STSong-Light"


F = register_fonts()
# 版式参数（v2：提高可读性）：正文 10.5pt、行距约 1.7 倍、段后 7pt；表格 9pt；标题与下文保持同页
BODY, LEAD = 10.5, 18
S = {
    "body": ParagraphStyle("body", fontName=F, fontSize=BODY, leading=LEAD, textColor=INK, spaceAfter=7),
    "small": ParagraphStyle("small", fontName=F, fontSize=8.5, leading=12, textColor=MUTED),
    "cell": ParagraphStyle("cell", fontName=F, fontSize=9, leading=13.5, textColor=INK),
    "celln": ParagraphStyle("celln", fontName=F, fontSize=9, leading=13.5, textColor=INK, alignment=2),
    "cellh": ParagraphStyle("cellh", fontName=F, fontSize=9, leading=13.5, textColor=colors.white),
    "h1": ParagraphStyle("h1", fontName=F, fontSize=19, leading=26, textColor=NAVY, spaceBefore=2, spaceAfter=4, keepWithNext=1),
    "h2": ParagraphStyle("h2", fontName=F, fontSize=14, leading=20, textColor=NAVY, spaceBefore=16, spaceAfter=4, keepWithNext=1),
    "h3": ParagraphStyle("h3", fontName=F, fontSize=11.5, leading=17, textColor=GOLD, spaceBefore=12, spaceAfter=4, keepWithNext=1),
    "quote": ParagraphStyle("quote", fontName=F, fontSize=BODY, leading=LEAD, textColor=NAVY, leftIndent=12, rightIndent=6,
                            borderPadding=(7, 8, 7, 8), backColor=BAND, spaceBefore=6, spaceAfter=10),
    "bullet": ParagraphStyle("bullet", fontName=F, fontSize=BODY, leading=LEAD - 0.5, textColor=INK, leftIndent=16,
                             bulletIndent=4, spaceAfter=4),
    "bullet2": ParagraphStyle("bullet2", fontName=F, fontSize=BODY - 0.5, leading=LEAD - 1.5, textColor=INK, leftIndent=30,
                              bulletIndent=18, spaceAfter=3),
    "code": ParagraphStyle("code", fontName=F, fontSize=8.5, leading=12.5, textColor=INK, backColor=BAND, leftIndent=6,
                           borderPadding=6, spaceBefore=4, spaceAfter=8),
    "dash_t": ParagraphStyle("dash_t", fontName=F, fontSize=11, leading=15, textColor=NAVY, spaceAfter=3),
    "dash_b": ParagraphStyle("dash_b", fontName=F, fontSize=9.8, leading=15, textColor=INK),
}
for _v in S.values():
    _v.wordWrap = "CJK"  # 中文按字断行，避免在数字前后的空格处提前换行
S["cellhn"] = ParagraphStyle("cellhn", parent=S["cellh"], alignment=2)
NUM = re.compile(r"^[\s+\-−~≈约]*[\d.,]+[\s%×xX倍亿万元美元pp]*([→~\-/（(].*)?$")


def inline(t):
    t = t.replace("−", "-")  # 部分中文字体缺少数学减号字形
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"\*\*(.+?)\*\*", r'<font color="#14284B">\1</font>' if F == "STSong-Light" else r'<font color="#14284B"><b>\1</b></font>', t)
    t = re.sub(r"`(.+?)`", r'<font color="#5C6470">\1</font>', t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<link href="\2" color="#14284B">\1</link>', t)
    # 依据强度标注（【事实】【推断】……）缩小、灰显，减少对正文阅读的干扰
    t = re.sub(r"(【[^】]{1,40}】)", r'<font size="8" color="#8A919B">\1</font>', t)
    return t


def parse_meta(text):
    meta, body = {}, text
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if m:
        body = text[m.end():]
        key = None
        for line in m.group(1).splitlines():
            if re.match(r"^\s*-\s+", line) and key:
                meta.setdefault(key, [])
                if isinstance(meta[key], list):
                    meta[key].append(re.sub(r"^\s*-\s+", "", line).strip())
            elif ":" in line:
                key, v = line.split(":", 1)
                key, v = key.strip(), v.strip()
                meta[key] = v if v else []
    return meta, body


def table_flow(rows, width):
    ncol = max(len(r) for r in rows)
    rows = [r + [""] * (ncol - len(r)) for r in rows]
    lens = [max(len(re.sub(r"\*\*", "", r[i])) for r in rows) + 2 for i in range(ncol)]
    tot = sum(lens)
    cw = [max(width * l / tot, 14 * mm) for l in lens]
    k = width / sum(cw); cw = [c * k for c in cw]
    isnum = lambda c: bool(NUM.match(c.replace("**", "").strip()))
    numcol = [j > 0 and sum(isnum(r[j]) for r in rows[1:] if r[j].strip()) >= max(1, 0.6 * sum(1 for r in rows[1:] if r[j].strip()))
              for j in range(ncol)]

    def sty(i, j, c):
        if i == 0:
            return S["cellhn"] if numcol[j] else S["cellh"]
        return S["celln"] if numcol[j] and isnum(c) else S["cell"]
    data = [[Paragraph(inline(c), sty(i, j, c)) for j, c in enumerate(r)] for i, r in enumerate(rows)]
    t = Table(data, colWidths=cw, repeatRows=1)
    st = [("BACKGROUND", (0, 0), (-1, 0), NAVY), ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("LINEBELOW", (0, 0), (-1, -1), 0.4, LINE), ("TOPPADDING", (0, 0), (-1, -1), 5),
          ("BOTTOMPADDING", (0, 0), (-1, -1), 5), ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
          ("LINEBELOW", (0, -1), (-1, -1), 0.8, NAVY)]
    for i in range(1, len(rows)):
        if i % 2 == 0:
            st.append(("BACKGROUND", (0, i), (-1, i), BAND))
    t.setStyle(TableStyle(st))
    return t


def md_flow(body, width):
    out, lines, i = [], body.splitlines(), 0
    para = []

    def flush():
        if para:
            out.append(Paragraph(inline(" ".join(para)), S["body"])); para.clear()
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if s.startswith("`" * 3):
            flush(); j = i + 1; buf = []
            while j < len(lines) and not lines[j].strip().startswith("`" * 3):
                buf.append(lines[j]); j += 1
            out.append(Preformatted("\n".join(buf).replace("−", "-"), S["code"])); i = j + 1; continue
        if s.startswith("|"):
            flush(); rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                    rows.append(cells)
                i += 1
            out.append(Spacer(1, 4)); out.append(table_flow(rows, width)); out.append(Spacer(1, 12)); continue
        if re.match(r"^#{1,3}\s", s):
            flush(); lvl = len(s) - len(s.lstrip("#")); txt = s[lvl:].strip()
            if lvl == 1 and out:
                out.append(PageBreak())
            out.append(Paragraph(inline(txt), S[f"h{lvl}"]))
            if lvl == 1:
                out.append(HRFlowable(width="100%", thickness=1.2, color=GOLD, spaceBefore=2, spaceAfter=12))
            elif lvl == 2:
                out.append(HRFlowable(width="100%", thickness=0.5, color=LINE, spaceBefore=1, spaceAfter=8))
        elif re.match(r"^(-|\*|\d+\.)\s", s):
            flush(); b = re.match(r"^(-|\*|\d+\.)\s", s).group(1)
            nested = len(ln) - len(ln.lstrip()) >= 2
            out.append(Paragraph(inline(s[len(b) + 1:]), S["bullet2" if nested else "bullet"],
                                 bulletText=("–" if nested else "•") if b in "-*" else b))
        elif s.startswith(">"):
            flush(); out.append(Paragraph(inline(s.lstrip("> ")), S["quote"]))
        elif s in ("---", "***"):
            flush(); out.append(HRFlowable(width="100%", thickness=0.4, color=LINE, spaceBefore=4, spaceAfter=4))
        elif not s:
            flush()
            if out and isinstance(out[-1], Paragraph) and out[-1].style.name in ("bullet", "bullet2"):
                out.append(Spacer(1, 5))
        else:
            para.append(s)
        i += 1
    flush()
    return out


def dashboard(meta, width):
    g = lambda k, d="": meta.get(k, d) if not isinstance(meta.get(k), list) else d
    L = lambda k: meta.get(k) if isinstance(meta.get(k), list) else []
    f = []
    head = Table([[Paragraph(f'<font size="18" color="white">{inline(g("company"))}</font>', S["body"]),
                   Paragraph(f'<font color="white">{inline(g("ticker"))}  |  {inline(g("exchange"))}<br/>{inline(g("date"))}'
                             + (f'<br/>{inline(g("price"))} {inline(g("currency"))}' if g("price") else "") + "</font>", S["small"])]],
                 colWidths=[width * 0.68, width * 0.32], rowHeights=[26 * mm])
    head.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), NAVY), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                              ("LEFTPADDING", (0, 0), (-1, -1), 10), ("ALIGN", (1, 0), (1, 0), "RIGHT")]))
    f += [head, Spacer(1, 4),
          Paragraph('<font color="#B08D3C">COMPANY ANALYSIS IN BUFFETT LENS  |  四大信条企业分析</font>', S["small"]), Spacer(1, 6)]
    left = [Paragraph("结论", S["dash_t"]),
            Paragraph(f'<font size="13" color="#B08D3C">{inline(g("label"))}</font>', S["dash_b"]), Spacer(1, 4),
            Paragraph(inline(g("oneliner")), S["dash_b"]), Spacer(1, 6), Paragraph("投资逻辑", S["dash_t"])]
    left += [Paragraph(inline(x), S["bullet"], bulletText="•") for x in L("thesis")]
    kp = [[Paragraph(inline(k.split(":", 1)[0]), S["cell"]), Paragraph(inline(k.split(":", 1)[1] if ":" in k else ""), S["cell"])]
          for k in L("kpis")] or [[Paragraph("—", S["cell"]), Paragraph("", S["cell"])]]
    kt = Table(kp, colWidths=[width * 0.22, width * 0.2])
    kt.setStyle(TableStyle([("LINEBELOW", (0, 0), (-1, -1), 0.4, LINE), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                            ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
    right = [Paragraph("关键指标", S["dash_t"]), Spacer(1, 2), kt]
    body = Table([[left, right]], colWidths=[width * 0.56, width * 0.44])
    body.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0)]))
    f += [body, Spacer(1, 10)]
    strip = [[Paragraph("跟踪变量", S["dash_t"]), Paragraph("主要风险", S["dash_t"])],
             [[Paragraph(inline(x), S["bullet"], bulletText="•") for x in L("watch")] or "",
              [Paragraph(inline(x), S["bullet"], bulletText="•") for x in L("risks")] or ""]]
    st = Table(strip, colWidths=[width / 2, width / 2])
    st.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), BAND), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                            ("TOPPADDING", (0, 0), (-1, -1), 5), ("LEFTPADDING", (0, 0), (-1, -1), 8)]))
    f += [st, Spacer(1, 6), Paragraph(f'信心程度：{inline(g("confidence"))}', S["small"])]
    return f


def build(md_path, pdf_path):
    meta, body = parse_meta(open(md_path, encoding="utf-8").read())
    W, H = A4; m = 19 * mm; width = W - 2 * m
    title = f'{meta.get("company", "")} {meta.get("ticker", "")}'.strip()

    def deco(c, doc):
        c.saveState(); c.setFont(F, 7.5); c.setFillColor(MUTED)
        c.drawString(m, H - 10 * mm, f"{title}  |  Company Analysis in Buffett Lens")
        c.drawRightString(W - m, H - 10 * mm, str(meta.get("date", "")))
        c.setStrokeColor(GOLD); c.setLineWidth(0.6); c.line(m, H - 11.5 * mm, W - m, H - 11.5 * mm)
        c.drawString(m, 9 * mm, "AI 辅助生成，基于公开资料，不构成投资建议。")
        c.drawRightString(W - m, 9 * mm, f"{doc.page}")
        c.restoreState()

    doc = BaseDocTemplate(pdf_path, pagesize=A4, leftMargin=m, rightMargin=m, topMargin=18 * mm, bottomMargin=17 * mm,
                          title=title, author="Company Analysis in Buffett Lens")
    fr = Frame(m, 16 * mm, width, H - 34 * mm, id="f")
    doc.addPageTemplates([PageTemplate(id="p", frames=[fr], onPage=deco)])
    story = []
    if meta:
        story += dashboard(meta, width) + [PageBreak()]
    story += md_flow(body, width)
    if story and isinstance(story[0], PageBreak):
        story = story[1:]
    doc.build(story)
    print(f"PDF 已生成：{pdf_path}（字体 {F}）")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    build(sys.argv[1], sys.argv[2])

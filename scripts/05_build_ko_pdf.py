"""2026 #170 — socket jelly-roll · AF3 10모델(native vs shuffled) · 3종 3유전자 cassette 감사논문 PDF 빌더 (ReportLab).

산출물:
  publish/socket170-jelly-roll-audit/MANUSCRIPT_KO.pdf
"""
import json
import os
import shutil

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
                                CondPageBreak, Table, TableStyle, Image, KeepTogether, Flowable,
                                NextPageTemplate)

UPDATE_TS = os.environ.get("SOCKET170_UPDATE_TS") or "2026-12-27 13:47 KST"
VERSION = "v1.0.0"
DATADATE = "2026-12-27"

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))  # workspace root
FONT_DIR = os.path.join(ROOT, "reports", "assets", "fonts")
CHART_DIR = os.path.join(PKG, "figures")
RES_DIR = os.path.join(PKG, "results")
PKG_PDF = os.path.join(PKG, "MANUSCRIPT_KO.pdf")

S = json.load(open(os.path.join(RES_DIR, "af3_summary.json")))
V = json.load(open(os.path.join(RES_DIR, "verified_numbers.json")))
P1 = json.load(open(os.path.join(RES_DIR, "phase1_verification.json")))
TAB = json.load(open(os.path.join(RES_DIR, "af3_10model_table.json")))

for name, fn in [
    ("NotoSansKR", "NotoSansKR-Regular.ttf"),
    ("NotoSansKR-Medium", "NotoSansKR-Medium.ttf"),
    ("NotoSansKR-Bold", "NotoSansKR-Bold.ttf"),
    ("NotoSerifKR-Regular", "NotoSerifKR-Regular.ttf"),
    ("NotoSerifKR-SemiBold", "NotoSerifKR-SemiBold.ttf"),
    ("NotoSerifKR-Bold", "NotoSerifKR-Bold.ttf"),
    ("NotoSerifKR-Black", "NotoSerifKR-Black.ttf"),
]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, fn)))
addMapping("NotoSansKR", 0, 0, "NotoSansKR")
addMapping("NotoSansKR", 1, 0, "NotoSansKR-Bold")
addMapping("NotoSansKR", 0, 1, "NotoSansKR")
addMapping("NotoSansKR", 1, 1, "NotoSansKR-Bold")
addMapping("NotoSerifKR", 0, 0, "NotoSerifKR-Regular")
addMapping("NotoSerifKR", 1, 0, "NotoSerifKR-Bold")

NAVY = HexColor("#1B2A41")
NAVY_SOFT = HexColor("#2C4360")
SLATE = HexColor("#54657A")
INK = HexColor("#1F2937")
MUTED = HexColor("#6B7A8C")
LIGHT = HexColor("#8A97A8")
RULE = HexColor("#CBD3DD")
RULE_LIGHT = HexColor("#E1E6EC")
PANEL = HexColor("#F4F7FA")
GOLD = HexColor("#C8A45C")
GOLD_DARK = HexColor("#8A6A2C")
GREEN = HexColor("#2B6654")
RED_DARK = HexColor("#8E4139")
TERRA = HexColor("#B05A3C")
TERRA_DARK = HexColor("#8D452C")
PURPLE = HexColor("#7B4FA0")

W, H = A4
LM = 46
RM = 46
CONTENT_W = W - LM - RM


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


SST = {}
SST["body"] = ParagraphStyle("body", fontName="NotoSansKR", fontSize=8.35, leading=13.05,
                             textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
SST["abstract"] = ParagraphStyle("abstract", fontName="NotoSansKR", fontSize=8.15, leading=12.7,
                                 textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
SST["kw"] = ParagraphStyle("kw", fontName="NotoSansKR", fontSize=7.55, leading=11.3,
                           textColor=NAVY_SOFT, alignment=TA_LEFT, wordWrap="CJK")
SST["ref"] = ParagraphStyle("ref", fontName="NotoSansKR", fontSize=6.2, leading=8.4,
                            textColor=INK, alignment=TA_LEFT, wordWrap="CJK", leftIndent=15,
                            firstLineIndent=-15, spaceAfter=1.3)
SST["small"] = ParagraphStyle("small", fontName="NotoSansKR", fontSize=7.2, leading=10.7,
                              textColor=SLATE, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=3)
SST["caption"] = ParagraphStyle("caption", fontName="NotoSansKR", fontSize=7.2, leading=10.0,
                                textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=4)
SST["note"] = ParagraphStyle("note", fontName="NotoSansKR", fontSize=6.4, leading=8.9,
                             textColor=MUTED, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=6, spaceBefore=2.5)
SST["figcap"] = ParagraphStyle("figcap", fontName="NotoSansKR", fontSize=7.15, leading=10.0,
                               textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceBefore=2.5, spaceAfter=5)
SST["h1"] = ParagraphStyle("H1", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                           textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
SST["h1plain"] = ParagraphStyle("H1plain", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                                textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
SST["h2"] = ParagraphStyle("H2", fontName="NotoSerifKR-Bold", fontSize=11.6, leading=15.8,
                           textColor=NAVY, wordWrap="CJK", spaceBefore=5.5, spaceAfter=2.1, alignment=TA_LEFT,
                           keepWithNext=1)
SST["h3"] = ParagraphStyle("h3", fontName="NotoSansKR-Bold", fontSize=9.45, leading=12.8,
                           textColor=NAVY_SOFT, wordWrap="CJK", spaceBefore=4.0, spaceAfter=1.6, alignment=TA_LEFT,
                           keepWithNext=1)
SST["cell"] = ParagraphStyle("cell", fontName="NotoSansKR", fontSize=6.9, leading=9.55,
                             textColor=INK, wordWrap="CJK", alignment=TA_LEFT)
SST["cellh"] = ParagraphStyle("cellh", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                              textColor=white, wordWrap="CJK", alignment=TA_LEFT)
SST["cellf"] = ParagraphStyle("cellf", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                              textColor=NAVY, wordWrap="CJK", alignment=TA_LEFT)
SST["kpi_l"] = ParagraphStyle("kpi_l", fontName="NotoSansKR", fontSize=6.5, leading=9.0,
                              textColor=MUTED, alignment=TA_LEFT)
SST["kpi_v"] = ParagraphStyle("kpi_v", fontName="NotoSansKR-Bold", fontSize=9.6, leading=12.6,
                              textColor=NAVY, alignment=TA_LEFT)
SST["callout_t"] = ParagraphStyle("callout_t", fontName="NotoSansKR-Bold", fontSize=7.9, leading=10.8,
                                  textColor=NAVY, alignment=TA_LEFT, spaceAfter=1.5)
SST["callout_b"] = ParagraphStyle("callout_b", fontName="NotoSansKR", fontSize=7.35, leading=11.1,
                                  textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK")


class Rule(Flowable):
    def __init__(self, width, thickness=1.0, color=GOLD, space_before=4, space_after=6, align="left"):
        Flowable.__init__(self)
        self.width = width
        self.thickness = thickness
        self.color = color
        self.sb = space_before
        self.sa = space_after
        self.align = align
        self.height = thickness + space_before + space_after

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(self.color)
        y = self.sa
        if self.align == "left":
            x = 0
        elif self.align == "center":
            x = (CONTENT_W - self.width) / 2.0
        else:
            x = CONTENT_W - self.width
        c.rect(x, y, self.width, self.thickness, fill=1, stroke=0)
        c.restoreState()


def P(text, style="body"):
    return Paragraph(text, SST[style])


def h1(num, title, need=330):
    return [CondPageBreak(need),
            Paragraph(f'<font name="NotoSansKR-Bold" size="8" color="#C8A45C">{num}</font>',
                      ParagraphStyle("h1num", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                     textColor=GOLD, spaceAfter=1)),
            Paragraph(title, SST["h1"]),
            Rule(64, 2.2, NAVY, 2, 10, "left")]


def h2(text):
    return [CondPageBreak(260), Paragraph(f'<font color="#C8A45C">▍</font> {text}', SST["h2"])]


def h3(text):
    return Paragraph(text, SST["h3"])


def make_table(data, widths, header=True, first_bold=True, font_size=7.4, leading=10.5,
               zebra=True, header_bg=NAVY, top_pad=1.8, bottom_pad=1.8, pad_lr=3.6):
    rows = []
    for i, row in enumerate(data):
        rr = []
        for j, val in enumerate(row):
            if isinstance(val, Paragraph):
                rr.append(val)
                continue
            if header and i == 0:
                st = SST["cellh"]
            elif j == 0 and first_bold:
                st = SST["cellf"]
            else:
                st = SST["cell"]
            st = ParagraphStyle(st.name + "_x", parent=st, fontSize=font_size, leading=leading)
            rr.append(Paragraph(str(val), st))
        rows.append(rr)
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds = [
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad_lr),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad_lr),
        ("TOPPADDING", (0, 0), (-1, -1), top_pad),
        ("BOTTOMPADDING", (0, 0), (-1, -1), bottom_pad),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, HexColor("#DCE2E9")),
        ("LINEABOVE", (0, 0), (-1, 0), 0.9, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.9, NAVY),
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
    ]
    if zebra and len(rows) > 2:
        for r in range(1, len(rows)):
            if r % 2 == 0:
                cmds.append(("BACKGROUND", (0, r), (-1, r), HexColor("#F5F7FA")))
    if header:
        cmds.append(("LINEBELOW", (0, 0), (-1, 0), 0.9, NAVY))
    t.setStyle(TableStyle(cmds))
    return t


def table_block(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', SST["caption"]),
             table]
    items.append(Paragraph(note, SST["note"]) if note else Spacer(1, 8))
    return KeepTogether(items)


def table_split(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', SST["caption"]),
             table]
    items.append(Paragraph(note, SST["note"]) if note else Spacer(1, 6))
    return items


def figure_block(num, fname, caption, width=None):
    width = width or CONTENT_W
    path = os.path.join(CHART_DIR, fname)
    img = Image(path)
    ratio = img.imageHeight / img.imageWidth
    img.drawWidth = width
    img.drawHeight = width * ratio
    img.hAlign = "CENTER"
    return KeepTogether([
        Spacer(1, 4), img,
        Paragraph(f'<font color="#1B2A41"><b>그림 {num}.</b></font>  {caption}', SST["figcap"]),
    ])


def callout(title, text, accent=GOLD, bg=HexColor("#F4F7FA")):
    inner = [[Paragraph(esc(title), SST["callout_t"])], [Paragraph(text, SST["callout_b"])]]
    t = Table(inner, colWidths=[CONTENT_W - 14], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3.0, accent),
        ("LEFTPADDING", (0, 0), (-1, -1), 11),
        ("RIGHTPADDING", (0, 0), (-1, -1), 11),
        ("TOPPADDING", (0, 0), (-1, 0), 7),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 1),
        ("TOPPADDING", (0, 1), (-1, 1), 1),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 8),
    ]))
    return KeepTogether([Spacer(1, 2), t, Spacer(1, 7)])


def kpi_strip(items):
    cells = []
    for label, value in items:
        cells.append([Paragraph(esc(label), SST["kpi_l"]), Paragraph(value, SST["kpi_v"])])
    inner = [[c[0] for c in cells], [c[1] for c in cells]]
    n = len(items)
    t = Table(inner, colWidths=[CONTENT_W / n] * n, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PANEL),
        ("LINEABOVE", (0, 0), (-1, 0), 1.4, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.4, RULE),
        ("LINEAFTER", (0, 0), (-2, -1), 0.4, RULE_LIGHT),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, 0), 6),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 0),
        ("TOPPADDING", (0, 1), (-1, 1), 1),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 7),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return KeepTogether([t, Spacer(1, 8)])


TITLE_KO = "Claude Conjecture #170(socket jelly-roll) 독립 감사"
SUBTITLE_KO = "Aquimonas voraii socket A0A1G6YD17 × native/shuffled tag · AF3 2종 10모델 · 3종 3유전자 cassette · 선행 감사 0팀(검색된 공개 인덱스 범위)"


def draw_cover(c, doc):
    c.saveState()
    c.setFillColor(HexColor("#FBFAF7"))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.rect(0, H - 10, W, 12, fill=1, stroke=0)
    c.rect(0, 0, 7, H, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 9)
    c.drawString(LM + 4, H - 70, "RESEARCH PAPER · PREPRINT", charSpace=2.2)
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 7.8)
    c.drawRightString(W - LM, H - 70, f"데이터 기준일 {DATADATE} (KST)  |  버전 {VERSION}")
    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, H - 84, W - LM, H - 84)

    c.setFillColor(NAVY)
    c.roundRect(LM + 4, H - 126, 500, 22, 2, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("NotoSansKR-Bold", 6.9)
    c.drawCentredString(LM + 4 + 250, H - 119.5,
                        "CLAUDE CONJECTURE #170  ·  JELLY-ROLL SOCKET  ·  IFxDGFE TAG  ·  AF3 2 JOBS / 10 MODELS  ·  3-GENOME CASSETTE")

    c.setFillColor(NAVY)
    c.setFont("NotoSerifKR-Black", 22.8)
    c.drawString(LM + 2, H - 186, "Claude Conjecture #170")
    c.setFont("NotoSerifKR-Black", 17.0)
    c.drawString(LM + 2, H - 220, "자연 분할 jelly-roll \"socket\" 독립 컴퓨테이션 감사")
    c.setFont("NotoSerifKR-Black", 16.0)
    c.drawString(LM + 2, H - 246, "native vs shuffled tag · AF3 10모델")
    c.drawString(LM + 2, H - 270, "3종 3유전자 cassette · Phase 1 재현성 감사")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Medium", 7.3)
    c.drawString(LM + 4, H - 292,
                 "Aquimonas voraii A0A1G6YD17 (mature 259 aa) × VFADGFEGDAAVP (13 aa, 17002) vs GAVDFAPFEDGVA (조성 동일 셔플, 17003) · 각 5모델")
    c.setFillColor(TERRA_DARK)
    c.setFont("NotoSansKR-Medium", 6.9)
    c.drawString(LM + 4, H - 308,
                 "— “AF3는 native tag에 작고 일관된 우위(ipTM 0.514 vs 0.462)를 주지만 셔플도 같은 포켓에 51.6–71.0 % 겹쳐 포켓 특이성 주장 불가”")
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.7)
    c.drawString(LM + 4, H - 324,
                 "AF3 2잡(10모델, seed 17002–17003) · GCF_003015185.1 / GCF_900101825.1 / GCF_014202825.1 · UniProt 4/6 DELETED → AFDB v6 복구 · 87 vs 51/69 미재현")
    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 340, 54, 2.4, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 362, "핵심 수치 — #170 socket × 13-aa tag, AF3 2종 10모델 + Phase 1 재검증", charSpace=0.6)

    px, py, pw, ph = LM + 4, H - 508, W - 2 * LM - 8, 118
    c.setFillColor(white)
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.7)
    c.roundRect(px, py, pw, ph, 3, fill=1, stroke=1)
    stats = [
        ("ipTM (NAT vs SHF)", "0.514 vs 0.462", "NAT 0.45–0.61 · SHF 0.39–0.50\n짝 Δ +0.11/+0.03/+0.03/+0.03/+0.06 (5/5)\nm0 0.61 vs 0.50", GREEN),
        ("교차 PAE 최소 (A→B)", "3.20–6.00 Å", "NAT 평균 4.24 · SHF 5.30–5.60 (평균 5.38)\n4/5에서 NAT 우세 · NAT m4 6.00 Å 예외\nΔ 평균 −1.14 Å", GOLD_DARK),
        ("tag pLDDT (Cα)", "54.19 vs 48.50", "NAT 49.33–63.39 · SHF 44.41–51.96\n5/5 NAT 우세 · Δ +5.69\n둘 다 <70 (저신뢰)", GREEN),
        ("포켓 겹침 (자기반증)", "51.6–71.0 %", "SHF vs NAT m0: 16–22 / 31잔기\nwithin-NAT(61.3–71.0 %)와 비슷\n→ 포켓 특이성 없음", TERRA),
    ]
    colw = pw / 4.0
    for i, (nm, val, sub, col) in enumerate(stats):
        cx = px + colw * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, py + 12, cx, py + ph - 12)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 6.5)
        c.drawString(cx + 7, py + ph - 20, nm)
        c.setFillColor(NAVY)
        c.setFont("NotoSerifKR-Bold", 12.6)
        c.drawString(cx + 6, py + ph - 48, val)
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR", 5.1)
        for k, line in enumerate(sub.split("\n")):
            c.drawString(cx + 7, py + ph - 64 - k * 9, line)
        c.setFillColor(col)
        c.rect(cx + 7, py + 12, 28, 1.8, fill=1, stroke=0)

    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 578, 2.2, 42, fill=1, stroke=0)
    c.setFillColor(HexColor("#33465C"))
    c.setFont("NotoSerifKR-Regular", 7.7)
    c.drawString(LM + 18, H - 550,
                 "“Phase 1은 정확히 재현된다 — 오퍼론 538,902–542,286 (3,385 bp), 3종 3유전자 cassette, UniProt 4/6 DELETED → AFDB 복구.”")
    c.drawString(LM + 18, H - 565, "“그러나 87 tagged genes는 strict 51 / loose 69로 재현되지 않고, 셔플 tag도 같은 포켓에 겹쳐 들어온다.”  — Ⅲ장")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 6.6)
    c.drawString(LM + 18, H - 580, "본 논문 Ⅲ장 결과 요지")

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 604, "가설 판정 한눈에", charSpace=0.6)
    vx, vy, vw, vh = LM + 4, H - 668, W - 2 * LM - 8, 54
    c.setFillColor(PANEL)
    c.setStrokeColor(RULE_LIGHT)
    c.roundRect(vx, vy, vw, vh, 2, fill=1, stroke=1)
    verdicts = [
        ("Phase 1 오퍼론·cassette", "재현 확인", "3,385 bp · 3종 3유전자 보존", GREEN),
        ("87 tagged genes", "미재현", "strict 51 / loose 69 · 행렬 비공개", GOLD_DARK),
        ("AF3 native vs shuffle", "약한 우세 · 특이성 없음", "ipTM +0.052 · 겹침 51.6–71.0 %", TERRA),
        ("in vitro 결합", "미검증", "AF3 ≠ 결합·친화도 증명", RED_DARK),
    ]
    vw4 = vw / 4.0
    for i, (h, deg, verdict, col) in enumerate(verdicts):
        cx = vx + vw4 * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, vy + 8, cx, vy + vh - 8)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 7.2)
        c.drawString(cx + 8, vy + vh - 14, h)
        c.setFillColor(NAVY)
        c.setFont("NotoSansKR-Medium", 6.6)
        c.drawString(cx + 8, vy + vh - 27, deg)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 6.2)
        c.drawString(cx + 8, vy + 9, verdict)

    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, 172, W - LM, 172)
    meta = [
        ("데이터 기준일", "2026-12-27 (KST)", LM + 4),
        ("작성일", "2026-12-27", LM + 118),
        ("업데이트", UPDATE_TS, LM + 192),
        ("버전", VERSION, LM + 382),
        ("작성", "Gilboda (@gilboda1), Ph.D.", LM + 406),
    ]
    for lab, val, x in meta:
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR-Bold", 6.4)
        c.drawString(x, 152, lab)
        c.setFillColor(GOLD_DARK if lab == "업데이트" else NAVY)
        c.setFont("NotoSansKR-Bold" if lab == "업데이트" else "NotoSansKR-Medium", 7.0 if lab != "작성" else 6.4)
        c.drawString(x, 135, val)
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR-Bold", 6.6)
    c.drawString(LM + 4, 106, "문서 성격 · 자원 유형")
    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Medium", 7.3)
    c.drawString(LM + 4, 89, "로컬 프리프린트 패키지(Preprint, 미투고 · DOI 미할당) — 컴퓨테이션 · 동료심사 전 · 습식 실험 없음 · 작성: Gilboda (@gilboda1), Ph.D. · 의료 조언 아님")
    c.setFillColor(GOLD_DARK)
    c.setFont("NotoSansKR-Bold", 6.1)
    c.drawString(LM + 4, 72,
                 f"업데이트: {UPDATE_TS}  ·  버전 {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  선행 감사 0팀(검색된 공개 인덱스 범위) · 로컬 패키지(미투고)")
    c.setStrokeColor(RULE_LIGHT)
    c.line(LM + 4, 56, W - LM, 56)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 6.0)
    c.drawString(LM + 4, 40,
                 "모든 수치는 scripts/00_verify_phase1.py · scripts/01_analyze_af3_10models.py로 재현 · AF3 출력은 Output Terms 적용 (좌표 재배포 없음)")
    c.drawRightString(W - LM, 40, "2026 © 길보다")
    c.restoreState()


def _header_footer(c, doc):
    if doc.page == 1:
        return
    c.saveState()
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.7)
    c.drawString(LM, H - 46, "Claude Conjecture #170(socket jelly-roll) 독립 감사 — AF3 2종 10모델 · 3종 3유전자 cassette")
    c.drawRightString(W - RM, H - 46, f"PREPRINT · 업데이트 {UPDATE_TS}")
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.6)
    c.line(LM, H - 54, W - RM, H - 54)
    c.line(LM, 46, W - RM, 46)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 6.0)
    c.drawString(LM, 33,
                 f"업데이트: {UPDATE_TS}  ·  {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  로컬 패키지(미투고 · DOI 미할당)  ·  AF3 Terms 적용  ·  의료 조언 아님")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Bold", 7.7)
    c.drawRightString(W - RM, 32.5, f"{doc.page:02d}")
    c.restoreState()


class PaperDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, pagesize=A4,
                                 leftMargin=LM, rightMargin=RM, topMargin=68, bottomMargin=62,
                                 title=TITLE_KO,
                                 author="Gilboda (@gilboda1), Ph.D.",
                                 subject="Claude Conjecture #170(socket jelly-roll) 독립 컴퓨테이션 감사 — AF3 2종 10모델 · 3종 3유전자 cassette · 선행 감사 0팀",
                                 keywords="Claude Conjecture 170; jelly-roll socket; IFxDGFE tag; VFADGFEGDAAVP; Aquimonas voraii; A0A1G6YD17; Ahniella affigens; AlphaFold Server; shuffle; pocket overlap",
                                 creator="Gilboda (@gilboda1), Ph.D.")
        frame_cover = Frame(LM, 56, CONTENT_W, H - 112, id="cover", leftPadding=0, rightPadding=0,
                            topPadding=0, bottomPadding=0)
        frame_body = Frame(LM, 56, CONTENT_W, H - 56 - 56, id="body", leftPadding=0, rightPadding=0,
                           topPadding=0, bottomPadding=0)
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame_cover], onPage=draw_cover),
            PageTemplate(id="body", frames=[frame_body], onPage=_header_footer),
        ])


# ------------------------------------------------------------------ content
def build_story():
    st = []
    st.append(NextPageTemplate("body"))
    st.append(Spacer(1, 1))
    st.append(PageBreak())

    # ================= abstract + doc info =================
    st.append(Paragraph('<font name="NotoSansKR-Bold" size="8" color="#8C6A2C">ABSTRACT · 초록</font>',
                        ParagraphStyle("ab_label", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                       textColor=GOLD_DARK, spaceAfter=2)))
    st.append(Paragraph("초록", SST["h1plain"]))
    st.append(Rule(64, 2.2, NAVY, 2, 9, "left"))
    st.append(P(
        "<b>배경.</b> Claude Conjecture #170(버전 3, 2026-12-17 공개, status conjecture/Open; <code>conjectures.claude.com/genome-gazing/170</code>)은 "
        "세균 게놈 다수가 jelly-roll 도메인의 <b>첫 β-strand를 잃은 \"socket\" 단백질</b>을 암호화하며, 수출 단백질 다수가 C-말단 <code>IFxDGFE</code>-like tag로 "
        "그 빠진 strand를 보완할 수 있다고 제안한다. 원문은 AlphaFold DB 접근번호 6개를 인용하고, <i>Ahniella affigens</i>에서 <b>87 tagged genes</b>, "
        "β-strand 보완 구조 모델(TtX122B, PDB 8Q2A), ESMFold2 공동접힘(long tag 33/34, short tag 14/17 정확 register; reversed/shuffled 대조 0/48)을 보고한다.", "abstract"))
    st.append(P(
        "<b>방법.</b> <i>Phase 1(서열·좌석 재검증):</i> <i>A. affigens</i> 기준 오퍼론 좌표와 유전자 순서, 3종 게놈(<i>A. affigens</i>·<i>Aquimonas voraii</i>·<i>Chiayiivirga flava</i>) "
        "3유전자 cassette, 원문이 인용한 6개 접근번호의 UniProt/AlphaFold DB 상태, strict 7-mer <code>[ILVMF]F.[DN]G[FY]E</code> 및 loose <code>F..G[FY][ED]</code> "
        "C-말단 tag 개수, exosortase H 주석을 재계산했다. <i>Phase 2(AlphaFold Server, AF3):</i> <b>mature</b> socket <code>A0A1G6YD17</code>(23–281, 259 aa)에 대해 "
        "2잡 × 5모델 = <b>10모델</b>: (i) <b>NAT</b> — 같은 게놈 donor <code>A0A1G6VLS4</code>의 C-말단 13잔기 tag <code>VFADGFEGDAAVP</code> (seed <b>17002</b>), "
        "(ii) <b>SHF</b> — 같은 구성(V2 F2 A3 D2 G2 E1 P1)의 조성 동일 셔플 <code>GAVDFAPFEDGVA</code>(motif 없음, 역순 아님, seed <b>17003</b>). "
        "준비된 세 번째 입력(full-length 1–281 + native tag, seed 17001)은 <b>실행하지 않았다</b>. ipTM, pTM, 교차 PAE 최소(259×13 token 블록), Cα pLDDT, 계면 접촉(≤ 4.5 Å 중원자), "
        "골격 H-bond 후보(N/O ≤ 3.5 Å), β-extension 이면각, 포켓 겹침 행렬, Kabsch Cα RMSD, template hit을 원시 AF3 출력에서 Python으로 직접 재계산했다(<code>scripts/01_analyze_af3_10models.py</code>).", "abstract"))
    st.append(P(
        "<b>결과.</b> (1) <b>Phase 1 재현.</b> 기준 오퍼론은 정확하다: <code>GCF_003015185.1</code>/<code>NZ_CP027860.1</code> <b>538,902–542,286</b>(3,385 bp)에 "
        "dockerin-type-I socket <code>WP_146151713.1</code>(288 aa) → DUF4189 partner <code>WP_106889956.1</code>(145 aa) → 대형 ASH-domain 단백질 <code>WP_106889957.1</code>(681 aa)이 "
        "모두 + strand, 간격 17+17 bp로 놓인다. 같은 <b>3유전자 cassette</b>가 <i>A. voraii</i>(281/139/434 aa; 19+39 bp)와 <i>C. flava</i>(257/160/420 aa, − strand; 23+25 bp)에도 보존된다. "
        "원문이 인용한 6개 중 <b>4/6이 UniProt에서 Inactive/DELETED</b>(<code>A0A7C5G353</code>, <code>D9PLQ0</code>, <code>A0A0Q9L7W7</code>, <code>A0A357KMR9</code>)지만 AlphaFold DB v6 mmCIF가 서열·구조를 제공한다"
        "(길이 496/267/463/428 aa; 평균 pLDDT 68.6/69.2/87.4/85.3). <i>A. affigens</i> <b>87 tagged genes는 재현되지 않는다</b>: strict 7-mer <b>51</b>, loose <b>69</b>"
        "(9-position scoring matrix 비공개 → 재현성 공백). <i>A. voraii</i> 60/77, <i>C. flava</i> 54/66. 세 게놈 모두 exosortase H 주석 보유. "
        "(2) <b>AF3 10모델 비교.</b> native tag는 <b>작지만 일관된 우세</b>를 보인다: ipTM <b>0.45–0.61(평균 0.514)</b> vs <b>0.39–0.50(평균 0.462)</b>, 5/5 짝에서 높음(Δ +0.11/+0.03/+0.03/+0.03/+0.06, 평균 +0.052; m0 0.61 vs 0.50); "
        "tag Cα pLDDT <b>49.33–63.39(평균 54.19)</b> vs <b>44.41–51.96(평균 48.50)</b>, 5/5 높음(+5.69); 교차 PAE 최소(A→B) <b>3.20–6.00 Å(평균 4.24)</b> vs <b>5.30–5.60 Å(평균 5.38)</b>, "
        "4/5에서 낮음(NAT m4 6.00 Å 예외); 골격 H-bond 후보 <b>5–9</b> vs <b>2–5</b>, 5/5 높음. socket pLDDT는 96.07–96.98로 높고 두 실행에서 동일하며 pTM 0.92–0.93 — "
        "socket fold는 확신, tag는 저신뢰이며 <b>ipTM &lt; 0.8, tag pLDDT &lt; 70</b>인 모델이 하나도 없다. "
        "(3) <b>포켓 겹침 — 핵심 자기반증.</b> NAT m0에서 <b>31개</b> socket 잔기가 tag와 접촉(≤ 4.5 Å; full-length 23–30, 42–47, 51–53, 61–64, 72–80, 182, 194–201). "
        "셔플 tag도 5모델 모두 <b>같은 표면 패치</b>에 접촉한다: NAT m0 기준 <b>16–22 / 31잔기(51.6–71.0 %; 18/21/22/22/16)</b>, Jaccard 0.444–0.808. "
        "이는 within-native 변동(NAT m1–m4 vs m0: 19–22/31, 61.3–71.0 %)과 거의 비슷하다. NAT 합의 포켓(≥3/5) 28잔기, SHF 합의 25잔기 중 <b>24개</b>가 NAT 합의와 겹친다. "
        "(4) <b>수렴.</b> socket Cα RMSD는 실행 내 0.28–0.55 Å지만 tag 자세는 수렴하지 않는다: socket 259 Cα 정렬 후 run m0 대비 tag Cα pose RMSD <b>0–23.8 Å(NAT)</b>, <b>0–18.2 Å(SHF)</b>; "
        "NAT–SHF 간 tag pose 7.0–22.0 Å. (5) <b>Template hit.</b> 양쪽 tag 사슬 모두 AF3 template를 받았다(NAT 6CGR·1RM8; SHF 1D5W·5NKZ·2MXZ), socket은 2Y3N(Phase 1에서 확인한 type II cohesin–dockerin)·1DAQ·2MTE·2CCL 공통 — "
        "대칭적 de novo 시험이 아니다. (6) <b>선행 감사.</b> 검색된 공개 인덱스(Zenodo 스냅샷·GitHub·Europe PMC·OpenAlex·Crossref·PostPrint·캐시 웹)에서 전담 감사 0팀; X 미검색 [미확인].", "abstract"))
    st.append(P(
        "<b>결론.</b> Phase 1 서열 감사는 공개 데이터로 재현된다(정확한 오퍼론; 보존된 3유전자 cassette; 4/6 UniProt 삭제 링크는 AlphaFold DB로 복구; 87 tagged genes는 행렬 비공개로 재현 불가). "
        "AF3 10모델 시험은 <b>native tag에 작고 일관된 신뢰도 우위를 주지만, 셔플도 같은 socket 표면 패치에 comparable하게 접촉하며 어느 실행도 단일 tag 자세로 수렴하지 않음</b>을 보인다. "
        "이것은 결합·친화도·생체 내 기능의 증거가 <b>아니다</b>: 결합은 미검증, 작업당 5모델은 한 seed, 셔플은 AF3에서 non-binder가 아니며, native–shuffle 격차(ipTM 평균 +0.052; pLDDT +5.7; PAE −1.1 Å)는 저신뢰 영역에 있다. "
        "결정적 다음 단계는 정제 socket + 합성 native/셔플 tag 펩타이드의 결합 실험(ITC/SPR, pull-down), 여러 tag에 대한 대칭적 template-free AF3/ESMFold 시험, 포켓 변이체 실험이다.", "abstract"))
    st.append(Spacer(1, 2))
    st.append(P("<b>키워드:</b> Claude Conjecture #170 · jelly-roll socket · strand complementation · IFxDGFE tag · VFADGFEGDAAVP · Aquimonas voraii · A0A1G6YD17 · "
                "Ahniella affigens · Chiayiivirga flava · DUF4189 · dockerin · AlphaFold Server · AlphaFold 3 · 조성 일치 셔플 · 포켓 겹침 · ipTM · PAE · pLDDT", "kw"))
    st.append(Spacer(1, 8))

    docinfo = [
        ["항목", "값"],
        ["제목", "Claude Conjecture #170(socket jelly-roll) 독립 컴퓨테이션 감사 — Aquimonas voraii socket A0A1G6YD17의 native vs 조성 동일 셔플 tag AF3 2종 10모델, 3종 3유전자 cassette, Phase 1 재현성 감사"],
        ["저자 · ORCID", "Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561"],
        ["버전 · 자원 유형", f"{VERSION} · <b>프리프린트(Preprint)</b> — 컴퓨테이션 기반, 동료심사 전, 습식 실험 없음"],
        ["상태", "로컬 preprint 패키지(미투고 · DOI 미할당) · 공개 GitHub push/Zenodo 없음"],
        ["<b>업데이트</b>", f"<b>업데이트: {UPDATE_TS}</b>"],
        ["데이터 기준일", "2026-12-27 (KST): AF3 2잡(10모델), NCBI RefSeq GFF/proteome 3종, UniProt REST, AlphaFold DB v6, 원문 page JSON"],
        ["AF3 입력", "3건: <code>mature_native</code> (socket 259 + <code>VFADGFEGDAAVP</code>, seed 17002) · <code>mature_shuffled</code> (socket 259 + <code>GAVDFAPFEDGVA</code>, seed 17003) 실행; <code>full_native</code> (281 + 태그, seed 17001) 미실행"],
        ["라이선스", "코드 MIT · 문서·표·그림 CC BY 4.0 · AF3 파생 데이터는 AlphaFold Server Output Terms of Use"],
        ["정직성 고지", "검색된 공개 인덱스(Zenodo·GitHub·Europe PMC·OpenAlex·Crossref·PostPrint·캐시 웹, 2026-12-27)에서 #170 선행 감사 0팀 — 우선권 주장 아님(X 미검색). 결합 미검증. 셔플도 같은 포켓 51.6–71.0 %. 5모델=한 seed(독립 반복 아님). GTDB genome-wide 수치는 [미확인]."],
    ]
    st.append(table_block(1, "문서 정보", make_table(docinfo, [82, 421], font_size=6.8, leading=9.0)))

    verhist = [
        ["버전", "작성일 · 업데이트", "내용"],
        ["<b>v1.0.0</b>", f"2026-12-27<br/><b>업데이트: {UPDATE_TS}</b>",
         "초판(로컬 전용 패키지, <code>publish/socket170-jelly-roll-audit/</code>; 미투고 · DOI 미할당). Phase 1 재검증(<code>scripts/00_verify_phase1.py</code> → <code>results/phase1_verification.json</code>), "
         "AF3 2잡·10모델 원시 출력 전수 재계산(<code>scripts/01_analyze_af3_10models.py</code> → <code>results/af3_10model_table.csv/.json</code>, <code>af3_summary.json</code>, <code>verified_numbers.json</code>), "
         "그림 1–3(300 dpi PNG+PDF), 선행 감사 원장, 10모델 전체 표(표 A1), 주장별 판정(표 B1)."],
        ["—", f"<b>{UPDATE_TS}</b>",
         "문서 최종 업데이트 시각 — 표지·문서정보표(표 1)·모든 페이지 머리글/꼬리글·본 버전 이력에 동일 기재. ORCID 0009-0007-7658-6561; AF3 2잡(10모델) 실행 명시."],
    ]
    st.append(table_block(2, "버전 이력", make_table(verhist, [40, 102, 361], font_size=6.8, leading=9.0)))

    # ================= Ⅰ. 서론 =================
    st.extend(h1("Ⅰ", "서론"))
    st.extend(h2("1.1 난제 #170이 주장하는 것"))
    st.append(P(
        "Claude Conjecture #170(Anthropic, 버전 3, 2026-12-17 공개; <code>content_sha256 3caf5ce0…2595e9</code>; status conjecture/Open; <code>conjectures.claude.com/genome-gazing/170</code>)의 제목은 "
        "«자연 분할 jelly-roll 도메인이 하나의 단백질이 수십 개의 수출 세균 단백질에 결합하도록 할 수 있다»이다[1]. 카드 문구는 «수백 개 세균 게놈이 β-strand가 없는 것으로 예측되는 단백질을 암호화하고, "
        "수십 개 단백질이 그 strand를 닮은 motif로 끝난다»이다. 원문 주장은 다음 6가지다.", "body"))
    t_claims = [
        ["#", "난제 #170 주장", "원문이 댄 근거"],
        ["C1", "세균 게놈 다수에 jelly-roll 첫 β-strand를 잃은 \"socket\" 단백질. GTDB 199,214 genome(종 1개/genome) 중 546 socket, 478(87.5 %)이 C-말단 <code>IFxDGFE</code>-like tag ≥3개; socket 없는 198,668개 중 250개(0.13 %)만 ≥3개 → 약 696배.", "GTDB genome, 9-position scoring matrix"],
        ["C2", "Tags는 수출 단백질 C-말단에 집중: 9 clade 508 socket genome에서 stop codon 19잔기 이내 motif 21,187 vs 같은 길이 직전 window 421; genome당 median 36; 76 % predicted export signal; tag-rich(≥8) 40/40에 socket, tag-poor(≤1) 5/710; phylogenetic contrast 17/20.", "9 clade genome, signal peptide"],
        ["C3", "Socket–tag 보완성: whole domain 450개 중 445개에서 <code>IFxDGFE</code>-like motif 4–11잔기 뒤에 Trp; socket Trp 보유 → short tag(12,769 vs 61), Trp 상실 → long tag(6,887 vs 34); whole domain 765개에서 공진화 coupling(z = 3.5).", "motif·Trp 계수"],
        ["C4", "구조 모델상 socket은 TtX122B(PDB 8Q2A) 잔기 39–50 이후부터만 Foldseek 정렬되는 jelly-roll; ESMFold2 공동접힘에서 long tag 33/34, short tag 14/17이 올바른 register, reversed/shuffled 대조 0/48; A0A357KMR9 TM 0.71(207 aa 기준)·0.38(428 aa 기준); whole domain A0A7C5G353 vs 8Q2A TM 0.65.", "AlphaFold DB 접근번호 6개, Foldseek, ESMFold2"],
        ["C5", "Anchor/sorting signal 가능성: 536 socket 중 325 unanchored, 42 SLH, 169 dockerin; dockerin socket 중 135/169는 이웃 유전자가 cohesin; tag-rich Xanthomonadales 전부에 exosortase H.", "genome context, domain 주석"],
        ["C6", "Follow-up: tagged 단백질 동족체가 whole jelly-roll을 가진 경우 771/3,744 vs untagged 79/7,200; dockerin socket–cohesin adaptor가 여러 단백질을 세포에 간접 고정할 수 있음.", "homology 계수"],
    ]
    st.append(table_block(3, "난제 #170 주장 요약 (원문 [1] Version 3)", make_table(t_claims, [22, 330, 151], font_size=6.5, leading=8.8)))
    st.append(P(
        "원문이 스스로 인정한 한계: (a) socket과 tag의 공존은 <b>공통 조상(shared descent)</b> 때문일 수 있고 결합이 아닐 수 있다; (b) phylogenetic contrast 일부 반복은 70 % 기대에 못 미침; "
        "(c) ESMFold2에서 long tag는 다른 세균 속 tag도 33/33 붙고 단일 잔기 변이도 대부분 붙음; (d) <b>결합은 실험적으로 전혀 시험되지 않음</b>; (e) tag는 C-말단 sorting signal일 수 있다.", "body"))

    st.extend(h2("1.2 이 감사의 범위와 선행 감사 원장"))
    st.append(P(
        "이 패키지는 <b>공개 데이터와 AlphaFold Server로 답할 수 있는 좁은 질문</b>만 다룬다: (i) Phase 1 서열·좌석 감사(오퍼론 좌표, 3종 cassette, UniProt/AFDB 상태, 87 tagged genes, exosortase H)가 재현되는가? "
        "(ii) AF3가 native 13잔기 donor tag <code>VFADGFEGDAAVP</code>를 <b>조성 동일 셔플</b> 13잔기 tag와 다르게 mature socket에 배치하는가? "
        "(iii) 신뢰도(ipTM·pTM·PAE), tag pLDDT, 계면 접촉, 포켓 겹침은 어떻게 비교되는가? 결합·친화도·기능은 시험하지 않으며, 원문의 GTDB genome-wide 통계와 ESMFold2 공동접힘은 재계산하지 않았다.", "body"))
    t_prior = [
        ["출처", "이번 조회(2026-12-27)", "#170 관련 결과", "판정"],
        ["Conjectures 사이트", "page JSON·index revision 1797962665", "#170 Version 3, status conjecture, status_changed_at null, is_work_active 없음 → Open", "원문 페이지만"],
        ["Zenodo", "11:39 KST 스카우팅 스냅샷: \"Claude Conjectures\" 36건 + \"Claude Conjecture\" 29건 전수 매핑; 12시경 직접 재조회는 Cloudflare 403", "전담 #170 레코드 0건", "전담 0건(스냅샷) [선행검증]"],
        ["GitHub", "Claude Conjecture 170 · socket jelly roll · IFxDGFE · jelly-roll socket · conjecture-170", "관련 repo 0(conjecture-170 4건은 무관 수학 repo); qedcheck/ai-scientist-audit-2026 · LBD-Literature-Based-Discovery/conjecture-lab에 #170 전담 없음", "0건"],
        ["Europe PMC", "\"Claude Conjecture\" AND 170 · \"Claude Conjectures\" AND socket · \"IFxDGFE\" · \"naturally split jelly-roll\" · socket AND jelly-roll AND bacteria", "관련 논문 0건(무관 구조생물학 7건)", "0건"],
        ["OpenAlex / Crossref", "naturally split jelly-roll · IFxDGFE · socket jelly-roll bacteria", "관련 논문 0건", "0건"],
        ["PostPrint", "site:postprint.net", "270건 메타 claim–evidence 감사만 존재(예: Yanfeng Liu); #170 데이터 감사 아님", "메타 1건, 전담 0건"],
        ["일반 웹(캐시)", "원문 제목·socket jelly-roll bacterial exported tag", "Anthropic 페이지·그랜트 안내·뉴스; #170 전담 감사·프리프린트 없음", "0건"],
        ["X (Twitter)", "미검색", "—", "[미확인]"],
    ]
    st.append(table_block(4, "선행 감사 원장(검색된 공개 인덱스 범위)", make_table(t_prior, [64, 150, 218, 71], font_size=6.3, leading=8.6)))
    st.append(P(
        "<b>범위 명시:</b> 검색된 공개 인덱스에서 #170 <b>전담 독립 감사 0팀</b>이다. 270건 전체를 메타 수준으로 훑은 감사(Saluca, Liu, papipablito7, qedcheck 등)는 전담 카운트에서 제외했으나 존재를 인정한다. "
        "<b>우선권 주장이 아니다</b>; X 답글·비공개 슬랙·미공개 프리프린트는 검색 범위 밖이다.", "body"))

    # ================= Ⅱ. 방법 =================
    st.extend(h1("Ⅱ", "방법"))
    st.extend(h2("2.1 Phase 1 재검증"))
    st.append(P(
        "<code>scripts/00_verify_phase1.py</code>는 <code>research/socket-170/raw/</code>(비배포 공개 원자료)와 <code>inputs/</code>의 AF3 입력 JSON을 읽어 다음을 재계산한다: 원문 page 메타데이터; "
        "NCBI GFF에서 <i>A. affigens</i> 기준 오퍼론 좌표·간격; 3종 게놈(GCF_003015185.1 · GCF_900101825.1 · GCF_014202825.1)의 GFF·단백질 FASTA로 3유전자 cassette; "
        "Pairwise BLOSUM62 local 정렬(Biopython PairwiseAligner, local, open −10, extend −0.5; identity = identities / alignment columns)과 Phase 1 보고값 병기; "
        "stop codon 19잔기 이내 strict 7-mer <code>[ILVMF]F.[DN]G[FY]E</code>·loose <code>F..G[FY][ED]</code> tag 계수; 원문 인용 6개 접근번호의 UniProt 상태와 AlphaFold DB v6 mmCIF 길이·평균 Cα pLDDT; exosortase H 주석.", "body"))
    st.extend(h2("2.2 AlphaFold Server 입력 설계 (2잡 실행, 10모델)"))
    t_in = [
        ["Job", "파일 (<code>inputs/</code>)", "체인 A (socket)", "체인 B (13-aa tag)", "총 aa", "Seed", "상태"],
        ["<b>NAT</b>", "<code>af3_170_…_mature_native.json</code>", "mature 23–281 (259 aa)", "<code>VFADGFEGDAAVP</code> (native; 같은 게놈 donor <code>A0A1G6VLS4</code> C-말단 13잔기)", "272", "17002", "<b>실행, 5모델</b>"],
        ["<b>SHF</b>", "<code>af3_170_…_mature_shuffled.json</code>", "mature 23–281 (259 aa)", "<code>GAVDFAPFEDGVA</code> (조성 동일 셔플 V2 F2 A3 D2 G2 E1 P1; motif 없음; 역순 아님)", "272", "17003", "<b>실행, 5모델</b>"],
        ["full", "<code>af3_170_…_full_native.json</code>", "full 1–281 (281 aa)", "<code>VFADGFEGDAAVP</code>", "294", "17001", "준비, <b>미실행</b>"],
    ]
    st.append(table_block(5, "AF3 입력 3종 — 실행은 mature 2종(10모델)만", make_table(t_in, [24, 118, 66, 165, 27, 30, 73], font_size=6.2, leading=8.5)))
    st.append(P(
        "• <b>Donor tag:</b> 같은 게놈 donor <code>A0A1G6VLS4</code>(<i>Aquimonas voraii</i>, 170 aa, signal 1–23, F5/8 type C domain protein)의 C-말단 13잔기 158–170 <code>VFADGFEGDAAVP</code>. "
        "그 7-mer <code>VFADGFE</code>는 Aquimonas proteome strict 60개 중 <b>9회로 가장 흔한 변이형</b> — 한 변이형만 고르는 cherry-pick을 줄였다. 단 donor 1개·13-aa short tag 1개로 60-tag 전체 대표성은 없다. "
        "• 실행 두 잡의 AF3 <code>*_job_request.json</code>은 <code>inputs/</code> JSON과 이름·seed·사슬 서열·길이가 모두 일치한다(<code>results/verified_numbers.json → job_checks</code>). "
        "• 모든 입력은 <code>dialect alphafoldserver</code> v3, 단백질 사슬 2개(<code>count 1</code>, <code>useStructureTemplate true</code>), 리간드·이온 없음.", "body"))
    st.extend(h2("2.3 10모델 전수 재계산 정의"))
    st.append(P(
        "◦ <b>ipTM · pTM · ranking_score · has_clash · fraction_disordered · chain_iptm/chain_ptm</b>: <code>summary_confidences_*.json</code>에서 그대로. "
        "◦ <b>교차 PAE 최소(Å)</b>: <code>full_data_*.json</code>의 token-level PAE 행렬에서 259×13 오프대각 블록의 최소값 — 방향별 <code>PAE[A,B]</code>(본문 기준값)와 <code>PAE[B,A]</code>; "
        "<code>summary_confidences.chain_pair_pae_min</code>은 같은 값을 ~0.05 Å 정밀도로 담아 함께 저장. "
        "◦ <b>pLDDT</b>: Cα 원자(mmCIF <code>B_iso_or_equiv</code>) 평균 — socket 체인 A(259 Cα), tag 체인 B(13 Cα; min/max), 전체(272). "
        "◦ <b>계면</b>: tag–socket 최소 중원자 거리; chain A 중 tag와 ≤4.5 Å인 잔기 수·목록(포켓 접촉 잔기); chain B 중 ≤4.5 Å 잔기 수; 골격 N/O 원자 쌍 ≤3.5 Å(H-bond 후보). "
        "◦ <b>β-extended</b>: tag 내부 잔기(2–12) 중 −160° ≤ φ ≤ −50°, 100° ≤ ψ ≤ 180°. "
        "◦ <b>포켓 겹침</b>: 기준 포켓 = NAT model 0의 31개 chain A 접촉 잔기(mature 번호; full-length = mature + 22). 겹침 = |pocket(model) ∩ pocket(NAT m0)| 및 31 대비 %, "
        "5×5 NAT×SHF 행렬(개수·NAT_i 포켓 대비 %·Jaccard), 합의 포켓(실행 내 ≥3/5 모델 접촉). "
        "◦ <b>Kabsch Cα RMSD</b>(SVD 강체 중첩, 반사 제외): 실행 내 5×5(전체 272 Cα, socket 259 Cα); tag pose 편차 = 각 모델의 259 socket Cα를 run m0에 중첩한 뒤 13 tag Cα RMSD; 그 좌표계의 tag centroid 이동; NAT_i vs SHF_j 교차 tag pose 편차. "
        "◦ <b>Template hit</b>: <code>templates/*_query_to_hit.json</code>과 대응 template CIF 헤더(<code>data_XXXX</code>)의 PDB entry id.", "body"))
    st.extend(h2("2.4 소프트웨어"))
    st.append(P("Python 3.12 · numpy 2.5.4 · pandas 3.1.2 · matplotlib 3.11.2 · Biopython 1.89 · ReportLab 5.1.0 · PyMuPDF 2.1. 재현 명령은 Ⅵ장.", "note"))

    # ================= Ⅲ. 결과 =================
    st.extend(h1("Ⅲ", "결과"))
    st.extend(h2("3.1 Phase 1 재검증: 정확한 오퍼론, 보존된 3유전자 cassette (그림 3A)"))
    t_syn = [
        ["게놈 (assembly)", "Contig", "1) Socket (dockerin)", "2) DUF4189 partner / cohesin-like", "3) 대형 ASH-domain 단백질", "간격 (bp)", "Strand"],
        ["<i>Ahniella affigens</i><br/>GCF_003015185.1", "NZ_CP027860.1", "<code>WP_146151713.1</code> · 288 aa<br/>538,902–539,768", "<code>WP_106889956.1</code> · 145 aa<br/>539,786–540,223", "<code>WP_106889957.1</code> · 681 aa<br/>540,241–542,286", "17, 17", "+"],
        ["<i>Aquimonas voraii</i><br/>GCF_900101825.1", "NZ_FNAG01000009.1", "<code>WP_143006680.1</code> (= A0A1G6YD17) · 281 aa<br/>76,900–77,745", "<code>WP_091243787.1</code> · 139 aa<br/>77,765–78,184", "<code>WP_143006681.1</code> · 434 aa<br/>78,224–79,528", "19, 39", "+"],
        ["<i>Chiayiivirga flava</i><br/>GCF_014202825.1", "NZ_JACHHP010000001.1", "<code>WP_183959838.1</code> · 257 aa<br/>1,009,101–1,009,874", "<code>WP_183959837.1</code> (= A0A7W8FZL3) · 160 aa<br/>1,008,595–1,009,077", "<code>WP_183959836.1</code> · 420 aa<br/>1,007,307–1,008,569", "23, 25", "−"],
    ]
    st.extend(table_split(6, "3종 게놈의 3유전자 cassette — socket → DUF4189 partner → 대형 ASH-domain 단백질", make_table(t_syn, [76, 64, 92, 92, 92, 40, 36], font_size=6.0, leading=8.2)))
    st.append(P(
        "• <i>A. affigens</i> 전체 span은 <b>538,902–542,286 = 3,385 bp</b>로 원문 좌표와 정확히 일치한다. 3유전자 모두 연속(+ strand: <i>A. affigens</i>·<i>A. voraii</i>; − strand: <i>C. flava</i>), 간격 17–39 bp. "
        "• 8개 짝 모두 BLOSUM62 local 정렬이 상동성을 검출한다. 이 패키지 재계산 identity(정렬 열 기준, %): <b>socket 34.6–41.8</b>, <b>partner 20.6–29.4</b>, <b>대형 단백질 23.4–38.3</b>. "
        "Phase 1 감사 보고값은 각각 38.4–43.6 %, 21.1–32.1 %, 32.0–42.2 %였고, 절대값은 gap penalty 설정에 따라 달라지지만 모든 짝이 뚜렷한 상동체라는 결론은 같다. "
        "• <b>한계:</b> 3종만 확인했고 536 socket 전체 보존율은 계산하지 않았다. \"cohesin-like\" partner는 <i>A. affigens</i>에서 Pfam <b>DUF4189</b>(PF13827)로만 주석되며 canonical cohesin(PF00963)은 없다. 대형 단백질의 surface anchor 역할은 가설이다.", "body"))
    st.append(figure_block(1, "fig3_socket170_cassette_and_audit_summary.png",
                           "Phase 1 서열 감사 요약. (A) 3종 게놈 3유전자 cassette(전사 방향으로 도시; 좌표·길이·간격), (B) 원문 인용 6개 접근번호의 UniProt 상태와 AlphaFold DB v6 복구(평균 Cα pLDDT; 4/6 DELETED), "
                           "(C) <i>A. affigens</i> \"87 tagged genes\" 미재현 — strict 51 / loose 69(원문 9-position matrix 비공개). 출처: NCBI RefSeq, UniProt, AlphaFold DB v6; <code>scripts/00_verify_phase1.py</code>.", width=CONTENT_W))

    st.extend(h2("3.2 UniProt 삭제와 \"87 tagged genes\" 미재현 (그림 3B–C)"))
    t_six = [
        ["Accession", "UniProt 상태 (2026-12-27)", "기관 (AFDB)", "AFDB v6 길이 (aa)", "AFDB 평균 Cα pLDDT"],
        ["<code>A0A7C5G353</code>", "<b>Inactive — DELETED</b> (Not part of a reference proteome)", "Chromatiales bacterium", "496", "68.6"],
        ["<code>D9PLQ0</code>", "<b>Inactive — DELETED</b>", "sediment metagenome", "267", "69.2"],
        ["<code>A0A0Q9L7W7</code>", "<b>Inactive — DELETED</b>", "Arthrobacter sp. Soil736", "463", "87.4"],
        ["<code>A0A357KMR9</code>", "<b>Inactive — DELETED</b>", "Gammaproteobacteria bacterium", "428", "85.3"],
        ["<code>A0A1G6YD17</code>", "active (TrEMBL)", "Aquimonas voraii", "281", "82.5"],
        ["<code>A0A7W8FZL3</code>", "active (TrEMBL)", "Chiayiivirga flava", "160", "83.2"],
    ]
    st.append(table_block(7, "원문이 인용한 AlphaFold DB 후보 6개의 UniProt 상태와 AFDB v6 복구", make_table(t_six, [68, 160, 138, 62, 75], font_size=6.5, leading=8.8)))
    st.append(P(
        "• <b>원문 링크 4/6이 UniProt에서 삭제</b> 상태이지만 AlphaFold DB v6 mmCIF(<code>AF-&lt;acc&gt;-F1-model_v6.cif</code>)가 서열·좌표를 제공해 길이·pLDDT를 복구했다(길이는 AFDB API <code>uniprotStart/End</code>와 정확히 일치). "
        "• <b>87 tagged genes는 재현되지 않는다.</b> <i>A. affigens</i> proteome 4,590개 서열에서 stop codon 19잔기 이내 strict 7-mer <code>[ILVMF]F.[DN]G[FY]E</code> <b>51개</b>(51 unique), "
        "loose <code>F..G[FY][ED]</code> <b>69개</b>. 원문은 9-position matrix를 사용했다고만 하고 행렬을 공개하지 않아 87은 공개 데이터로 재현할 수 없다 — <b>재현성 공백</b>이며 오류의 증명은 아니다. "
        "<i>A. voraii</i> 60 strict / 77 loose, <i>C. flava</i> 54 / 66. 세 게놈 모두 exosortase H가 주석되어 있다(예: <i>A. affigens</i> <code>WP_106891407.1</code>).", "body"))

    st.extend(h2("3.3 AF3 10모델 비교 — 신뢰도·pLDDT·PAE (그림 1; 표 8)"))
    t_af3 = [
        ["지표", "NAT — native tag VFADGFEGDAAVP (17002)", "SHF — shuffled tag GAVDFAPFEDGVA (17003)", "짝 Δ (NAT − SHF)"],
        ["<b>ipTM</b>", "<b>0.45–0.61</b> (평균 <b>0.514</b>; m0 0.61)", "<b>0.39–0.50</b> (평균 <b>0.462</b>; m0 0.50)", "+0.11/+0.03/+0.03/+0.03/+0.06 (5/5 높음); 평균 <b>+0.052</b>"],
        ["pTM", "0.92–0.93", "0.92 (5모델)", "+0.002"],
        ["교차 PAE 최소 A→B (Å)", "<b>3.20–6.00</b> (평균 4.24)", "<b>5.30–5.60</b> (평균 5.38)", "−2.1/−2.1/−0.8/−1.4/+0.7 (4/5 낮음); 평균 <b>−1.14</b>"],
        ["교차 PAE 최소 B→A (Å)", "4.70–7.50 (평균 5.86)", "7.00–9.20 (평균 7.58)", "평균 −1.72"],
        ["평균 PAE A→B (Å)", "8.27–10.95 (평균 9.59)", "9.60–12.23 (평균 10.18)", "평균 −0.59"],
        ["A→B PAE<8 Å 쌍 (3,367 중)", "729–1,700 (평균 1,348)", "245–900 (평균 743)", "평균 +605"],
        ["<b>tag pLDDT (Cα 평균)</b>", "<b>49.33–63.39</b> (평균 <b>54.19</b>; m0 63.39)", "<b>44.41–51.96</b> (평균 <b>48.50</b>; m0 51.96)", "+11.43/+4.62/+2.54/+4.94/+4.92 (5/5 높음); 평균 <b>+5.69</b>"],
        ["socket pLDDT (259 Cα)", "96.54–96.98", "96.07–96.50", "평균 +0.46"],
        ["전체 pLDDT (272 Cα)", "94.30–95.37", "93.60–94.26", "평균 +0.70"],
        ["계면 최소 중원자 거리 (Å)", "1.62–2.67", "2.20–2.59", "—"],
        ["socket 접촉 잔기 ≤4.5 Å", "22–31 (평균 26.2; m0 <b>31</b>)", "21–29 (평균 25.0; m0 23)", "평균 +1.2 (혼재)"],
        ["tag 접촉 잔기 ≤4.5 Å (13 중)", "8–13 (평균 10.8)", "10–12 (평균 10.8)", "평균 0.0"],
        ["<b>골격 H-bond 후보 (N/O ≤3.5 Å)</b>", "<b>5–9</b> (평균 6.6)", "<b>2–5</b> (평균 2.8)", "+2/+6/+4/+4/+3 (5/5 높음); 평균 <b>+3.8</b>"],
        ["β-extended 내부 잔기 (11 중)", "4–7 (평균 5.8)", "3–8 (평균 6.6)", "평균 −0.8"],
        ["ranking_score", "0.57–0.70", "0.52–0.61", "평균 +0.042"],
        ["has_clash ·<br/>fraction_disordered", "0.0 · 0.05 (전부)", "0.0 · 0.05 (전부)", "—"],
    ]
    st.extend(table_split(8, "AF3 2종 10모델 요약(각 seed 5모델의 범위; <code>scripts/01_analyze_af3_10models.py</code> 재계산)", make_table(t_af3, [104, 148, 148, 103], font_size=6.2, leading=8.4)))
    st.append(P(
        "<b>작지만 일관된 native 우세.</b> ipTM, tag pLDDT, 골격 H-bond 후보는 <b>5/5</b> 모델 짝에서 native가 높고, PAE 최소는 <b>4/5</b>에서 낮다(NAT m4가 가장 약하며 PAE 6.00 Å로 모든 SHF보다 나쁘다). "
        "가장 좋은 NAT 모델(m0)만 ipTM 0.6을 넘는다. <b>저신뢰 영역.</b> 10모델 모두 ipTM &lt; 0.8, tag pLDDT 44.4–63.4로 &lt; 70이며, socket fold는 96–97의 높은 pLDDT와 pTM 0.92–0.93으로 확신되지만 두 실행에서 사실상 같다. "
        "AF3는 socket은 확신하지만 13잔기 tag가 어디에·결합하는지에는 확신하지 못한다. PAE는 socket→tag(A→B) 방향이 tag→socket(B→A)보다 모든 모델에서 낮다(예: NAT m0 3.20 vs 4.70 Å).", "body"))
    st.append(figure_block(2, "fig1_af3_native_vs_shuffled_10models.png",
                           "AF3 2종 10모델 비교(native tag vs 조성 동일 셔플 tag). (A) ipTM, (B) tag pLDDT(Cα 평균), (C) 교차 PAE 최소(A→B), (D) 골격 H-bond 후보(N/O ≤3.5 Å), "
                           "(E) socket 접촉 잔기(≤4.5 Å), (F) run m0 대비 tag pose 편차(socket 259 Cα 중첩 후). 점 = 모델 1개(작업당 5모델; 한 seed로 독립 반복 아님), 점선 = 실행 평균, 회색 연결선 = 같은 model index 짝.", width=CONTENT_W))

    st.extend(h2("3.4 포켓 접촉과 겹침 — 셔플 tag도 같은 패치에 들어온다 (그림 2; 표 9)"))
    t_ov = [
        ["실행 / 모델", "포켓 크기 (잔기)", "NAT m0 포켓과 공유 (31 중)", "% of 31", "Jaccard vs NAT m0", "NAT 합의 겹침 (%)"],
        ["NAT m0", "<b>31</b>", "31", "100.0", "1.000", "85.7"],
        ["NAT m1", "25", "22", "71.0", "0.647", "89.3"],
        ["NAT m2", "25", "19", "61.3", "0.514", "82.1"],
        ["NAT m3", "28", "22", "71.0", "0.595", "92.9"],
        ["NAT m4", "22", "19", "61.3", "0.559", "78.6"],
        ["<b>SHF m0</b>", "23", "<b>18</b>", "<b>58.1</b>", "0.500", "75.0"],
        ["<b>SHF m1</b>", "27", "<b>21</b>", "<b>67.7</b>", "0.568", "85.7"],
        ["<b>SHF m2</b>", "29", "<b>22</b>", "<b>71.0</b>", "0.579", "89.3"],
        ["<b>SHF m3</b>", "25", "<b>22</b>", "<b>71.0</b>", "0.647", "85.7"],
        ["<b>SHF m4</b>", "21", "<b>16</b>", "<b>51.6</b>", "0.444", "67.9"],
    ]
    st.append(table_block(9, "포켓 접촉 겹침(접촉 = socket 중원자 ≤4.5 Å). 기준 = NAT m0 포켓 31잔기", make_table(t_ov, [66, 68, 104, 50, 85, 90], font_size=6.4, leading=8.6)))
    st.append(P(
        "• <b>NAT m0 기준 포켓(31잔기; full-length 번호)</b>: 23–30, 42–47, 51–53, 61–64, 72–80, 182, 194–201 — mature N-말단, 중앙 loop 2개, C-flank가 만드는 표면 패치(mature 번호: 1–8, 20–22, 24–25, 29, 31, 39–42, 50, 52, 54–55, 58, 160, 172–173, 175–179). "
        "• <b>셔플 tag도 같은 패치에 접촉.</b> 5×5 NAT×SHF 겹침 행렬에서 NAT_i 포켓 대비 SHF_j 공유 비율은 <b>51.6–96.0 %</b>이고, NAT m0 행은 58.1/67.7/71.0/71.0/51.6 %(18/21/22/22/16잔기), Jaccard 0.444–0.808이다. "
        "특히 <b>within-native</b> 겹침(NAT m1–m4 vs m0)이 <b>61.3–71.0 %</b>로 셔플 겹침과 거의 같다. SHF 합의 포켓(≥3/5, 25잔기) 중 <b>24잔기</b>가 NAT 합의(28잔기)와 겹친다; 접촉 영역은 두 실행 모두 N-term, 중앙 loop cluster(full 42–83), C-flank(full 181–202)다(그림 2C). "
        "• <b>해석.</b> AF3는 13잔기 tag(native든 셔플이든)를 같은 socket 표면 패치에 비슷한 접촉 잔기 집합으로 배치한다. <b>AF3 단독으로는 native tag의 포켓 위치 특이성을 세울 수 없다.</b> 접촉 패치가 넓고 tag 자세도 고정되지 않는다(다음 절).", "body"))
    st.append(figure_block(3, "fig2_pocket_overlap_and_contacts.png",
                           "포켓 접촉과 겹침. (A) NAT_i(행) × SHF_j(열) 5×5 겹침 행렬(공유 잔기 수 / NAT_i 포켓 대비 %), (B) SHF 5모델 vs NAT m0 기준 포켓 31잔기(16–22잔기, 51.6–71.0 %; 초록 띠 = within-NAT m1–m4 변동 61.3–71.0 %), "
                           "(C) mature socket 잔기(1–259)별 접촉 빈도 — NAT 위(초록), SHF 아래(보라). 출처: <code>scripts/01_analyze_af3_10models.py</code>.", width=CONTENT_W))

    st.extend(h2("3.5 수렴 — socket은 단단하고, tag 자세는 아니다 (그림 1F)"))
    t_conv = [
        ["척도", "NAT (m0 기준)", "SHF (m0 기준)"],
        ["실행 내 socket Cα RMSD (259 Cα, 5×5 off-diagonal)", "0.28–0.44 Å", "0.29–0.55 Å"],
        ["실행 내 전체 복합체 Cα RMSD (272 Cα, 5×5)", "0.84–5.10 Å", "0.81–3.98 Å"],
        ["socket 정렬 후 run m0 대비 tag pose Cα RMSD (Å)", "0.0, 9.9, 22.5, 13.7, 23.8", "0.0, 5.3, 6.0, 6.6, 18.2"],
        ["socket 정렬 후 run m0 대비 tag centroid 이동 (Å)", "0.0, 6.0, 14.3, 8.4, 15.1", "0.0, 1.9, 0.6, 0.9, 1.4"],
        ["교차 실행 tag pose Cα RMSD (NAT_i vs SHF_j, socket 정렬)", "6.96–22.03 Å (평균 12.87 Å)", "—"],
    ]
    st.append(table_block(10, "Cα Kabsch RMSD 및 tag 자세 수렴 요약", make_table(t_conv, [190, 160, 153], font_size=6.5, leading=8.8)))
    st.append(P(
        "• socket fold는 10모델에서 사실상 같지만(0.28–0.55 Å), 13잔기 tag는 여러 자세를 샘플링한다. SHF m0–m3는 비교적 한 자세로 수렴(centroid 이동 ≤1.9 Å; m4는 pose RMSD 18.2 Å로 outlier), "
        "NAT 모델은 더 넓게 분포(centroid 이동 6.0–15.1 Å). 같은 표면 패치를 모델마다 다른 방향으로 설명한다 — 포켓 겹침 수치는 \"같은 표면 패치\"이지 \"같은 결합 자세\"가 아니다. "
        "• Template hit은 두 실행 모두 tag 사슬에 있었다(NAT B: 6CGR, 1RM8; SHF B: 1D5W, 5NKZ, 2MXZ), socket template은 동일(2Y3N, 1DAQ, 2MTE, 2CCL) — template-free 대칭 de novo 도킹 시험이 아니다.", "body"))

    st.extend(h2("3.6 Template hit과 구조 맥락"))
    st.append(P(
        "• <b>Socket template(두 잡 공통):</b> <b>2Y3N</b>(<i>Bacteroides cellulosolvens</i> type II cohesin–dockerin domain — Phase 1에서 확인한 PDB), 1DAQ, 2MTE, 2CCL. "
        "• <b>Tag template:</b> NAT — <b>6CGR</b>(cryo-EM; hit 0이 query 12/13 잔기 커버), <b>1RM8</b>; SHF — <b>1D5W</b>, <b>5NKZ</b>, <b>2MXZ</b>. "
        "• AF3 chain A(mature 23–281)를 AlphaFold DB v6 <code>A0A1G6YD17</code>(잔기 23–281)와 Cα 중첩하면 RMSD <b>1.83–1.94 Å</b>(최대 국소 편차 13.6–14.0 Å, mature 잔기 258–259와 1–2 말단) — core fold는 일치하고 말단 분절만 다르다. "
        "PDB 8Q2A와의 domain-level Foldseek/TM-score는 이 패키지에서 재계산하지 않았다.", "body"))

    # ================= Ⅳ. 고찰 =================
    st.extend(h1("Ⅳ", "고찰"))
    st.extend(h2("4.1 이 계산이 지지하는 것"))
    st.append(P(
        "1. <b>Phase 1 서열 감사는 재현된다.</b> <i>A. affigens</i> 오퍼론 좌표(538,902–542,286; 3,385 bp)는 정확하고, 3유전자 cassette(socket → DUF4189 partner → 대형 ASH-domain 단백질)가 <i>A. voraii</i>·<i>C. flava</i>에도 같은 순서·방향, 17–39 bp 간격으로 보존된다. "
        "원문의 genome-context 주장(C5)을 지지하고 확장한다(partner + 대형 단백질까지, cohesin 이웃만이 아님). "
        "2. <b>인용 6개 중 4개 UniProt 링크는 죽었지만</b> AlphaFold DB v6가 모델을 제공하고, 87 tagged genes는 공개 정보로 재현되지 않는다(strict 51 / loose 69). 둘 다 생물학의 반박이 아닌 <b>재현성 발견</b>이다. "
        "3. <b>AF3는 native tag에 조성 동일 셔플 대비 작고 일관된 신뢰도 우위를 준다</b>: 평균 ipTM +0.052(5/5), tag pLDDT +5.69(5/5), 골격 H-bond 후보 +3.8(5/5), PAE 최소 −1.14 Å(4/5). "
        "이는 원문이 제안한 socket 표면의 native <code>IFxDGFE</code>-like tag 선호와 양립하지만 결합 증명은 아니다. "
        "4. <b>반증 가능한 예측.</b> (i) <i>결합·친화도</i>: 정제 mature socket(23–281) + 합성 <code>VFADGFEGDAAVP</code> vs <code>GAVDFAPFEDGVA</code>(및 Aquimonas 60-tag 집합의 추가 tag) ITC/SPR 또는 pull-down — native 특이적 ΔΔG가 AF3가 가르지 못한 것을 가를 수 있다. "
        "(ii) <i>포켓 변이</i>: 공유 접촉 패치(full-length 24–30, 59–64, 74–80, 195–201 등)의 alanine 치환은 strand-complementation 모델이 옳다면 결합을 줄여야 한다. "
        "(iii) <i>자세 수렴</i>: 여러 tag(short/long, native/shuffled/reversed)에 대한 대칭적 template-free AF3/ESMFold 비교와 tag별 replicate seed가 작은 ipTM 격차의 견고성과 자세 수렴 여부를 시험할 것이다. "
        "5. <b>지지하지 않는 것:</b> 결합·친화도·생체 내 anchoring·원문의 genome-wide 통계(199,214 genome, 546 socket, 478, 21,187 motif, 12,769/61, 6,887/34, 33/34, 14/17, 0/48, TM 0.71/0.38/0.65). 이 패키지에서 [미확인]이다.", "body"))
    st.extend(h2("4.2 증거로서 실패하는 것 — 자기반증"))
    st.append(P(
        "• <b>셔플 tag는 AF3에서 배제되지 않는다.</b> SHF 5모델 모두에서 셔플 13잔기 tag가 native tag와 같은 socket 표면 패치를 차지한다(NAT m0 포켓 31잔기 중 16–22 공유, 51.6–71.0 %; Jaccard 0.444–0.808), ipTM 0.39–0.50(m0 0.50), 골격 H-bond 후보 2–5. "
        "겹침은 within-native 겹침(61.3–71.0 %)보다 근소하게 낮을 뿐이다. <b>AF3 신뢰도·계면 접촉·포켓 겹침만으로 native tag 특이성을 세울 수 없다.</b> "
        "• <b>전체 저신뢰.</b> 모든 ipTM &lt; 0.8, 모든 tag pLDDT &lt; 70; native ipTM 0.45–0.61은 AF3 저신뢰 대역이다. 격차(평균 ipTM +0.052; pLDDT +5.7; PAE −1.1 Å)는 그 대역 안의 작은 값이다. "
        "• <b>자세 비수렴.</b> socket 중첩 후 tag Cα 자세는 실행 내 6.0–23.8 Å, 실행 간 7.0–22.0 Å 다르다. 따라서 \"같은 포켓\"은 같은 넓은 표면 패치를 뜻하지 같은 strand-complementation 기하가 아니다. "
        "• <b>Template 비대칭.</b> 양쪽 tag 사슬 모두 구조 template를 받았고(다른 세트: 6CGR/1RM8 vs 1D5W/5NKZ/2MXZ) 대칭적 de novo 시험이 아니다. socket template은 같았다. "
        "• <b>Donor 1개·short tag 1개·작업당 seed 1개.</b> native tag는 Aquimonas에서 가장 흔한 motif(<code>VFADGFE</code>)지만 13-aa short tag 1개만 시험했고, 작업당 5모델은 한 seed(독립 생물학적 반복 아님), 셔플 대조는 조성 일치 서열이지 non-binding 펩타이드가 아니다.", "body"))
    st.extend(h2("4.3 관련 선행 연구와 맥락"))
    st.append(P(
        "• <b>Conjecture #170</b>(Anthropic, Version 3, 2026-12-17)[1]이 genome-wide 통계와 ESMFold2 공동접힘을 제공하며, 이 패키지는 그것을 재계산하지 않는다. "
        "• <b>PDB 8Q2A</b> — TtX122B(<code>TERTU_2913</code>, <i>Teredinibacter turnerae</i>), socket이 첫 β-strand(잔기 39–50)를 잃었다고 제안된 jelly-roll 기준 구조[1]. <b>PDB 2Y3N</b> — <i>Bacteroides cellulosolvens</i> type II cohesin–dockerin domain(AF3 socket template 중 하나). <b>3ZYP</b>(Cip1), <b>6SXT</b>(GH54 α-L-arabinofuranosidase)는 Phase 1에서 확인. "
        "• <b>DUF4189</b>(Pfam PF13827)는 <i>A. affigens</i> 145-aa partner <code>A0A2P1PMH6</code>의 주석 도메인이며 원문은 \"cohesin-like\"이라 부른다; canonical cohesin(PF00963) 주석은 없다. "
        "• <b>Exosortase H</b>는 세 게놈 모두에 주석되어 있다; canonical exosortase H target 구조(IPTLxxWG motif + TM helix + basic cluster)는 stop codon 부근에서 끝나는 7–13-aa C-말단 tag와 맞지 않지만 실험 전까지 sorting signal 가능성은 배제할 수 없다.", "body"))

    # ================= Ⅴ. 한계 =================
    st.extend(h1("Ⅴ", "한계와 자기반증"))
    t_lim = [
        ["#", "한계 · 자기반증"],
        ["1", "<b>셔플 tag가 같은 패치에 도킹한다.</b> SHF 모델은 NAT m0 포켓 31잔기 중 16–22잔기(51.6–71.0 %; Jaccard 0.444–0.808)를 공유하고 ipTM 최대 0.50이다; within-NAT 겹침은 61.3–71.0 %. 따라서 AF3는 native tag에 <b>포켓 위치 특이성</b>을 주지 않는다 — 실험 없이는 특이성 진술을 철회한다."],
        ["2", "<b>저신뢰.</b> 10모델 모두 ipTM &lt; 0.8(NAT 0.45–0.61; SHF 0.39–0.50), tag pLDDT &lt; 70(NAT 49.3–63.4; SHF 44.4–52.0). NAT−SHF 격차는 작고(평균 ipTM +0.052; tag pLDDT +5.69; PAE −1.14 Å; H-bond +3.8) 가장 약한 NAT 모델(m4, ipTM 0.45, PAE 6.00 Å)은 PAE에서 모든 SHF보다 나쁘다."],
        ["3", "<b>자세 비수렴.</b> 실행 내 socket Cα RMSD 0.28–0.55 Å이지만 socket 정렬 후 tag pose Cα RMSD는 0–23.8 Å(NAT), 0–18.2 Å(SHF); 교차 실행 NAT vs SHF tag pose 7.0–22.0 Å. 포켓 겹침은 같은 결합 모드가 아닌 같은 표면 패치를 뜻한다."],
        ["4", "<b>in vitro 결합은 미검증.</b> AF3는 구조 적합성 예측이지 결합·친화도·기능 증거가 아니다. 습식 실험을 하지 않았다."],
        ["5", "<b>작업당 5모델은 한 seed</b>(17002/17003)이며 독립 생물학적 반복이 아니다; 모든 «5/5» 계수는 한 seed 안의 기술적 값이다."],
        ["6", "<b>Template 정보가 있는 비교.</b> tag 사슬은 두 실행 모두 AF3 template를 받았고(NAT 6CGR·1RM8; SHF 1D5W·5NKZ·2MXZ) 세트가 달랐다 — 대칭적 template-free de novo 시험이 아니다."],
        ["7", "<b>Donor 1개·short tag 1개.</b> native tag <code>VFADGFEGDAAVP</code>는 같은 게놈 donor <code>A0A1G6VLS4</code> C-말단 13잔기(Aquimonas 최다 strict motif, 9/60)지만, 13-aa tag 1개와 셔플 대조 1개만 시험했다; long tag·reversed tag·다른 motif 변이형 없음, 준비한 full-length(신호펩타이드 포함) 입력은 실행하지 않았다."],
        ["8", "<b>Phase 1 범위.</b> 3종 게놈 synteny만 확인(536 socket 전체 조사 없음); \"cohesin-like\" partner는 DUF4189 주석; 대형 단백질의 anchor 기능은 가설. Phase 1 보고 BLOSUM62 identity(38.4–43.6 %, 21.1–32.1 %, 32.0–42.2 %)는 이번 재정렬(34.6–41.8 %, 20.6–29.4 %, 23.4–38.3 %)과 정렬 설정 때문에 다르며 상동성 결론만 견고하다."],
        ["9", "<b>원문의 genome-wide 통계는 [미확인]</b>: 199,214 GTDB genome, 546 socket, 478, 250/198,668, 21,187/421 motif, 12,769/61, 6,887/34, 17/20, 33/34, 14/17, 0/48, TM 0.71/0.38/0.65, Foldseek 정렬은 재계산하지 않았고, 9-position scoring matrix 비공개로 \"87 tagged genes\"도 재현할 수 없다."],
        ["10", "<b>범위 한정 \"0팀\" 진술.</b> 2026-12-27 검색은 Zenodo(스냅샷; 직접 API 재조회는 Cloudflare 403), GitHub, Europe PMC, OpenAlex, Crossref, PostPrint, 캐시 일반 웹을 포함했고 X는 미검색 [미확인]. 우선권 주장이 아니며 270건 메타 감사는 존재를 인정한다."],
        ["11", "<b>모델 한계.</b> 정적 단일 프레임 AF3는 용매·이온·pH·동역학이 없다; AF3는 ΔΔG·친화도를 보고하지 않는다; mature 구성은 신호펩타이드(1–22)를 생략했고 tag는 자유 chain 말단의 13잔기 펩타이드다."],
    ]
    st.append(make_table(t_lim, [18, 485], font_size=6.7, leading=9.15, pad_lr=3.4))
    st.append(Spacer(1, 6))

    # ================= Ⅵ. 데이터·코드 =================
    st.extend(h1("Ⅵ", "데이터·코드 가용성과 재현"))
    st.append(P(
        "◦ 패키지 <code>publish/socket170-jelly-roll-audit/</code>: <code>MANUSCRIPT.md</code>, <code>MANUSCRIPT_KO.pdf</code>, <code>README.md</code>, <code>CITATION.cff</code>, <code>NOTICE.md</code>, <code>LICENSE</code>(MIT), <code>LICENSE-DATA</code>(CC BY 4.0), <code>terms_of_use.md</code>, <code>inputs/</code>, <code>scripts/</code>, <code>results/</code>, <code>figures/</code>. "
        "◦ <b>입력</b>: AF3 job-request JSON 3종(seed 17001–17003), <code>socket170_sequences_verified.fasta</code>(16 서열, 헤더에 SHA-256), <code>socket170_metadata.json</code>, <code>README_inputs.md</code>, <code>PHASE1_AUDIT_2026-12-27.md</code>. "
        "◦ <b>결과</b>: <code>af3_10model_table.csv</code>·<code>.json</code>(10행 + 접촉 잔기 목록 + 5×5 겹침·Kabsch 행렬 + template hit + AFDB 비교), <code>af3_summary.json</code>, <code>verified_numbers.json</code>(표 SHA-256 + job 검증), <code>phase1_verification.json</code>. "
        "◦ <b>원시 AF3 출력은 재배포하지 않는다</b>(AlphaFold Server Output Terms of Use); 스크립트 기본 경로는 <code>../../../research/socket-170</code>(<code>--af3-root</code>·<code>--research-root</code>로 변경).", "body"))
    st.append(P(
        "<b>재현 명령</b><br/>"
        "<font name=\"NotoSansKR\">cd publish/socket170-jelly-roll-audit<br/>"
        "python3 scripts/00_verify_phase1.py<br/>"
        "python3 scripts/01_analyze_af3_10models.py<br/>"
        "python3 scripts/02_make_fig1_af3_native_vs_shuffled_10models.py<br/>"
        "python3 scripts/03_make_fig2_pocket_overlap_and_contacts.py<br/>"
        "python3 scripts/04_make_fig3_socket170_cassette_and_audit_summary.py<br/>"
        "python3 scripts/05_build_ko_pdf.py</font>", "note"))

    # ================= Ⅶ. 참고문헌 =================
    st.extend(h1("Ⅶ", "참고문헌"))
    refs = [
        "Anthropic. <i>Claude Conjectures — Conjecture #170: A naturally split jelly-roll domain may enable one protein to bind dozens of exported bacterial proteins.</i> Version 3, 17 December 2026, status conjecture/Open. <font color='#2C4360'>https://conjectures.claude.com/genome-gazing/170</font> (content_sha256 3caf5ce0cc9c141b6f18b68bfadd18cd23b62f4d3d8cc7fa4b92b8a0552595e9; index revision 1797962665).",
        "UniProt Consortium. UniProtKB records A0A1G6YD17 (<i>Aquimonas voraii</i>, dockerin domain-containing protein, 281 aa, Signal 1–22, Chain 23–281), A0A1G6VLS4 (170 aa, C-terminal 13 aa VFADGFEGDAAVP), A0A7W8FZL3 (<i>Chiayiivirga flava</i>, 160 aa); Inactive/DELETED records A0A7C5G353, D9PLQ0, A0A0Q9L7W7, A0A357KMR9 (\"Not part of a reference proteome\"). Accessed 2026-12-27.",
        "AlphaFold DB (DeepMind / EMBL-EBI). Models AF-A0A1G6YD17-F1-model_v6.cif, AF-A0A7W8FZL3-F1-model_v6.cif, AF-A0A7C5G353-F1-model_v6.cif, AF-D9PLQ0-F1-model_v6.cif, AF-A0A0Q9L7W7-F1-model_v6.cif, AF-A0A357KMR9-F1-model_v6.cif. Version 6. Accessed 2026-12-27.",
        "NCBI RefSeq genomes GCF_003015185.1 (<i>Ahniella affigens</i>, NZ_CP027860.1), GCF_900101825.1 (<i>Aquimonas voraii</i>, NZ_FNAG01000009.1), GCF_014202825.1 (<i>Chiayiivirga flava</i>, NZ_JACHHP010000001.1); GFF and protein FASTA. Accessed 2026-12-27.",
        "RCSB PDB 8Q2A — TtX122B (<i>Teredinibacter turnerae</i> TERTU_2913); PDB 2Y3N — type II cohesin–dockerin domain from <i>Bacteroides cellulosolvens</i>; PDB 3ZYP (Cip1); PDB 6SXT (GH54 α-L-arabinofuranosidase). Accessed 2026-12-27 / as cited in [1].",
        "Google DeepMind / Isomorphic Labs. AlphaFold Server Output Terms of Use. <font color='#2C4360'>https://alphafoldserver.com/output-terms</font> (included as terms_of_use.md).",
        "Jumper, J. et al. Highly accurate protein structure prediction with AlphaFold. <i>Nature</i> <b>596</b>, 583–589 (2021).",
        "Abramson, J. et al. Accurate structure prediction of biomolecular interactions with AlphaFold 3. <i>Nature</i> <b>630</b>, 493–500 (2024).",
        "Phase 1 audit (this laboratory): inputs/PHASE1_AUDIT_2026-12-27.md — Claude Conjecture #170 socket jelly-roll Phase 1 sequence audit (operon, 3-genome synteny, UniProt/AFDB status, tag counts, AF3 input preparation).",
    ]
    for i, r in enumerate(refs, 1):
        st.append(Paragraph(f"[{i}]  {r}", SST["ref"]))
    st.append(Spacer(1, 8))

    # ================= 부록 A : per-model table =================
    st.append(PageBreak())
    st.extend(h1("부록 A", "10모델 전체 표 (AF3 2종 × 5모델)"))
    st.append(P("모든 값은 원시 AF3 출력에서 재계산(<code>results/af3_10model_table.csv</code>). NAT = mature socket(259 aa) + <code>VFADGFEGDAAVP</code>(17002); SHF = mature socket + <code>GAVDFAPFEDGVA</code>(17003). "
                "거리 단위 Å; pLDDT = Cα 평균; PAE A→B = 259×13 token 블록 <code>PAE[A,B]</code> 최소; 접촉 = tag와 ≤4.5 Å 중원자인 socket 잔기 수; HB = tag–socket 골격 N/O 쌍 ≤3.5 Å; β = β-extended tag 내부 잔기(11 중); "
                "겹침 = NAT m0 포켓(31잔기)과 공유; Pose RMSD·centroid = run m0에 259 Cα socket 정렬 후 13 tag Cα 편차·centroid 이동; rank = ranking_score.", "note"))
    rows = [
        ["Run", "m", "ipTM", "pTM", "PAE A→B", "Tag pLDDT", "Socket pLDDT", "Min D", "Pocket", "Tag cont", "HB", "β", "겹침 vs NAT m0", "Pose RMSD", "Centroid", "rank"],
    ]
    for m in TAB["models"]:
        rows.append([m["run"], str(m["model"]), f"{m['iptm']:.2f}", f"{m['ptm']:.2f}", f"{m['pae_min_A_to_B_A']:.2f}",
                     f"{m['plddt_tag_ca_mean']:.2f}", f"{m['plddt_socket_ca_mean']:.2f}", f"{m['interface_min_heavy_atom_A']:.2f}",
                     str(m["socket_contact_residues_4p5A"]), str(m["tag_contact_residues_4p5A"]), str(m["backbone_hbonds_3p5A"]),
                     m["tag_beta_extended_residues"], f"{m['pocket_overlap_vs_nat_m0_count']} ({m['pocket_overlap_vs_nat_m0_pct']:.1f} %)",
                     f"{m['tag_pose_rmsd_to_run_m0_A']:.2f}", f"{m['tag_centroid_shift_to_run_m0_A']:.2f}", f"{m['ranking_score']:.2f}"])
    st.append(table_block("A1", "AF3 10모델 전체 표 (원시 출력에서 재계산)", make_table(rows, [26, 12, 24, 24, 34, 40, 42, 26, 30, 36, 18, 30, 46, 44, 34, 26], font_size=6.0, leading=8.2)))
    st.append(P("추가 값 — PAE B→A(Å): NAT 4.70, 5.00, 6.00, 6.10, 7.50; SHF 7.00, 7.30, 7.30, 7.10, 9.20. 평균 PAE A→B(Å): NAT 8.27, 9.44, 9.77, 9.53, 10.95; SHF 9.60, 9.63, 9.73, 9.70, 12.23. "
                "A→B PAE<8 Å 쌍(3,367 중): NAT 1700, 1609, 1289, 1413, 729; SHF 900, 869, 885, 818, 245. tag pLDDT min–max: NAT 52.62–80.84, 34.82–76.94, 36.22–69.78, 36.22–70.94, 40.12–59.48; "
                "SHF 42.92–61.84, 40.82–58.64, 38.02–62.24, 32.82–61.34, 36.42–54.94. has_clash 0.0, fraction_disordered 0.05 (10모델 전부).", "note"))

    # ================= 부록 B : verdict =================
    st.extend(h1("부록 B", "주장별 판정"))
    t_verdict = [
        ["원문 주장 [1]", "이 패키지가 시험한 것", "결과", "판정"],
        ["C1: 199,214 genome 중 546 socket, 478에 tag ≥3, 250/198,668", "미재계산(GTDB genome-wide)", "—", "<b>[미확인]</b>"],
        ["C2: stop 19잔기 이내 tag 집중; median 36; export 76 %; 17/20", "부분: 3종 게놈 tag 계수", "strict/loose 51/69 (A. affigens), 60/77 (A. voraii), 54/66 (C. flava); genome-wide 미재계산", "3종 계수 <b>확인</b>; genome-wide <b>[미확인]</b>"],
        ["C3: socket–Trp / tag 길이 보완성; z = 3.5", "미재계산", "—", "<b>[미확인]</b>"],
        ["C4: socket = 첫 β-strand 잃은 jelly-roll (8Q2A 39–50); ESMFold2 33/34·14/17·대조 0/48; TM 0.71/0.38/0.65", "AF3 10모델 native vs 셔플; 인용 6개 접근번호 상태", "AF3: native 약한 우위(ipTM +0.052 평균, 5/5; pLDDT +5.69; PAE −1.14 Å; H-bond +3.8)이나 <b>셔플도 같은 패치 16–22/31 (51.6–71.0 %)</b>, 자세 비수렴; 4/6 UniProt DELETED(AFDB v6 복구); ESMFold2/TM/Foldseek 미재계산", "<b>AF3: 약한 native 선호, 포켓 특이성 없음</b>; ESMFold2/TM <b>[미확인]</b>"],
        ["C5: 325 unanchored / 42 SLH / 169 dockerin; 135/169 cohesin 이웃; exosortase H", "3종 cassette + exosortase H", "3종 모두 socket → DUF4189 partner → 대형 ASH-domain (간격 17–39 bp); exosortase H 3종 존재; partner는 canonical cohesin 아님", "3종 관찰 <b>확인</b>; 169 socket census <b>[미확인]</b>"],
        ["C6: whole jelly-roll 동족체 771/3,744 vs 79/7,200; dockerin–cohesin tether", "미계산", "—", "<b>[미확인]</b>"],
        ["A. affigens 87 tagged genes", "RefSeq proteome 직접 재계수", "strict 51 / loose 69; 9-position matrix 비공개", "<b>미재현</b>(재현성 공백)"],
        ["선행 독립 감사", "2026-12-27 공개 인덱스", "전담 0팀(X 미검색)", "<b>0팀, 범위 한정; 우선권 주장 아님</b>"],
    ]
    st.append(table_block("B1", "주장별 판정 요약", make_table(t_verdict, [112, 78, 232, 81], font_size=6.4, leading=8.7)))

    # ================= 부록 C : glossary =================
    st.extend(h1("부록 C", "용어"))
    gloss = [
        ["용어", "정의"],
        ["Socket (jelly-roll socket)", "Conjecture #170이 제안한, jelly-roll 도메인의 첫 β-strand를 잃은 세균 단백질. 시험 단백질은 <i>Aquimonas voraii</i> A0A1G6YD17(281 aa; Signal 1–22; mature 23–281, 259 aa)."],
        ["IFxDGFE tag", "Socket을 보완한다고 제안된 수출 단백질의 C-말단 motif; strict 7-mer <code>[ILVMF]F.[DN]G[FY]E</code>, loose <code>F..G[FY][ED]</code>."],
        ["Native tag (NAT)", "<code>VFADGFEGDAAVP</code> — 같은 게놈 donor A0A1G6VLS4의 C-말단 13잔기(158–170); motif VFADGFE는 Aquimonas 최다 strict motif(9/60)."],
        ["Shuffled tag (SHF)", "<code>GAVDFAPFEDGVA</code> — 조성 동일 셔플(V2 F2 A3 D2 G2 E1 P1), strict/loose motif 없음, 역순 아님."],
        ["AF3 / ipTM / pTM / PAE / pLDDT", "AlphaFold Server(AlphaFold 3); 계면 예측 TM / 전체 예측 TM / 예측 정렬 오차(Å) / 잔기 신뢰도(Cα 평균). AF3 ipTM > 0.8 고신뢰; tag pLDDT < 70 저신뢰."],
        ["교차 PAE 최소", "<code>full_data.pae</code>의 259×13 token 블록 <code>PAE[A,B]</code>(socket→tag) 최소값; 낮을수록 좋음. <code>summary_confidences.chain_pair_pae_min</code>은 같은 값을 ~0.05 Å 정밀도로 보고."],
        ["골격 H-bond 후보", "Tag–socket 골격 N/O 원자 쌍 ≤ 3.5 Å의 개수."],
        ["포켓 접촉 잔기", "Tag(13잔기)와 ≥1 중원자 거리 ≤ 4.5 Å인 socket 잔기."],
        ["포켓 겹침", "|pocket(model) ∩ pocket(NAT m0)| — SHF 모델 16–22 / 31잔기(51.6–71.0 %); Jaccard 0.444–0.808. 합의 포켓 = 실행 내 ≥3/5 모델 접촉."],
        ["Kabsch Cα RMSD", "Cα 원자의 SVD 최적 강체 중첩(반사 제외); socket 259 Cα 실행 내 0.28–0.55 Å; socket 정렬 후 tag pose Cα RMSD 0–23.8 Å."],
        ["β-extended tag 잔기", "Tag 내부 잔기(2–12) 중 −160° ≤ φ ≤ −50°, 100° ≤ ψ ≤ 180°."],
        ["DUF4189", "Pfam PF13827; <i>A. affigens</i> 145-aa partner <code>A0A2P1PMH6</code>(<code>WP_106889956.1</code>)의 주석 도메인. 원문은 \"cohesin-like\"이라 부름."],
        ["Exosortase H", "수출 단백질의 C-말단 sorting을 매개하는 sortase-like 효소; 세 게놈 모두에 주석."],
        ["[확인] / [미확인] 표기", "이 패키지에서 직접 재계산·확인한 것 / 공개 자료 부재·비공개로 재계산하지 못한 것(genome-wide GTDB 통계, ESMFold2, 9-position matrix, X 검색)."],
    ]
    st.append(make_table(gloss, [90, 413], font_size=6.5, leading=8.8))

    st.append(Spacer(1, 6))
    st.append(P(
        f"<b>문서 최종 업데이트: {UPDATE_TS}.</b> 본 보고서의 모든 수치는 2026-12-27(KST) 공개 데이터 응답과 AlphaFold Server 실측 2건(mature socket A0A1G6YD17 + native tag VFADGFEGDAAVP, seed 17002; + 조성 동일 셔플 GAVDFAPFEDGVA, seed 17003; 각 5모델 = 10모델)에 한정된다. "
        "습식 실험 검증 전 단계의 계산 프리프린트(로컬 패키지, 미투고 · DOI 미할당)이며, 모든 수치는 <code>scripts/00_verify_phase1.py</code>·<code>scripts/01_analyze_af3_10models.py</code>로 재계산 가능하다. "
        "AF3 Server 출력은 AlphaFold Server Output Terms of Use 적용을 받는다. 의료·임상 조언이 아니다.", "note"))

    return st


def main():
    story = build_story()
    doc = PaperDoc(PKG_PDF)
    doc.multiBuild(story)
    try:
        import fitz
        d = fitz.open(PKG_PDF)
        n = d.page_count
        d.close()
    except Exception:
        n = -1
    print("built", PKG_PDF, os.path.getsize(PKG_PDF), "pages", n, "updated", UPDATE_TS)


if __name__ == "__main__":
    main()

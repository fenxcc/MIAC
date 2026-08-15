"""
HW-Style PPT Template Generator
================================
Slide size  : 13.3" × 7.5" (LAYOUT_WIDE equivalent)
Primary     : HW Red  #C40F0F
Accents     : Dark Blue #1F4E79 | Dark Green #2E7D32 | Dark Gray #404040
              Mid Gray #7F7F7F  | Light Gray #D9D9D9
Card fills  : Pink #FDEEEE | Light Blue #ECF2F8 | Light Green #ECF5ED | Bright Gray #F6F6F6
Background  : White #FFFFFF
Fonts       : 微软雅黑 (Chinese) / Arial (EN/digits)
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
from pptx.oxml.ns import qn
import copy
from lxml import etree

# ── Colour palette ───────────────────────────────────────────────────────────
HW_RED        = RGBColor(0xC4, 0x0F, 0x0F)
DARK_BLUE     = RGBColor(0x1F, 0x4E, 0x79)
DARK_GREEN    = RGBColor(0x2E, 0x7D, 0x32)
DARK_GRAY     = RGBColor(0x40, 0x40, 0x40)
MID_GRAY      = RGBColor(0x7F, 0x7F, 0x7F)
LIGHT_GRAY    = RGBColor(0xD9, 0xD9, 0xD9)
WHITE         = RGBColor(0xFF, 0xFF, 0xFF)
BLACK         = RGBColor(0x00, 0x00, 0x00)

CARD_PINK     = RGBColor(0xFD, 0xEE, 0xEE)
CARD_BLUE     = RGBColor(0xEC, 0xF2, 0xF8)
CARD_GREEN    = RGBColor(0xEC, 0xF5, 0xED)
CARD_GRAY     = RGBColor(0xF6, 0xF6, 0xF6)

SLIDE_W = Inches(13.3)
SLIDE_H = Inches(7.5)

FONT_CN = "微软雅黑"
FONT_EN = "Arial"

# ── Helpers ──────────────────────────────────────────────────────────────────

def new_prs() -> Presentation:
    prs = Presentation()
    prs.slide_width  = SLIDE_W
    prs.slide_height = SLIDE_H
    return prs


def blank_slide(prs: Presentation):
    blank_layout = prs.slide_layouts[6]  # completely blank
    return prs.slides.add_slide(blank_layout)


def set_bg(slide, color: RGBColor = WHITE):
    """Fill slide background with a solid colour."""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, l, t, w, h, fill: RGBColor | None = None,
             line_color: RGBColor | None = None, line_width_pt: float = 0):
    shape = slide.shapes.add_shape(1, l, t, w, h)  # MSO_SHAPE_TYPE.RECTANGLE
    if fill:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill
    else:
        shape.fill.background()
    if line_color:
        shape.line.color.rgb = line_color
        shape.line.width = Pt(line_width_pt)
    else:
        shape.line.fill.background()
    return shape


def add_text_box(slide, l, t, w, h, text: str, font_name: str = FONT_EN,
                 font_size_pt: float = 14, bold: bool = False,
                 color: RGBColor = BLACK,
                 align: PP_ALIGN = PP_ALIGN.LEFT,
                 wrap: bool = True) -> None:
    txb = slide.shapes.add_textbox(l, t, w, h)
    txb.word_wrap = wrap
    tf = txb.text_frame
    tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.name  = font_name
    run.font.size  = Pt(font_size_pt)
    run.font.bold  = bold
    run.font.color.rgb = color


def slide_title(slide, title: str, subtitle: str | None = None):
    """Add the standard HW red 24 pt title bar at top."""
    # Red top bar
    add_rect(slide, Inches(0), Inches(0), SLIDE_W, Inches(0.7), fill=HW_RED)
    add_text_box(slide, Inches(0.2), Inches(0.08), Inches(12.5), Inches(0.55),
                 title, font_name=FONT_CN, font_size_pt=24, bold=True,
                 color=WHITE, align=PP_ALIGN.LEFT)
    if subtitle:
        add_text_box(slide, Inches(0.2), Inches(0.72), Inches(12.5), Inches(0.4),
                     subtitle, font_name=FONT_CN, font_size_pt=14,
                     color=DARK_GRAY, align=PP_ALIGN.LEFT)


def slide_footer(slide, source: str = "数据来源：内部资料"):
    add_text_box(slide, Inches(0.2), Inches(7.15), Inches(12.5), Inches(0.3),
                 source, font_name=FONT_CN, font_size_pt=9, color=MID_GRAY)


# ── Slide 1 · Cover ──────────────────────────────────────────────────────────

def make_cover(prs: Presentation):
    slide = blank_slide(prs)
    set_bg(slide, WHITE)

    # Full-width red bar (top 40 %)
    add_rect(slide, Inches(0), Inches(0), SLIDE_W, Inches(3), fill=HW_RED)

    # White title text on red
    add_text_box(slide, Inches(0.8), Inches(0.7), Inches(11.5), Inches(1.2),
                 "MIAC 年度业务报告", font_name=FONT_CN, font_size_pt=36,
                 bold=True, color=WHITE, align=PP_ALIGN.LEFT)
    add_text_box(slide, Inches(0.8), Inches(1.9), Inches(11.5), Inches(0.7),
                 "Annual Business Report  |  2026", font_name=FONT_EN,
                 font_size_pt=18, color=WHITE, align=PP_ALIGN.LEFT)

    # Subtitle block on white
    add_text_box(slide, Inches(0.8), Inches(3.4), Inches(9), Inches(0.5),
                 "演示单位 / 部门名称", font_name=FONT_CN, font_size_pt=16,
                 color=DARK_GRAY, align=PP_ALIGN.LEFT)
    add_text_box(slide, Inches(0.8), Inches(3.9), Inches(6), Inches(0.5),
                 "2026 年 8 月", font_name=FONT_CN, font_size_pt=14,
                 color=MID_GRAY, align=PP_ALIGN.LEFT)

    # Decorative right accent bar
    add_rect(slide, Inches(12.6), Inches(3.0), Inches(0.7), Inches(4.5),
             fill=CARD_PINK)

    slide_footer(slide, "")


# ── Slide 2 · Agenda / Table of Contents ─────────────────────────────────────

def make_agenda(prs: Presentation):
    slide = blank_slide(prs)
    set_bg(slide, WHITE)
    slide_title(slide, "目录  /  Agenda")

    items = ["01  背景与目标", "02  关键数据总览", "03  业务分析",
             "04  风险与挑战", "05  行动计划", "06  附录"]

    colors = [HW_RED, DARK_BLUE, DARK_GREEN, DARK_GRAY, DARK_BLUE, MID_GRAY]
    fills  = [CARD_PINK, CARD_BLUE, CARD_GREEN, CARD_GRAY, CARD_BLUE, CARD_GRAY]

    cols, rows = 3, 2
    cell_w = Inches(3.8)
    cell_h = Inches(1.6)
    start_x = Inches(0.55)
    start_y = Inches(1.2)
    gap_x, gap_y = Inches(0.35), Inches(0.35)

    for i, (label, col, fill) in enumerate(zip(items, colors, fills)):
        c = i % cols
        r = i // cols
        x = start_x + c * (cell_w + gap_x)
        y = start_y + r * (cell_h + gap_y)
        add_rect(slide, x, y, cell_w, cell_h, fill=fill)
        # left accent bar
        add_rect(slide, x, y, Inches(0.07), cell_h, fill=col)
        add_text_box(slide, x + Inches(0.15), y + Inches(0.45), cell_w - Inches(0.2),
                     Inches(0.7), label, font_name=FONT_CN, font_size_pt=16,
                     bold=True, color=col)

    slide_footer(slide)


# ── Slide 3 · KPI / Stat Cards ───────────────────────────────────────────────

def make_kpi(prs: Presentation):
    slide = blank_slide(prs)
    set_bg(slide, WHITE)
    slide_title(slide, "关键指标总览  /  Key Performance Indicators",
                subtitle="数据截至 2026 年 Q2")

    kpis = [
        ("营业收入", "¥ 128.4亿", "+12.3%", CARD_PINK,  HW_RED),
        ("净利润",   "¥ 23.7亿",  "+8.1%",  CARD_BLUE,  DARK_BLUE),
        ("活跃用户", "4,620万",   "+19.5%", CARD_GREEN, DARK_GREEN),
        ("市占率",   "18.6%",     "+2.1pp", CARD_GRAY,  DARK_GRAY),
    ]

    card_w = Inches(2.9)
    card_h = Inches(2.4)
    start_x = Inches(0.4)
    start_y = Inches(1.35)
    gap = Inches(0.3)

    for i, (label, big, delta, fill, accent) in enumerate(kpis):
        x = start_x + i * (card_w + gap)
        add_rect(slide, x, start_y, card_w, card_h, fill=fill)
        # top accent line
        add_rect(slide, x, start_y, card_w, Inches(0.07), fill=accent)
        add_text_box(slide, x + Inches(0.15), start_y + Inches(0.15),
                     card_w - Inches(0.2), Inches(0.5),
                     label, font_name=FONT_CN, font_size_pt=14,
                     color=DARK_GRAY)
        add_text_box(slide, x + Inches(0.1), start_y + Inches(0.65),
                     card_w - Inches(0.2), Inches(1.0),
                     big, font_name=FONT_EN, font_size_pt=30,
                     bold=True, color=accent)
        add_text_box(slide, x + Inches(0.15), start_y + Inches(1.75),
                     card_w - Inches(0.2), Inches(0.45),
                     f"同比 {delta}", font_name=FONT_CN, font_size_pt=14,
                     color=MID_GRAY)

    # Explanatory note below cards
    add_text_box(slide, Inches(0.4), Inches(4.05), Inches(12.5), Inches(0.4),
                 "※ 以上数据均来自公司 ERP 系统，未经审计。",
                 font_name=FONT_CN, font_size_pt=12, color=MID_GRAY)

    slide_footer(slide, "数据来源：公司 ERP 系统 | 截至 2026-06-30")


# ── Slide 4 · Two-Column Analysis ────────────────────────────────────────────

def make_two_col(prs: Presentation):
    slide = blank_slide(prs)
    set_bg(slide, WHITE)
    slide_title(slide, "业务分析  /  Business Analysis")

    # Left panel
    add_rect(slide, Inches(0.3), Inches(1.2), Inches(5.9), Inches(5.6),
             fill=CARD_BLUE)
    add_rect(slide, Inches(0.3), Inches(1.2), Inches(0.08), Inches(5.6),
             fill=DARK_BLUE)
    add_text_box(slide, Inches(0.5), Inches(1.35), Inches(5.6), Inches(0.55),
                 "优势  /  Strengths", font_name=FONT_CN, font_size_pt=16,
                 bold=True, color=DARK_BLUE)
    bullets_l = ["• 技术研发投入持续增长，核心专利超 2,000 项",
                 "• 渠道覆盖 350+ 城市，下沉市场增速 35%",
                 "• 品牌认知度行业 Top 3，NPS 得分 72"]
    for k, b in enumerate(bullets_l):
        add_text_box(slide, Inches(0.5), Inches(2.05) + Inches(0.7) * k,
                     Inches(5.6), Inches(0.65),
                     b, font_name=FONT_CN, font_size_pt=14, color=DARK_GRAY)

    # Right panel
    add_rect(slide, Inches(6.8), Inches(1.2), Inches(6.0), Inches(5.6),
             fill=CARD_PINK)
    add_rect(slide, Inches(6.8), Inches(1.2), Inches(0.08), Inches(5.6),
             fill=HW_RED)
    add_text_box(slide, Inches(7.0), Inches(1.35), Inches(5.7), Inches(0.55),
                 "挑战  /  Challenges", font_name=FONT_CN, font_size_pt=16,
                 bold=True, color=HW_RED)
    bullets_r = ["• 原材料成本同比上涨 18%，毛利率承压",
                 "• 核心城市竞争白热化，获客成本上升",
                 "• 数字化转型人才缺口约 1,200 人"]
    for k, b in enumerate(bullets_r):
        add_text_box(slide, Inches(7.0), Inches(2.05) + Inches(0.7) * k,
                     Inches(5.7), Inches(0.65),
                     b, font_name=FONT_CN, font_size_pt=14, color=DARK_GRAY)

    slide_footer(slide)


# ── Slide 5 · Table ──────────────────────────────────────────────────────────

def make_table(prs: Presentation):
    slide = blank_slide(prs)
    set_bg(slide, WHITE)
    slide_title(slide, "区域业绩汇总  /  Regional Performance Summary")

    headers = ["区域", "营收（亿元）", "同比增长", "净利率", "完成率"]
    rows_data = [
        ["华东", "48.2", "+15.4%", "19.2%", "103%"],
        ["华南", "31.7", "+10.1%", "17.8%", "98%"],
        ["华北", "26.5", "+8.6%",  "16.1%", "95%"],
        ["西部", "14.0", "+22.3%", "14.5%", "107%"],
        ["合计", "128.4", "+12.3%", "18.5%", "101%"],
    ]

    tbl_l = Inches(0.5)
    tbl_t = Inches(1.35)
    tbl_w = Inches(12.3)
    tbl_h = Inches(4.8)

    col_widths = [Inches(2.0), Inches(2.5), Inches(2.2), Inches(2.2), Inches(2.2)]

    table = slide.shapes.add_table(
        len(rows_data) + 1, len(headers), tbl_l, tbl_t, tbl_w, tbl_h
    ).table

    # Set column widths
    for ci, cw in enumerate(col_widths):
        table.columns[ci].width = cw

    def cell_fmt(cell, text, bold=False, font_size=12,
                 fg: RGBColor = BLACK, bg: RGBColor | None = None,
                 align: PP_ALIGN = PP_ALIGN.CENTER):
        cell.text = text
        if bg:
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
        tf = cell.text_frame
        tf.word_wrap = False
        p = tf.paragraphs[0]
        p.alignment = align
        run = p.runs[0] if p.runs else p.add_run()
        run.font.name  = FONT_CN
        run.font.size  = Pt(font_size)
        run.font.bold  = bold
        run.font.color.rgb = fg

    # Header row
    for ci, h in enumerate(headers):
        cell_fmt(table.cell(0, ci), h, bold=True, font_size=12,
                 fg=WHITE, bg=HW_RED)

    # Data rows
    for ri, row in enumerate(rows_data):
        bg = CARD_GRAY if ri % 2 == 0 else WHITE
        is_total = ri == len(rows_data) - 1
        for ci, val in enumerate(row):
            cell_fmt(table.cell(ri + 1, ci), val,
                     bold=is_total, font_size=12,
                     fg=HW_RED if is_total else DARK_GRAY,
                     bg=CARD_PINK if is_total else bg,
                     align=PP_ALIGN.CENTER if ci > 0 else PP_ALIGN.LEFT)

    slide_footer(slide, "数据来源：各区域财务部门汇报 | 截至 2026-06-30")


# ── Slide 6 · Action Plan (Timeline) ─────────────────────────────────────────

def make_action_plan(prs: Presentation):
    slide = blank_slide(prs)
    set_bg(slide, WHITE)
    slide_title(slide, "行动计划  /  Action Plan  |  H2 2026")

    actions = [
        ("Q3", "渠道扩张",   "新增 50 个三线城市网点，完成 200 名渠道人员培训",   HW_RED,   CARD_PINK),
        ("Q3", "成本管控",   "与供应商签订长约锁定大宗商品价格，目标降本 5%",      DARK_BLUE, CARD_BLUE),
        ("Q4", "数字化升级", "上线智能客服 2.0，完成全国仓储 WMS 系统改造",       DARK_GREEN,CARD_GREEN),
        ("Q4", "人才引进",   "完成 300 名数字化人才招募，建立内部认证体系",        DARK_GRAY, CARD_GRAY),
    ]

    item_h = Inches(1.2)
    start_y = Inches(1.35)
    gap = Inches(0.18)

    for i, (qtr, title, desc, accent, fill) in enumerate(actions):
        y = start_y + i * (item_h + gap)
        # Quarter badge
        add_rect(slide, Inches(0.3), y, Inches(0.75), item_h, fill=accent)
        add_text_box(slide, Inches(0.3), y + Inches(0.35), Inches(0.75), Inches(0.5),
                     qtr, font_name=FONT_EN, font_size_pt=14,
                     bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        # Content card
        add_rect(slide, Inches(1.15), y, Inches(11.8), item_h, fill=fill)
        add_rect(slide, Inches(1.15), y, Inches(0.07), item_h, fill=accent)
        add_text_box(slide, Inches(1.35), y + Inches(0.1), Inches(11.4), Inches(0.45),
                     title, font_name=FONT_CN, font_size_pt=16,
                     bold=True, color=accent)
        add_text_box(slide, Inches(1.35), y + Inches(0.55), Inches(11.4), Inches(0.55),
                     desc, font_name=FONT_CN, font_size_pt=14, color=DARK_GRAY)

    slide_footer(slide, "数据来源：战略规划部 2026 H2 路线图")


# ── Slide 7 · Section Divider ─────────────────────────────────────────────────

def make_divider(prs: Presentation, section_num: str, section_title: str,
                 section_en: str):
    slide = blank_slide(prs)
    set_bg(slide, WHITE)

    # Large red left block
    add_rect(slide, Inches(0), Inches(0), Inches(5.5), SLIDE_H, fill=HW_RED)

    # Section number (large)
    add_text_box(slide, Inches(0.4), Inches(1.8), Inches(4.5), Inches(2.0),
                 section_num, font_name=FONT_EN, font_size_pt=96,
                 bold=True, color=WHITE, align=PP_ALIGN.LEFT)

    # Section title on white side
    add_text_box(slide, Inches(6.0), Inches(2.8), Inches(6.8), Inches(1.0),
                 section_title, font_name=FONT_CN, font_size_pt=28,
                 bold=True, color=HW_RED)
    add_text_box(slide, Inches(6.0), Inches(3.8), Inches(6.8), Inches(0.6),
                 section_en, font_name=FONT_EN, font_size_pt=16,
                 color=DARK_GRAY)

    # Decorative bottom bar
    add_rect(slide, Inches(5.5), Inches(6.8), Inches(7.8), Inches(0.15),
             fill=LIGHT_GRAY)


# ── Slide 8 · Thank You / End ────────────────────────────────────────────────

def make_end(prs: Presentation):
    slide = blank_slide(prs)
    set_bg(slide, WHITE)

    add_rect(slide, Inches(0), Inches(0), SLIDE_W, Inches(1.0), fill=HW_RED)
    add_rect(slide, Inches(0), Inches(6.5), SLIDE_W, Inches(1.0), fill=HW_RED)

    add_text_box(slide, Inches(0.5), Inches(2.5), Inches(12.3), Inches(1.2),
                 "谢谢  /  Thank You", font_name=FONT_CN, font_size_pt=40,
                 bold=True, color=HW_RED, align=PP_ALIGN.CENTER)
    add_text_box(slide, Inches(0.5), Inches(3.8), Inches(12.3), Inches(0.7),
                 "如有问题，欢迎交流探讨", font_name=FONT_CN, font_size_pt=18,
                 color=DARK_GRAY, align=PP_ALIGN.CENTER)

    add_text_box(slide, Inches(0.5), Inches(6.55), Inches(12.3), Inches(0.5),
                 "www.example.com  |  contact@example.com  |  © 2026",
                 font_name=FONT_EN, font_size_pt=11,
                 color=WHITE, align=PP_ALIGN.CENTER)


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    prs = new_prs()

    make_cover(prs)
    make_agenda(prs)
    make_divider(prs, "01", "关键数据总览", "Key Performance Indicators")
    make_kpi(prs)
    make_divider(prs, "02", "业务分析", "Business Analysis")
    make_two_col(prs)
    make_divider(prs, "03", "区域业绩", "Regional Performance")
    make_table(prs)
    make_divider(prs, "04", "行动计划", "Action Plan")
    make_action_plan(prs)
    make_end(prs)

    out = "HW_Style_PPT_Template.pptx"
    prs.save(out)
    print(f"✅  已生成：{out}  ({prs.slides.__len__()} 张幻灯片)")


if __name__ == "__main__":
    main()

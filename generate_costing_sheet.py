#!/usr/bin/env python3
"""
Generate the Frozen Banana Business costing sheet.

Outputs:
  - Costing-Sheet-Frozen-Banana.xlsx  (5 tabs, live formulas)
  - Costing-Sheet-Frozen-Banana.csv   (single-sheet flat version, live formulas)

All prices are realistic Philippine-Peso PLACEHOLDERS. Replace the shaded input
cells with your real supplier prices and the whole sheet recalculates.
"""

import csv
import os

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

HERE = os.path.dirname(os.path.abspath(__file__))
XLSX_PATH = os.path.join(HERE, "Costing-Sheet-Frozen-Banana.xlsx")
CSV_PATH = os.path.join(HERE, "Costing-Sheet-Frozen-Banana.csv")

PESO_FMT = '"₱"#,##0.00'   # ₱1,234.56
PCT_FMT = "0%"

# ---- shared styling -------------------------------------------------------
TITLE_FONT = Font(bold=True, size=15, color="FFFFFF")
TITLE_FILL = PatternFill("solid", fgColor="C8741A")        # banana-caramel
SUB_FONT = Font(italic=True, size=9, color="555555")
HEAD_FONT = Font(bold=True, color="FFFFFF")
HEAD_FILL = PatternFill("solid", fgColor="6B4226")          # chocolate
INPUT_FILL = PatternFill("solid", fgColor="FFF6D6")         # editable = pale yellow
TOTAL_FILL = PatternFill("solid", fgColor="FDE9C8")
TOTAL_FONT = Font(bold=True)
HEADLINE_FILL = PatternFill("solid", fgColor="E8F4D8")      # green = key result
HEADLINE_FONT = Font(bold=True, size=12)
THIN = Side(style="thin", color="D9D9D9")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

# Note that explains the colour convention; reused on every sheet.
LEGEND = "Yellow cells = EDIT ME (your numbers).  Other cells calculate automatically."


def style_title(ws, text, span):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=span)
    c = ws.cell(row=1, column=1, value=text)
    c.font = TITLE_FONT
    c.fill = TITLE_FILL
    c.alignment = Alignment(horizontal="left", vertical="center")
    ws.row_dimensions[1].height = 24
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=span)
    s = ws.cell(row=2, column=1, value=LEGEND)
    s.font = SUB_FONT


def header_row(ws, row, headers):
    for i, h in enumerate(headers, start=1):
        c = ws.cell(row=row, column=i, value=h)
        c.font = HEAD_FONT
        c.fill = HEAD_FILL
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BORDER


def put(ws, row, col, value, *, fmt=None, fill=None, font=None, border=True, align=None):
    c = ws.cell(row=row, column=col, value=value)
    if fmt:
        c.number_format = fmt
    if fill:
        c.fill = fill
    if font:
        c.font = font
    if border:
        c.border = BORDER
    if align:
        c.alignment = Alignment(horizontal=align)
    return c


# ===========================================================================
#  Source data (Philippine-Peso placeholders)
# ===========================================================================
# Direct materials: name, buy unit, pack price, units per pack, qty per banana
MATERIALS = [
    ("Banana (saba/lakatan)",        "per kilo",       70, 12,  1),
    ("Bamboo stick / skewer",        "pack of 100",    35, 100, 1),
    ("Quick-melt chocolate",         "200g bar",       45, 8,   1),
    ("Toppings (sprinkles/peanuts/mallow)", "pack",    60, 40,  1),
    ("Banana cup / container",       "pack of 50",     75, 50,  1),
    ("Takeout bag (plastic/paper)",  "pack of 100",    50, 100, 1),
    ("Napkin / tissue",              "pack",           30, 150, 1),
    ("Label / sticker",              "roll/pack",     100, 200, 1),
    ("Wax / parchment paper",        "roll",           60, 120, 1),
]

# Overhead: name, monthly cost
OVERHEAD = [
    ("LPG / gas / stove fuel (melting chocolate)", 300),
    ("Electricity (freezer + melting)",            800),
    ("Water",                                      150),
    ("Ice for selling cooler",                     600),
    ("Disposable gloves & hairnet",                150),
    ("Cleaning supplies (dishwashing liquid, paper towels)", 200),
    ("Transportation (buying supplies / hauling)", 1500),
    ("Rent / stall space",                         3000),
    ("Labor / own salary",                         5000),
    ("Business permits (DTI, barangay, sanitary) - amortized", 250),
    ("Marketing / signage",                        300),
    ("Miscellaneous / contingency",                500),
]

# Startup: name, one-time cost
STARTUP = [
    ("Freezer / chiller",               12000),
    ("Double boiler / casserole / pot",   800),
    ("Selling cooler / ice box",         1500),
    ("Tongs / ladle / tray / utensils",   600),
    ("Food cart or table",               5000),
    ("Signage / tarpaulin",               500),
    ("Initial permits & registration",   2000),
    ("Starting inventory buffer",        2000),
]

PIECES_PER_MONTH_EST = 1560   # 60/day x 26 days
SPOILAGE_PCT = 0.05
MARKUP_PCT = 0.5
SELLING_PRICE = 30
PIECES_PER_DAY = 60
SELLING_DAYS = 26


# ===========================================================================
#  XLSX builder
# ===========================================================================
def build_xlsx():
    wb = Workbook()

    # ---- Tab 1: Direct Materials -----------------------------------------
    ws1 = wb.active
    ws1.title = "Direct Materials"
    style_title(ws1, "FROZEN BANANA — DIRECT MATERIALS (cost per piece)", 7)
    head = ["Item", "Buy Unit", "Pack Price", "Units per Pack",
            "Cost per Use-Unit", "Qty per Banana", "Cost per Banana"]
    header_row(ws1, 4, head)
    first = 5
    for i, (name, unit, price, yield_, qty) in enumerate(MATERIALS):
        r = first + i
        put(ws1, r, 1, name)
        put(ws1, r, 2, unit, align="center")
        put(ws1, r, 3, price, fmt=PESO_FMT, fill=INPUT_FILL)
        put(ws1, r, 4, yield_, fill=INPUT_FILL, align="center")
        put(ws1, r, 5, f"=IF(D{r}=0,0,C{r}/D{r})", fmt=PESO_FMT)
        put(ws1, r, 6, qty, fill=INPUT_FILL, align="center")
        put(ws1, r, 7, f"=E{r}*F{r}", fmt=PESO_FMT)
    last = first + len(MATERIALS) - 1
    tot = last + 1
    put(ws1, tot, 1, "TOTAL DIRECT MATERIAL COST PER BANANA",
        fill=TOTAL_FILL, font=TOTAL_FONT)
    for col in range(2, 7):
        put(ws1, tot, col, None, fill=TOTAL_FILL)
    put(ws1, tot, 7, f"=SUM(G{first}:G{last})", fmt=PESO_FMT,
        fill=TOTAL_FILL, font=TOTAL_FONT)
    MAT_TOTAL = f"'Direct Materials'!G{tot}"
    widths1 = [34, 14, 12, 14, 16, 14, 16]
    for i, w in enumerate(widths1, start=1):
        ws1.column_dimensions[get_column_letter(i)].width = w

    # ---- Tab 2: Overhead --------------------------------------------------
    ws2 = wb.create_sheet("Overhead")
    style_title(ws2, "OVERHEAD (monthly cost → share per piece)", 2)
    header_row(ws2, 4, ["Cost Item", "Monthly Cost"])
    first2 = 5
    for i, (name, cost) in enumerate(OVERHEAD):
        r = first2 + i
        put(ws2, r, 1, name)
        put(ws2, r, 2, cost, fmt=PESO_FMT, fill=INPUT_FILL)
    last2 = first2 + len(OVERHEAD) - 1
    tot2 = last2 + 1
    put(ws2, tot2, 1, "TOTAL MONTHLY OVERHEAD", fill=TOTAL_FILL, font=TOTAL_FONT)
    put(ws2, tot2, 2, f"=SUM(B{first2}:B{last2})", fmt=PESO_FMT,
        fill=TOTAL_FILL, font=TOTAL_FONT)
    pieces_row = tot2 + 1
    put(ws2, pieces_row, 1, "Estimated pieces sold per month")
    put(ws2, pieces_row, 2, PIECES_PER_MONTH_EST, fill=INPUT_FILL, align="center")
    ovh_row = pieces_row + 1
    put(ws2, ovh_row, 1, "OVERHEAD PER BANANA", fill=HEADLINE_FILL, font=HEADLINE_FONT)
    put(ws2, ovh_row, 2, f"=IF(B{pieces_row}=0,0,B{tot2}/B{pieces_row})",
        fmt=PESO_FMT, fill=HEADLINE_FILL, font=HEADLINE_FONT)
    OVH_TOTAL = f"Overhead!B{tot2}"
    OVH_PER = f"Overhead!B{ovh_row}"
    ws2.column_dimensions["A"].width = 52
    ws2.column_dimensions["B"].width = 16

    # ---- Tab 3: Total Cost -----------------------------------------------
    ws3 = wb.create_sheet("Total Cost")
    style_title(ws3, "TOTAL COST PER BANANA", 2)
    r = 4
    put(ws3, r, 1, "Direct material cost per banana")
    put(ws3, r, 2, f"={MAT_TOTAL}", fmt=PESO_FMT); MAT = f"'Total Cost'!B{r}"; r += 1
    put(ws3, r, 1, "Overhead cost per banana")
    put(ws3, r, 2, f"={OVH_PER}", fmt=PESO_FMT); OVH = f"'Total Cost'!B{r}"; r += 1
    sub = r
    put(ws3, r, 1, "Subtotal (materials + overhead)")
    put(ws3, r, 2, f"={MAT}+{OVH}", fmt=PESO_FMT); r += 1
    spct = r
    put(ws3, r, 1, "Spoilage / wastage allowance (%)")
    put(ws3, r, 2, SPOILAGE_PCT, fmt=PCT_FMT, fill=INPUT_FILL); r += 1
    scost = r
    put(ws3, r, 1, "Spoilage cost per banana")
    put(ws3, r, 2, f"={MAT}*B{spct}", fmt=PESO_FMT); r += 1
    put(ws3, r, 1, "TOTAL COST PER BANANA", fill=HEADLINE_FILL, font=HEADLINE_FONT)
    put(ws3, r, 2, f"=B{sub}+B{scost}", fmt=PESO_FMT,
        fill=HEADLINE_FILL, font=HEADLINE_FONT)
    TOTAL_COST = f"'Total Cost'!B{r}"
    MAT_CELL = MAT
    SPOIL_CELL = f"'Total Cost'!B{scost}"
    ws3.column_dimensions["A"].width = 40
    ws3.column_dimensions["B"].width = 16

    # ---- Tab 4: Pricing & Profit -----------------------------------------
    ws4 = wb.create_sheet("Pricing & Profit")
    style_title(ws4, "PRICING & PROFIT", 2)
    r = 4
    put(ws4, r, 1, "Total cost per banana")
    put(ws4, r, 2, f"={TOTAL_COST}", fmt=PESO_FMT); pcost = r; r += 1
    put(ws4, r, 1, "Markup %")
    put(ws4, r, 2, MARKUP_PCT, fmt=PCT_FMT, fill=INPUT_FILL); markup = r; r += 1
    put(ws4, r, 1, "Suggested price (cost x (1+markup))")
    put(ws4, r, 2, f"=B{pcost}*(1+B{markup})", fmt=PESO_FMT); r += 1
    put(ws4, r, 1, "Selling price per banana (EDIT to your actual)")
    put(ws4, r, 2, SELLING_PRICE, fmt=PESO_FMT, fill=INPUT_FILL); sell = r; r += 1
    put(ws4, r, 1, "Profit per banana")
    put(ws4, r, 2, f"=B{sell}-B{pcost}", fmt=PESO_FMT,
        fill=HEADLINE_FILL, font=HEADLINE_FONT); profit = r; r += 1
    put(ws4, r, 1, "Margin %")
    put(ws4, r, 2, f"=IF(B{sell}=0,0,B{profit}/B{sell})", fmt=PCT_FMT); r += 2

    put(ws4, r, 1, "Daily / Monthly Projection", font=TOTAL_FONT, fill=TOTAL_FILL)
    put(ws4, r, 2, None, fill=TOTAL_FILL); r += 1
    put(ws4, r, 1, "Pieces sold per day")
    put(ws4, r, 2, PIECES_PER_DAY, fill=INPUT_FILL, align="center"); ppd = r; r += 1
    put(ws4, r, 1, "Selling days per month")
    put(ws4, r, 2, SELLING_DAYS, fill=INPUT_FILL, align="center"); days = r; r += 1
    put(ws4, r, 1, "Pieces per month")
    put(ws4, r, 2, f"=B{ppd}*B{days}", align="center"); ppm = r; r += 1
    put(ws4, r, 1, "Daily revenue")
    put(ws4, r, 2, f"=B{ppd}*B{sell}", fmt=PESO_FMT); r += 1
    put(ws4, r, 1, "Daily profit")
    put(ws4, r, 2, f"=B{ppd}*B{profit}", fmt=PESO_FMT); r += 1
    put(ws4, r, 1, "Monthly revenue")
    put(ws4, r, 2, f"=B{ppm}*B{sell}", fmt=PESO_FMT); r += 1
    put(ws4, r, 1, "Monthly profit")
    put(ws4, r, 2, f"=B{ppm}*B{profit}", fmt=PESO_FMT,
        fill=HEADLINE_FILL, font=HEADLINE_FONT); mprofit = r; r += 2

    put(ws4, r, 1, "Break-even", font=TOTAL_FONT, fill=TOTAL_FILL)
    put(ws4, r, 2, None, fill=TOTAL_FILL); r += 1
    put(ws4, r, 1, "Total monthly overhead (fixed cost)")
    put(ws4, r, 2, f"={OVH_TOTAL}", fmt=PESO_FMT); beov = r; r += 1
    put(ws4, r, 1, "Contribution per banana (price - material - spoilage)")
    put(ws4, r, 2, f"=B{sell}-{MAT_CELL}-{SPOIL_CELL}", fmt=PESO_FMT); contrib = r; r += 1
    put(ws4, r, 1, "Break-even pieces per month")
    put(ws4, r, 2, f'=IF(B{contrib}<=0,"raise price",ROUNDUP(B{beov}/B{contrib},0))')
    MPROFIT = f"'Pricing & Profit'!B{mprofit}"
    ws4.column_dimensions["A"].width = 48
    ws4.column_dimensions["B"].width = 16

    # ---- Tab 5: Startup Costs --------------------------------------------
    ws5 = wb.create_sheet("Startup Costs")
    style_title(ws5, "STARTUP COSTS (one-time investment)", 2)
    header_row(ws5, 4, ["Item", "Est. Cost"])
    first5 = 5
    for i, (name, cost) in enumerate(STARTUP):
        r = first5 + i
        put(ws5, r, 1, name)
        put(ws5, r, 2, cost, fmt=PESO_FMT, fill=INPUT_FILL)
    last5 = first5 + len(STARTUP) - 1
    tot5 = last5 + 1
    put(ws5, tot5, 1, "TOTAL STARTUP CAPITAL", fill=TOTAL_FILL, font=TOTAL_FONT)
    put(ws5, tot5, 2, f"=SUM(B{first5}:B{last5})", fmt=PESO_FMT,
        fill=TOTAL_FILL, font=TOTAL_FONT)
    r = tot5 + 1
    put(ws5, r, 1, "Monthly profit (from Pricing tab)")
    put(ws5, r, 2, f"={MPROFIT}", fmt=PESO_FMT); r += 1
    put(ws5, r, 1, "Payback period (months)")
    put(ws5, r, 2, f'=IF({MPROFIT}<=0,"n/a",B{tot5}/{MPROFIT})', fmt="0.0")
    ws5.column_dimensions["A"].width = 36
    ws5.column_dimensions["B"].width = 16

    wb.save(XLSX_PATH)
    print(f"wrote {XLSX_PATH}")


# ===========================================================================
#  CSV builder (single flat sheet, within-sheet formulas)
# ===========================================================================
def build_csv():
    rows = []

    def add(*cells):
        rows.append(list(cells))
        return len(rows)  # 1-based row index

    add("FROZEN BANANA COSTING SHEET (Philippine Peso)")
    add("Edit the number cells; totals and per-piece costs recalculate when opened in Excel/Google Sheets.")
    add("")

    add("SECTION 1 - DIRECT MATERIALS (cost per piece)")
    add("Item", "Buy Unit", "Pack Price", "Units per Pack",
        "Cost per Use-Unit", "Qty per Banana", "Cost per Banana")
    m_first = None
    for name, unit, price, yield_, qty in MATERIALS:
        r = add(name, unit, price, yield_, f"=IF(D{0}=0,0,0)", qty, "")
        # fix formulas now that we know r
        rows[r - 1][4] = f"=IF(D{r}=0,0,C{r}/D{r})"
        rows[r - 1][6] = f"=E{r}*F{r}"
        if m_first is None:
            m_first = r
        m_last = r
    r = add("TOTAL DIRECT MATERIAL COST PER BANANA", "", "", "", "", "",
            f"=SUM(G{m_first}:G{m_last})")
    mat_total = r  # value in column G

    add("")
    add("SECTION 2 - OVERHEAD (monthly cost -> share per piece)")
    add("Cost Item", "Monthly Cost")
    o_first = None
    for name, cost in OVERHEAD:
        r = add(name, cost)
        if o_first is None:
            o_first = r
        o_last = r
    r = add("TOTAL MONTHLY OVERHEAD", f"=SUM(B{o_first}:B{o_last})")
    ovh_total = r
    r = add("Estimated pieces sold per month", PIECES_PER_MONTH_EST)
    pieces = r
    r = add("OVERHEAD PER BANANA", f"=IF(B{pieces}=0,0,B{ovh_total}/B{pieces})")
    ovh_per = r

    add("")
    add("SECTION 3 - TOTAL COST PER BANANA")
    r = add("Direct material cost per banana", f"=G{mat_total}"); mat = r
    r = add("Overhead cost per banana", f"=B{ovh_per}"); ovh = r
    r = add("Subtotal (materials + overhead)", f"=B{mat}+B{ovh}"); sub = r
    r = add("Spoilage / wastage allowance (%)", SPOILAGE_PCT); spct = r
    r = add("Spoilage cost per banana", f"=B{mat}*B{spct}"); scost = r
    r = add("TOTAL COST PER BANANA", f"=B{sub}+B{scost}"); total_cost = r

    add("")
    add("SECTION 4 - PRICING & PROFIT")
    r = add("Total cost per banana", f"=B{total_cost}"); pcost = r
    r = add("Markup %", MARKUP_PCT); markup = r
    r = add("Suggested price (cost x (1+markup))", f"=B{pcost}*(1+B{markup})")
    r = add("Selling price per banana (EDIT to your actual)", SELLING_PRICE); sell = r
    r = add("Profit per banana", f"=B{sell}-B{pcost}"); profit = r
    r = add("Margin %", f"=IF(B{sell}=0,0,B{profit}/B{sell})")
    add("")
    r = add("Pieces sold per day", PIECES_PER_DAY); ppd = r
    r = add("Selling days per month", SELLING_DAYS); days = r
    r = add("Pieces per month", f"=B{ppd}*B{days}"); ppm = r
    r = add("Daily revenue", f"=B{ppd}*B{sell}")
    r = add("Daily profit", f"=B{ppd}*B{profit}")
    r = add("Monthly revenue", f"=B{ppm}*B{sell}")
    r = add("Monthly profit", f"=B{ppm}*B{profit}"); mprofit = r
    add("")
    r = add("Total monthly overhead (fixed cost)", f"=B{ovh_total}"); beov = r
    r = add("Contribution per banana (price - material - spoilage)",
            f"=B{sell}-B{mat}-B{scost}"); contrib = r
    r = add("Break-even pieces per month",
            f'=IF(B{contrib}<=0,"raise price",ROUNDUP(B{beov}/B{contrib},0))')

    add("")
    add("SECTION 5 - STARTUP COSTS (one-time)")
    add("Item", "Est. Cost")
    s_first = None
    for name, cost in STARTUP:
        r = add(name, cost)
        if s_first is None:
            s_first = r
        s_last = r
    r = add("TOTAL STARTUP CAPITAL", f"=SUM(B{s_first}:B{s_last})"); startup_total = r
    r = add("Monthly profit (from Section 4)", f"=B{mprofit}")
    r = add("Payback period (months)",
            f'=IF(B{mprofit}<=0,"n/a",B{startup_total}/B{mprofit})')

    with open(CSV_PATH, "w", newline="", encoding="utf-8-sig") as f:
        csv.writer(f).writerows(rows)
    print(f"wrote {CSV_PATH}")


if __name__ == "__main__":
    build_xlsx()
    build_csv()

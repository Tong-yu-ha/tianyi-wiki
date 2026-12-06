# -*- coding: utf-8 -*-
"""Generate 采购BOM.xlsx for 桌面级分拣产线 (source: 21-采购清单.md)."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

OUT = r"D:\我的\文档\deepseek-harness\default-workspace\mechatronics-project\采购BOM.xlsx"

# (类别, 名称, 规格, 搜索关键词, 数量, 参考单价, 采购批次)
ITEMS = [
    # 机械类（预算 ≈800）
    ("机械", "铝型材桌架", "2020 欧标，1200×400", '"2020欧标铝型材 隔断"', 1, 300, "第2批"),
    ("机械", "滚筒", "轴承座+滚筒，40mm（2 件整行价 ¥60）", '"输送滚筒 40mm 轴承"', 2, 30, "第2批"),
    ("机械", "同步带+带轮", "步进端 20 齿 / 滚筒端 40 齿", '"同步带轮 20-2-40 MXL"', 1, 50, "第2批"),
    ("机械", "气缸", "挡料缸 SC20-25 ×3、送料缸 SC16-30 ×1", '"亚德客 SC20-25" / "SC16-30"', 4, 30, "第3批"),
    ("机械", "电磁阀", "五通二控 24VDC（4 件整行价 ¥100）", '"亚德客 AW20-02B" 或 SC系列阀', 4, 25, "第3批"),
    ("机械", "3D 打印件", "料仓/挡板/支架（若干，本地打印店 PETG）", "本地打印店 PETG", 1, 80, "第3批"),
    # 电气类（预算 ≈1500）
    ("电气", "PLC", "S7-1200 CPU 1212C DC/DC/DC（全新价；二手淘约¥350）", '"1212C DC/DC/DC"', 1, 850, "第1批"),
    ("电气", "步进电机", "57 步进 1.2N·m", '"57步进电机 1.2NM"', 1, 80, "第1批"),
    ("电气", "步进驱动器", "DM542", '"DM542 步进驱动器"', 1, 45, "第1批"),
    ("电气", "开关电源", "24V/5A", '"明纬 HDR-60-24"', 1, 60, "第1批"),
    ("电气", "光电传感器", "NPN 对射式", '"光电传感器 对射 NPN"', 2, 30, "第1批"),
    ("电气", "接近开关", "电感式 NPN", '"电感接近开关 M12 NPN"', 3, 25, "第1批"),
    ("电气", "蜂鸣器", "24VDC 有源", '"24V 有源蜂鸣器"', 1, 10, "第1批"),
    ("电气", "急停按钮", "蘑菇头常闭", '"急停按钮 蘑菇头 常闭"', 1, 15, "第1批"),
    ("电气", "线材", "0.5/1.0/1.5mm² 多色", '"电子线 红黑蓝绿 100米"', 1, 50, "第1批"),
    # 视觉类（预算 ≈600）
    ("视觉", "USB 工业相机", "500 万像素 60fps", '"海康 MV-CS 系列 USB3" 或 "大恒 USB 相机"', 1, 350, "第1批"),
    ("视觉", "环形光源", "24V 环形 LED", '"环形光源 24V 102mm"', 1, 120, "第1批"),
    ("视觉", "光源控制器", "24V 恒流", '"LED 光源控制器 24V"', 1, 60, "第1批"),
    ("视觉", "支架", "万向臂", '"相机支架 万向"', 1, 50, "第1批"),
    # HMI（预算 ≈400）
    ("HMI", "触摸屏", "7 寸 800×480", '"7寸触摸屏 PROFINET" 或信捷/步科同档', 1, 380, "第1批"),
]

BUDGET = {"机械": 800, "电气": 1500, "视觉": 600, "HMI": 400}
TARGET = 3800

thin = Side(style="thin", color="B0B0B0")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
HEAD_FILL = PatternFill("solid", fgColor="1F4E79")
HEAD_FONT = Font(bold=True, color="FFFFFF", size=11)
TOTAL_FONT = Font(bold=True)
TOTAL_FILL = PatternFill("solid", fgColor="DDEBF7")
MONEY = '"¥"#,##0'
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFT = Alignment(horizontal="left", vertical="center", wrap_text=True)


def style_header(ws, row, ncols):
    for c in range(1, ncols + 1):
        cell = ws.cell(row=row, column=c)
        cell.font = HEAD_FONT
        cell.fill = HEAD_FILL
        cell.alignment = CENTER
        cell.border = BORDER


wb = Workbook()

# ---------------- Sheet1 BOM ----------------
ws = wb.active
ws.title = "BOM"
headers = ["类别", "名称", "规格", "搜索关键词", "数量", "参考单价", "小计", "采购批次"]
ws.append(headers)
style_header(ws, 1, len(headers))

first_data, last_data = 2, 1 + len(ITEMS)
for i, (cat, name, spec, kw, qty, price, batch) in enumerate(ITEMS):
    r = first_data + i
    ws.cell(row=r, column=1, value=cat)
    ws.cell(row=r, column=2, value=name)
    ws.cell(row=r, column=3, value=spec)
    ws.cell(row=r, column=4, value=kw)
    ws.cell(row=r, column=5, value=qty)
    ws.cell(row=r, column=6, value=price)
    ws.cell(row=r, column=7, value=f"=E{r}*F{r}")  # 小计 = 数量 * 单价
    ws.cell(row=r, column=8, value=batch)

total_row = last_data + 1
ws.cell(row=total_row, column=1, value="合计")
ws.cell(row=total_row, column=7, value=f"=SUM(G{first_data}:G{last_data})")
for c in range(1, 9):
    cell = ws.cell(row=total_row, column=c)
    cell.font = TOTAL_FONT
    cell.fill = TOTAL_FILL
    cell.border = BORDER

for r in range(first_data, total_row + 1):
    for c in range(1, 9):
        cell = ws.cell(row=r, column=c)
        cell.border = BORDER
        if c in (1, 5, 6, 7, 8):
            cell.alignment = CENTER
        else:
            cell.alignment = LEFT
        if c in (6, 7):
            cell.number_format = MONEY

for col, w in zip("ABCDEFGH", (8, 16, 34, 30, 7, 11, 12, 10)):
    ws.column_dimensions[col].width = w
ws.freeze_panes = "A2"

# ---------------- Sheet2 预算汇总 ----------------
ws2 = wb.create_sheet("预算汇总")
h2 = ["类别", "预算目标(¥)", "实际合计(¥)", "差值(预算−实际, ¥)", "达成率"]
ws2.append(h2)
style_header(ws2, 1, len(h2))
for i, cat in enumerate(["机械", "电气", "视觉", "HMI"]):
    r = 2 + i
    ws2.cell(row=r, column=1, value=cat)
    ws2.cell(row=r, column=2, value=BUDGET[cat])
    ws2.cell(row=r, column=3, value=f"=SUMIF(BOM!$A${first_data}:$A${last_data},$A{r},BOM!$G${first_data}:$G${last_data})")
    ws2.cell(row=r, column=4, value=f"=B{r}-C{r}")
    ws2.cell(row=r, column=5, value=f"=IFERROR(C{r}/B{r},\"\")")
r_tot = 6
ws2.cell(row=r_tot, column=1, value="总计")
ws2.cell(row=r_tot, column=2, value="=SUM(B2:B5)")
ws2.cell(row=r_tot, column=3, value="=SUM(C2:C5)")
ws2.cell(row=r_tot, column=4, value=f"=B{r_tot}-C{r_tot}")
ws2.cell(row=r_tot, column=5, value=f"=IFERROR(C{r_tot}/B{r_tot},\"\")")
r_cmp = 7
ws2.cell(row=r_cmp, column=1, value="与目标对比")
ws2.cell(row=r_cmp, column=2, value=TARGET)
ws2.cell(row=r_cmp, column=3, value=f"=B{r_cmp}-C{r_tot}")  # 目标 − 实际总计
ws2.cell(row=r_cmp, column=4, value=f"=IFERROR(C{r_tot}/B{r_cmp},\"\")")
ws2.cell(row=r_cmp, column=5, value="目标 3800，差值=目标−实际总计")

for r in range(2, r_cmp + 1):
    for c in range(1, 6):
        cell = ws2.cell(row=r, column=c)
        cell.border = BORDER
        cell.alignment = CENTER if c != 5 else LEFT
        if c in (2, 3, 4):
            cell.number_format = MONEY if c != 4 or r == r_cmp else MONEY
for r in (r_tot, r_cmp):
    for c in range(1, 6):
        cell = ws2.cell(row=r, column=c)
        cell.font = TOTAL_FONT
        cell.fill = TOTAL_FILL
for col, w in zip("ABCDE", (12, 14, 14, 18, 26)):
    ws2.column_dimensions[col].width = w

# ---------------- Sheet3 到货验收 ----------------
ws3 = wb.create_sheet("到货验收")
ws3.merge_cells("A1:F1")
t = ws3.cell(row=1, column=1, value="到货验收清单（到货当天逐项打勾）")
t.font = Font(bold=True, size=13)
t.alignment = CENTER
h3 = ["序号", "验收项", "检查方法 / 标准", "结果", "到货日期", "验收人"]
ws3.append(h3)
style_header(ws3, 2, len(h3))
CHECK = "□ 通过　　□ 不通过"
CHECK_ITEMS = [
    ("电气件通电前全检", "万用表测线圈电阻；电源空载上电测输出电压"),
    ("传感器", "手动触发测输出跳变（NPN 拉低 / PNP 拉高）"),
    ("气缸", "手动按钮点动，动作干脆无异响"),
    ("缺件 / 坏件处理", "当天拍照联系退换，不攒着"),
]
for i, (item, method) in enumerate(CHECK_ITEMS):
    r = 3 + i
    ws3.cell(row=r, column=1, value=i + 1)
    ws3.cell(row=r, column=2, value=item)
    ws3.cell(row=r, column=3, value=method)
    ws3.cell(row=r, column=4, value=CHECK)
r_note = 3 + len(CHECK_ITEMS)
ws3.merge_cells(start_row=r_note, start_column=1, end_row=r_note, end_column=6)
note = ws3.cell(row=r_note, column=1, value="注：到货当天逐项打勾；缺件/坏件当天拍照联系退换，别攒着。")
note.font = Font(italic=True, size=10)
note.alignment = LEFT
for r in range(3, r_note):
    for c in range(1, 7):
        cell = ws3.cell(row=r, column=c)
        cell.border = BORDER
        cell.alignment = CENTER if c in (1, 4, 5, 6) else LEFT
for col, w in zip("ABCDEF", (6, 20, 44, 18, 12, 12)):
    ws3.column_dimensions[col].width = w

wb.save(OUT)
print("saved:", OUT)

# ---------------- verification ----------------
from openpyxl import load_workbook

wb_v = load_workbook(OUT, data_only=False)
assert wb_v.sheetnames == ["BOM", "预算汇总", "到货验收"], wb_v.sheetnames
ws_v = wb_v["BOM"]
n_items = sum(1 for r in range(2, 22) if ws_v.cell(row=r, column=2).value)
assert n_items == 20, n_items
assert ws_v.cell(row=22, column=7).value == "=SUM(G2:G21)", ws_v.cell(row=22, column=7).value
assert all(ws_v.cell(row=r, column=7).value == f"=E{r}*F{r}" for r in range(2, 22))
ws2_v = wb_v["预算汇总"]
assert ws2_v["C2"].value.startswith("=SUMIF("), ws2_v["C2"].value
assert ws2_v["B6"].value == "=SUM(B2:B5)" and ws2_v["C6"].value == "=SUM(C2:C5)"
assert ws2_v["C7"].value == "=B7-C6", ws2_v["C7"].value

# independent recomputation of expected numeric totals
exp = {}
for it in ITEMS:
    exp[it[0]] = exp.get(it[0], 0) + it[4] * it[5]
grand = sum(exp.values())
print("expected category totals:", exp)
print("expected grand total:", grand, "| target:", TARGET, "| headroom:", TARGET - grand)

wb_c = load_workbook(OUT, data_only=True)
print("cached G22 (data_only):", wb_c["BOM"]["G22"].value, "| cached C6:", wb_c["预算汇总"]["C6"].value)
print("OK: 3 sheets, 20 items, SUM/小计/SUMIF formulas present")

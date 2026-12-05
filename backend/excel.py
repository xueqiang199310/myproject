# 将学习计划保存为本地 Excel 文件
from pathlib import Path
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side

# 输出目录：项目根目录下的 output 文件夹
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "output"
FILE_NAME = "未来半年学习计划.xlsx"


def save_plan(student: dict, plan_text: str) -> str:
    """把学生信息 + 学习计划写入 Excel，返回文件完整路径"""
    OUTPUT_DIR.mkdir(exist_ok=True)
    file_path = OUTPUT_DIR / FILE_NAME

    wb = Workbook()
    ws = wb.active
    ws.title = "学习计划"

    # 列宽
    ws.column_dimensions["A"].width = 22
    ws.column_dimensions["B"].width = 95

    # 样式定义
    title_font = Font(name="微软雅黑", size=18, bold=True, color="1A3C6E")
    label_font = Font(name="微软雅黑", size=11, bold=True, color="333333")
    value_font = Font(name="微软雅黑", size=11, color="333333")
    body_font = Font(name="微软雅黑", size=11, color="333333")
    label_fill = PatternFill("solid", fgColor="E8F0FE")
    center = Alignment(horizontal="center", vertical="center")
    left_wrap = Alignment(horizontal="left", vertical="top", wrap_text=True)
    thin = Side(style="thin", color="B0C4DE")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    # 大标题
    ws.merge_cells("A1:B1")
    c = ws["A1"]
    c.value = "未来半年学习计划"
    c.font = title_font
    c.alignment = center
    ws.row_dimensions[1].height = 36

    # 学生信息区
    info = [
        ("姓名", student["name"]),
        ("年龄", student["age"]),
        ("学历", student["education"]),
        ("编程基础", student["background"]),
        ("生成日期", datetime.now().strftime("%Y-%m-%d %H:%M")),
    ]
    row = 3
    for label, value in info:
        a = ws.cell(row=row, column=1, value=label)
        b = ws.cell(row=row, column=2, value=value)
        a.font = label_font
        b.font = value_font
        a.fill = label_fill
        a.border = border
        b.border = border
        a.alignment = center
        b.alignment = Alignment(horizontal="left", vertical="center")
        row += 1

    # 学习计划正文
    row += 1
    head = ws.cell(row=row, column=1, value="学习计划")
    head.font = Font(name="微软雅黑", size=13, bold=True, color="1A3C6E")
    row += 1

    for line in plan_text.split("\n"):
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=2)
        cell = ws.cell(row=row, column=1, value=line if line.strip() else " ")
        cell.font = body_font
        cell.alignment = left_wrap
        ws.row_dimensions[row].height = 22
        row += 1

    wb.save(file_path)
    return str(file_path)

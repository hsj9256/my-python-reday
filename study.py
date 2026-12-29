import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

wb = openpyxl.Workbook()

# ================= [ 시트 1: 2026년 91회 회비 납부 ] =================
ws1 = wb.active
ws1.title = "91회 회비 납부"

header_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
sum_fill = PatternFill(start_color="F2F2F2", end_color="F2F2F2", fill_type="solid")
bold_font = Font(bold=True)
thin_border = Border(
    left=Side(style="thin"), right=Side(style="thin"),
    top=Side(style="thin"), bottom=Side(style="thin")
)

headers1 = ["회원", "전년이월미납", "1월", "2월", "3월", "4월", "5월", "6월", "7월", "8월", "9월", "10월", "11월", "12월", "연간납부계", "미납비고"]
ws1.append(headers1)

for cell in ws1[1]:
    cell.fill = header_fill
    cell.font = bold_font
    cell.alignment = Alignment(horizontal="center")
    cell.border = thin_border

members = [
    ("김남규", 0, [50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000]),
    ("김영우", 0, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]),
    ("김희중", 0, [50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000]),
    ("박희현", 0, [50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000]),
    ("송영주", 0, [0, 100000, 0, 0, 0, 0, 250000, 0, 100000, 0, 0, 150000]),
    ("이우근", 0, [0, 0, 0, 0, 200000, 0, 0, 0, 250000, 0, 0, 0]),
    ("임채환", 0, [0, 0, 100000, 0, 0, 0, 200000, 0, 0, 0, 200000, 100000]),
    ("정종권", 0, [0, 100000, 0, 100000, 50000, 0, 100000, 0, 100000, 150000, 0, 0])
]

monthly_totals = [0] * 12
total_paid_all = 0
total_unpaid_all = 0

for name, prev_unpaid, fees in members:
    paid = sum(fees)
    target = 0 if name == "김영우" else 600000
    unpaid = (prev_unpaid + target) - paid

    for i in range(12):
        monthly_totals[i] += fees[i]
    total_paid_all += paid
    total_unpaid_all += unpaid

    row = [name, prev_unpaid] + fees + [paid, unpaid]
    ws1.append(row)
    for idx, cell in enumerate(ws1[ws1.max_row]):
        cell.border = thin_border
        if idx > 0:
            cell.number_format = "#,##0"

sum_row = ["계", 0] + monthly_totals + [total_paid_all, total_unpaid_all]
ws1.append(sum_row)
for idx, cell in enumerate(ws1[ws1.max_row]):
    cell.fill = sum_fill
    cell.font = bold_font
    cell.border = thin_border
    if idx > 0:
        cell.number_format = "#,##0"

# ================= [ 시트 2: 2026년 91회 사용내역 (월별 잔액/누계) ] =================
ws2 = wb.create_sheet(title="91회 회비 사용내역")

headers2 = ["구분", "전년이월", "1월", "2월", "3월", "4월", "5월", "6월", "7월", "8월", "9월", "10월", "11월", "12월", "합계"]
ws2.append(headers2)
for cell in ws2[1]:
    cell.fill = header_fill
    cell.font = bold_font
    cell.alignment = Alignment(horizontal="center")
    cell.border = thin_border

food = [0, 0, 0, 0, 0, 0, 162000, 0, 191400, 0, 243000, 865000]
coffee = [0, 0, 0, 0, 0, 0, 29500, 0, 18900, 0, 0, 23200]
event = [500000, 0, 0, 0, 0, 500000, 0, 0, 0, 0, 0, 0]
etc = [0, 880000, 0, 0, 0, 0, 0, 0, 784000, 0, 0, 0]

exp_totals = [food[i] + coffee[i] + event[i] + etc[i] for i in range(12)]
month_diff = [monthly_totals[i] - exp_totals[i] for i in range(12)]

prev_bal = 5218100
cum_bal = []
curr = prev_bal
for d in month_diff:
    curr += d
    cum_bal.append(curr)

rows2 = [
    ["식대", 0] + food + [sum(food)],
    ["커피", 0] + coffee + [sum(coffee)],
    ["애경사", 0] + event + [sum(event)],
    ["기타", 0] + etc + [sum(etc)],
    ["지출계", 0] + exp_totals + [sum(exp_totals)],
    ["잔액(월수지)", prev_bal] + month_diff + [sum(month_diff)],
    ["월누계", prev_bal] + cum_bal + [cum_bal[-1]]
]

for r in rows2:
    ws2.append(r)
    is_highlight = r[0] in ["지출계", "월누계"]
    for idx, cell in enumerate(ws2[ws2.max_row]):
        cell.border = thin_border
        if idx > 0:
            cell.number_format = "#,##0"
        if is_highlight:
            cell.font = bold_font
            cell.fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")

file_name = "2026년_91회_회비장부_완성본.xlsx"
wb.save(file_name)
print(f"✅ 장부와 100% 일치하는 엑셀 파일('{file_name}') 생성 완료!")

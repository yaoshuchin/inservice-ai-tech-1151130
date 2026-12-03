import json
import os
import openpyxl
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

with open('seminars.json', 'r', encoding='utf-8') as f:
    all_data = json.load(f)

def parse_sort_key(d):
    import re
    m = re.search(r'(\d{4})[/-](\d{1,2})[/-](\d{1,2})', d.get('日期', ''))
    if m:
        return (int(m.group(1)), int(m.group(2)), int(m.group(3)), d.get('序號', 0))
    return (9999, 12, 31, d.get('序號', 0))

all_data_sorted = sorted(all_data, key=parse_sort_key)

# Filter for sheets
sheet1_data = all_data_sorted
sheet2_data = [
    d for d in all_data_sorted
    if 'AI' in (d.get('上述主題分類') or '')
    or 'AI' in (d.get('研習名稱') or '').upper()
    or '人工智慧' in (d.get('研習名稱') or '')
]
sheet3_data = [
    d for d in all_data_sorted
    if d.get('線上/實體') in ['線上', '混成'] or (d.get('meet網址') or '').strip()
]
sheet4_data = [
    d for d in all_data_sorted
    if any(k in (d.get('上述主題分類') or '') for k in ['科技', '生活科技', '資訊科技'])
    or any(k in (d.get('研習名稱') or '') for k in ['科技', '生活科技', '資訊科技', '資科', '生科'])
]
sheet5_data = [
    d for d in all_data_sorted
    if d.get('來源') == '媒體素養講座' or '媒體素養' in (d.get('上述主題分類') or '')
]

def is_ai_item(d):
    return (
        'AI' in (d.get('上述主題分類') or '')
        or 'AI' in (d.get('研習名稱') or '').upper()
        or '人工智慧' in (d.get('研習名稱') or '')
    )

def has_actual_url(d):
    m = (d.get('meet網址') or '').strip()
    return 'http://' in m or 'https://' in m

sheet6_data = [
    d for d in all_data_sorted
    if is_ai_item(d) and has_actual_url(d)
]
sheet7_data = [
    d for d in all_data_sorted
    if is_ai_item(d) and (d.get('meet網址') or '').strip() and not has_actual_url(d)
]

print("=== 同步 Excel 各工作表筆數 ===")
print(f"  1. 以上全部: {len(sheet1_data)} 筆")
print(f"  2. AI: {len(sheet2_data)} 筆")
print(f"  3. 線上研習: {len(sheet3_data)} 筆")
print(f"  4. 科技、生活科技、資訊科技: {len(sheet4_data)} 筆")
print(f"  5. 媒體素養講座: {len(sheet5_data)} 筆")
print(f"  6. AI線上研習: {len(sheet6_data)} 筆")
print(f"  7. mail通知: {len(sheet7_data)} 筆")

output_filename = "全國教師在職進修研習_1151130_1160103_總表.xlsx"
excel_path = os.path.join(os.path.abspath('.'), output_filename)
wb = openpyxl.Workbook()
wb.remove(wb.active)

headers = [
    '序號', '日期', '研習名稱', '上述主題分類', '線上/實體',
    'meet網址', '研習大綱', '研習地點', '講師', '辦理單位', '研習報名網址'
]

header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
header_font = Font(name="微軟正黑體", size=11, bold=True, color="FFFFFF")
data_font = Font(name="微軟正黑體", size=10)
link_font = Font(name="微軟正黑體", size=10, color="0563C1", underline="single")
center_align = Alignment(horizontal="center", vertical="center", wrap_text=True)
left_align = Alignment(horizontal="left", vertical="top", wrap_text=True)
thin_border = Border(
    left=Side(style='thin', color='D9D9D9'),
    right=Side(style='thin', color='D9D9D9'),
    top=Side(style='thin', color='D9D9D9'),
    bottom=Side(style='thin', color='D9D9D9')
)
odd_row_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
even_row_fill = PatternFill(fill_type=None)

sheets_to_create = [
    ("以上全部", sheet1_data),
    ("AI", sheet2_data),
    ("線上研習", sheet3_data),
    ("科技、生活科技、資訊科技", sheet4_data),
    ("媒體素養講座", sheet5_data),
    ("AI線上研習", sheet6_data),
    ("mail通知", sheet7_data),
]

col_widths = {
    1: 8,   # 序號
    2: 24,  # 日期
    3: 38,  # 研習名稱
    4: 22,  # 上述主題分類
    5: 12,  # 線上/實體
    6: 38,  # meet網址
    7: 50,  # 研習大綱
    8: 28,  # 研習地點
    9: 18,  # 講師
    10: 28, # 辦理單位
    11: 42  # 研習報名網址
}

for sheet_name, data_list in sheets_to_create:
    ws = wb.create_sheet(title=sheet_name)
    ws.views.sheetView[0].showGridLines = True

    ws.append(headers)
    for col_idx in range(1, len(headers) + 1):
        cell = ws.cell(row=1, column=col_idx)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = center_align
    ws.row_dimensions[1].height = 28

    for idx, row in enumerate(data_list, 1):
        row_vals = [
            idx,
            row.get('日期', ''),
            row.get('研習名稱', ''),
            row.get('上述主題分類', ''),
            row.get('線上/實體', ''),
            row.get('meet網址') or '',
            row.get('研習大綱', ''),
            row.get('研習地點', ''),
            row.get('講師', ''),
            row.get('辦理單位', ''),
            row.get('研習報名網址', '')
        ]
        row_vals = [ILLEGAL_CHARACTERS_RE.sub('', v) if isinstance(v, str) else v for v in row_vals]
        ws.append(row_vals)
        r_num = idx + 1
        ws.row_dimensions[r_num].height = 45
        row_fill = odd_row_fill if (idx % 2 == 1) else even_row_fill

        for col_idx, val in enumerate(row_vals, 1):
            c = ws.cell(row=r_num, column=col_idx)
            c.font = data_font
            c.border = thin_border
            if row_fill.fill_type:
                c.fill = row_fill

            if col_idx in [1, 2, 4, 5]:
                c.alignment = center_align
            else:
                c.alignment = left_align

            if col_idx == 11 and val:
                c.hyperlink = val
                c.font = link_font
            if col_idx == 6 and val and str(val).startswith('http') and '\n' not in str(val):
                c.hyperlink = val
                c.font = link_font

    for col_idx, w in col_widths.items():
        ws.column_dimensions[openpyxl.utils.get_column_letter(col_idx)].width = w

try:
    wb.save(excel_path)
    print(f"[OK] 已成功同步更新 Excel：{excel_path}")
except PermissionError:
    fallback_path = os.path.join(os.path.abspath('.'), "全國教師在職進修研習_1151130_1151206_已同步.xlsx")
    wb.save(fallback_path)
    print(f"[WARN] 原檔案正被 Excel 開啟鎖定中，已先將最新同步結果另存至：{fallback_path}")

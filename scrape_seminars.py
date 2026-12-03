import sys, os, re, json, time, argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests
from bs4 import BeautifulSoup
import openpyxl
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

KEYWORDS = ['AI', 'canva', 'notion', 'gemini', '影音', '科技', '生活科技', '資訊科技']

parser = argparse.ArgumentParser(description='全國教師在職進修資訊網研習爬蟲')
parser.add_argument('--start', default='2026/12/30', help='開始日期 YYYY/MM/DD')
parser.add_argument('--end', default='2027/01/03', help='結束日期 YYYY/MM/DD')
parser.add_argument('--out', default='全國教師在職進修研習_1151230_1160103.xlsx', help='輸出 Excel 檔名')
parser.add_argument('--json-out', default='seminars_1151230_1160103.json', help='輸出 JSON 檔名')
args, _ = parser.parse_known_args()

START_DATE = args.start
END_DATE = args.end
OUTPUT_FILENAME = args.out
JSON_OUT = args.json_out

def parse_time_point(t_str):
    if not t_str:
        return None
    t_str = t_str.strip()
    is_pm = '下午' in t_str or '晚上' in t_str
    is_am = '上午' in t_str or '早上' in t_str
    
    m = re.search(r'(\d{1,2})\s*[:：點時]\s*(\d{1,2})?', t_str)
    if m:
        h = int(m.group(1))
        minute = int(m.group(2)) if m.group(2) else 0
        if is_pm and h < 12:
            h += 12
        elif is_am and h == 12:
            h = 0
        return f"{h:02d}:{minute:02d}"
    return None

def determine_meet_info(full_text, location, schedule, intro, title, slot):
    raw_meets = re.findall(r'(?:https?://)?meet\.google\.com/([a-z0-9-]+)', full_text, re.IGNORECASE)
    clean_meet_urls = [f"https://meet.google.com/{code.lower()}" for code in set(raw_meets)]
    
    reurls = re.findall(r'https?://reurl\.cc/[a-zA-Z0-9]+', full_text)
    for ru in reurls:
        if 'EY6zg0' in ru:
            if 'https://meet.google.com/fbx-ocmj-kow' not in clean_meet_urls:
                clean_meet_urls.append('https://meet.google.com/fbx-ocmj-kow')

    teams = re.findall(r'https?://teams\.microsoft\.com/[^\s<>"\']+', full_text, re.IGNORECASE)
    for t in teams:
        clean_meet_urls.append(t.rstrip('.,;:)!*'))
        
    webex = re.findall(r'https?://[a-zA-Z0-9-]+\.webex\.com/[^\s<>"\']+', full_text, re.IGNORECASE)
    for w in webex:
        clean_meet_urls.append(w.rstrip('.,;:)!*'))
        
    zoom = re.findall(r'https?://[a-zA-Z0-9-]+\.zoom\.us/[^\s<>"\']+', full_text, re.IGNORECASE)
    for zm in zoom:
        clean_meet_urls.append(zm.rstrip('.,;:)!*'))

    is_hybrid = any(k in location or k in title or k in schedule for k in ['實體授課、線上觀課', '混成', '實體與線上', '線上與實體'])

    if clean_meet_urls:
        url_str = '\n'.join(clean_meet_urls)
        if is_hybrid:
            return f"混成研習（線上觀課：{url_str}）"
        return url_str

    has_mail_mention = any(k in schedule or k in intro for k in ['通知信', '行前通知', '信箱', 'email', 'Email', 'mail', 'Mail', '電子郵件']) and any(k in schedule or k in intro for k in ['連結', '網址', '會議', '錄取', '寄發', '提供'])

    if 'YouTube線上直播' in schedule or '線上直播' in title or '線上直播' in schedule:
        if has_mail_mention:
            return "線上直播（錄取後Mail發送網址）"
        return "線上直播"

    if 'Google Meet' in location or 'Google Meet' in schedule or 'GoogleMeet' in location or 'GoogleMeet' in schedule:
        if has_mail_mention:
            return "線上研習（Google Meet，課前通知信Mail發送網址）"
        return "線上研習（Google Meet線上教室，待通知）"

    if '線上課程（連結於行前通知信中提供）' in schedule or ('線上課程' in schedule and has_mail_mention) or ('線上' in location and has_mail_mention):
        return "線上研習（行前通知信Mail提供網址）"

    if has_mail_mention and ('線上說明會' in schedule or '線上' in schedule or '遠距' in slot):
        return "線上研習（Mail寄發線上網址）"

    if '研習形式：線上研習' in schedule or '研習形式：線上研習' in intro or '線上研習' in title:
        return "線上研習（主辦單位另行通知網址）"

    if '線上論壇' in title:
        return "線上論壇（主辦單位另行通知網址）"

    if '線上會議室' in location:
        return "線上研習（線上會議室，待主辦發送網址）"

    if '數位遠距教學' in slot and not ('國小' in location and '村' in location) and not ('商工' in location and '街' in location):
        if any(k in location for k in ['線上', '遠距', '(無資料)']) or location == '':
            return "線上研習（數位遠距教學）"

    return ""

def determine_mode(meet_str, location, title, schedule, intro):
    combined = f"{meet_str} {location} {title} {schedule} {intro}"
    if '混成' in combined or ('實體' in combined and ('線上' in combined or '遠距' in combined)):
        return '混成'
    if meet_str.strip():
        return '線上'
    if any(k in combined for k in ['線上', '遠距', '直播', 'Google Meet', 'Teams', 'Webex', 'Zoom']):
        return '線上'
    return '實體'

def determine_categories(matched_keywords, title, outline):
    text = f"{title} {outline}"
    categories = set(matched_keywords)
    
    # AI
    if re.search(r'\bAI\b|人工智慧|生成式AI|GenAI|ChatGPT|Claude', text, re.IGNORECASE):
        categories.add('AI')
    # Canva
    if re.search(r'\bCanva\b', text, re.IGNORECASE):
        categories.add('canva')
    # Notion
    if re.search(r'\bNotion\b', text, re.IGNORECASE):
        categories.add('notion')
    # Gemini
    if re.search(r'\bGemini\b', text, re.IGNORECASE):
        categories.add('gemini')
    # 影音
    if any(k in text for k in ['影音', '影片', '短影音', '剪輯', '視訊', 'CapCut', '剪映']):
        categories.add('影音')
    # 科技
    if '科技' in text:
        categories.add('科技')
    # 生活科技
    if any(k in text for k in ['生活科技', '生科']):
        categories.add('生活科技')
    # 資訊科技
    if any(k in text for k in ['資訊科技', '資科']):
        categories.add('資訊科技')
        
    # Maintain consistent order
    ordered_cats = []
    for k in KEYWORDS:
        if k in categories:
            ordered_cats.append(k)
    return '、'.join(ordered_cats) if ordered_cats else '其他'

def scrape_search_results():
    courses_map = {}
    
    print("啟動瀏覽器進行進階搜尋...", flush=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(
            channel='msedge',
            headless=True,
            args=['--disable-blink-features=AutomationControlled']
        )
        context = browser.new_context(
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0'
        )
        page = context.new_page()
        page.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        page.goto('https://www3.inservice.edu.tw/NAPP/OpenQuery.aspx')
        page.wait_for_load_state('networkidle')

        for kw in KEYWORDS:
            print(f"\n>>> 查詢關鍵字: '{kw}' (日期區間: {START_DATE} ~ {END_DATE}) <<<", flush=True)
            page.locator('#ctl00_CPH_Content_RTB_CourseName').fill(kw)
            page.locator('#ctl00_CPH_Content_RDP_Start_dateInput').fill(START_DATE)
            page.locator('#ctl00_CPH_Content_RDP_End_dateInput').fill(END_DATE)
            page.locator('#ctl00_CPH_Content_RB_Submit').click()
            page.wait_for_timeout(2500)

            # Get total items/pages
            info_el = page.locator('.rgInfoPart')
            info_text = info_el.inner_text() if info_el.count() > 0 else ''
            print(f"搜尋結果資訊: {info_text.strip()}", flush=True)

            m = re.search(r'in\s*(\d+)\s*pages', info_text)
            total_pages = int(m.group(1)) if m else 1

            for current_page in range(1, total_pages + 1):
                rows = page.locator('#ctl00_CPH_Content_RG_SearchResult_ctl00 tbody tr').all()
                found_in_page = 0
                for r in rows:
                    links = r.locator('a[href*="cid="]').all()
                    if links:
                        href = links[0].get_attribute('href')
                        cid = href.split('cid=')[-1].split('&')[0]
                        title = links[0].inner_text().strip()
                        tds = r.locator('td').all()
                        start_d = tds[2].inner_text().strip() if len(tds) > 2 else ''
                        end_d = tds[3].inner_text().strip() if len(tds) > 3 else ''
                        unit = tds[4].inner_text().strip().replace('\n', ' ') if len(tds) > 4 else ''
                        
                        if cid not in courses_map:
                            courses_map[cid] = {
                                'cid': cid,
                                'title': title,
                                'start_date': start_d,
                                'end_date': end_d,
                                'unit': unit,
                                'matched_keywords': [kw]
                            }
                        else:
                            if kw not in courses_map[cid]['matched_keywords']:
                                courses_map[cid]['matched_keywords'].append(kw)
                        found_in_page += 1

                print(f"關鍵字 '{kw}' 第 {current_page}/{total_pages} 頁: 擷取到 {found_in_page} 筆", flush=True)

                if current_page < total_pages:
                    next_btn = page.locator('button.rgPageNext')
                    if next_btn.count() > 0:
                        old_first_cid = rows[0].locator('a[href*="cid="]').first.get_attribute('href') if rows else None
                        next_btn.click()
                        page.wait_for_timeout(1000)
                        for _ in range(25):
                            new_rows = page.locator('#ctl00_CPH_Content_RG_SearchResult_ctl00 tbody tr').all()
                            if new_rows:
                                new_first_link = new_rows[0].locator('a[href*="cid="]').first
                                if new_first_link.count() > 0:
                                    new_href = new_first_link.get_attribute('href')
                                    if new_href != old_first_cid:
                                        break
                            page.wait_for_timeout(200)

        browser.close()

    print(f"\n搜尋完成！共取得 {len(courses_map)} 筆不重複研習。", flush=True)
    return courses_map

def clean_lecturer(raw_text):
    if not raw_text:
        return ''
    cleaned = re.sub(r'\[.*?\]', '', raw_text).strip()
    return cleaned if cleaned else raw_text.strip()

def clean_organizer(raw_text):
    if not raw_text:
        return ''
    m = re.search(r'開課單位[：:\s]*([\s\S]*?)(?=．承\s*辦\s*人|承\s*辦\s*人|$)', raw_text)
    if m:
        cleaned = re.sub(r'\s+', ' ', m.group(1)).strip()
        if cleaned:
            return cleaned
    lines = [l.strip() for l in raw_text.splitlines() if l.strip()]
    for l in lines:
        if '開課單位' in l:
            continue
        if '承辦人' in l or '姓' in l or '電話' in l:
            break
        return l
    return re.sub(r'\s+', ' ', raw_text).strip()

def fetch_single_detail(cid, course_info):
    url = f'https://www3.inservice.edu.tw/NAPP/CourseView.aspx?cid={cid}'
    s = requests.Session()
    s.headers.update({'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'})
    
    date_str = ""
    location = ""
    outline = ""
    lecturer = ""
    organizer = course_info.get('unit', '')
    meet_note = ""
    mode = "實體"
    
    try:
        r = s.get(url, timeout=12)
        soup = BeautifulSoup(r.text, 'html.parser')

        # Parse table fields
        info = {}
        for tr in soup.find_all('tr'):
            cells = tr.find_all(['td', 'th'])
            for i in range(0, len(cells)-1, 2):
                k = re.sub(r'[\s\u2003\xa0．：:]+', '', cells[i].text)
                v = cells[i+1].text.strip()
                if k and v and k not in info:
                    info[k] = v

        # Title
        title_el = soup.find('span', {'class': 'txt_CourseName'})
        title = title_el.text.strip() if title_el else course_info['title']

        # Date
        date_str = info.get('上課日期', f"{course_info['start_date']} ~ {course_info['end_date']}")

        # Location
        location = info.get('上課地點', '')

        # Lecturer (師資 / 講師 / 主講人)
        raw_teacher = info.get('師資', '') or info.get('講師', '') or info.get('主講人', '')
        lecturer = clean_lecturer(raw_teacher)

        # Unit / Organizer
        raw_org = info.get('開課單位', '') or info.get('辦理單位', '') or info.get('承辦單位', '') or organizer
        organizer = clean_organizer(raw_org)

        # Slot and hours
        slot = info.get('課程時段', '')
        hours = info.get('研習時數', '')

        # Outline
        intro = info.get('課程簡介', '')
        schedule = info.get('課程表及注意事項', '')
        if intro and schedule and schedule != '0':
            outline = f"【課程簡介】\n{intro}\n\n【課程表及注意事項】\n{schedule}"
        elif intro:
            outline = intro
        elif schedule and schedule != '0':
            outline = schedule
        else:
            outline = ''

        # Meet info & mode
        full_text = f"{title}\n{location}\n{slot}\n{intro}\n{schedule}"
        meet_note = determine_meet_info(full_text, location, schedule, intro, title, slot)
        mode = determine_mode(meet_note, location, title, schedule, intro)

    except Exception as e:
        print(f"Error fetching CID {cid}: {e}", flush=True)
        title = course_info['title']
        date_str = f"{course_info['start_date']} ~ {course_info['end_date']}"

    # Subject classification
    category_str = determine_categories(course_info.get('matched_keywords', []), title, outline)

    return {
        'cid': cid,
        '日期': date_str,
        '研習名稱': title,
        '上述主題分類': category_str,
        '線上/實體': mode,
        'meet網址': meet_note,
        '研習大綱': outline,
        '研習地點': location,
        '講師': lecturer,
        '辦理單位': organizer,
        '研習報名網址': url,
        'matched_keywords': course_info.get('matched_keywords', [])
    }

def main():
    courses_map = scrape_search_results()
    
    print(f"\n正在以多執行緒擷取 {len(courses_map)} 筆研習詳細內容...", flush=True)
    all_data = []
    start_time = time.time()
    
    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = {executor.submit(fetch_single_detail, cid, cinfo): cid for cid, cinfo in courses_map.items()}
        for i, future in enumerate(as_completed(futures), 1):
            res = future.result()
            all_data.append(res)
            if i % 15 == 0 or i == len(courses_map):
                print(f"進度: {i}/{len(courses_map)} 筆完成", flush=True)

    print(f"詳細資料擷取完成！耗時 {time.time() - start_time:.1f} 秒", flush=True)

    # Sort all_data by date then cid
    all_data.sort(key=lambda x: (x['日期'], x['cid']))

    # Filter for the 4 requested sheets:
    # 1. 以上全部
    sheet1_data = all_data

    # 2. AI
    sheet2_data = [d for d in all_data if 'AI' in d['上述主題分類'] or 'AI' in d['研習名稱'].upper() or '人工智慧' in d['研習名稱']]

    # 3. 線上研習 (線上/實體 為 線上 或 混成，或者有 meet 網址)
    sheet3_data = [d for d in all_data if d['線上/實體'] in ['線上', '混成'] or d['meet網址'].strip()]

    # 4. 科技、生活科技、資訊科技
    def is_tech(d):
        cats = d['上述主題分類']
        name = d['研習名稱']
        return any(k in cats for k in ['科技', '生活科技', '資訊科技']) or any(k in name for k in ['科技', '生活科技', '資訊科技', '資科', '生科'])

    sheet4_data = [d for d in all_data if is_tech(d)]

    print(f"\n=== 各工作表筆數統計 ===")
    print(f"  工作表 1 '以上全部': {len(sheet1_data)} 筆")
    print(f"  工作表 2 'AI': {len(sheet2_data)} 筆")
    print(f"  工作表 3 '線上研習': {len(sheet3_data)} 筆")
    print(f"  工作表 4 '科技、生活科技、資訊科技': {len(sheet4_data)} 筆")

    # Output file
    output_filename = OUTPUT_FILENAME
    excel_path = os.path.join(os.path.abspath('.'), output_filename)
    wb = openpyxl.Workbook()
    wb.remove(wb.active) # Remove default sheet

    # 11 headers requested:
    # 1序號 2日期 3研習名稱 4上述主題分類 5線上/實體 6meet網址 7研習大綱 8研習地點 9講師 10辦理單位 11研習報名網址
    headers = [
        '序號', '日期', '研習名稱', '上述主題分類', '線上/實體',
        'meet網址', '研習大綱', '研習地點', '講師', '辦理單位', '研習報名網址'
    ]

    # Styling definitions
    header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid") # Navy Blue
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

    # 奇數列用淡藍色標示 (Zebra striping on odd numbered data rows)
    # Using a soft elegant light blue: #D9E1F2 or #EAF2F8
    odd_row_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
    even_row_fill = PatternFill(fill_type=None)

    sheets_to_create = [
        ("以上全部", sheet1_data),
        ("AI", sheet2_data),
        ("線上研習", sheet3_data),
        ("科技、生活科技、資訊科技", sheet4_data),
    ]

    for sheet_name, data_list in sheets_to_create:
        ws = wb.create_sheet(title=sheet_name)
        ws.views.sheetView[0].showGridLines = True
        
        # Write headers
        ws.append(headers)
        for col_idx in range(1, len(headers) + 1):
            cell = ws.cell(row=1, column=col_idx)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = center_align
        ws.row_dimensions[1].height = 28

        # Write data rows
        for idx, row in enumerate(data_list, 1):
            row_vals = [
                idx,
                row['日期'],
                row['研習名稱'],
                row['上述主題分類'],
                row['線上/實體'],
                row['meet網址'],
                row['研習大綱'],
                row['研習地點'],
                row['講師'],
                row['辦理單位'],
                row['研習報名網址']
            ]
            row_vals = [ILLEGAL_CHARACTERS_RE.sub('', v) if isinstance(v, str) else v for v in row_vals]
            ws.append(row_vals)
            r_num = idx + 1
            ws.row_dimensions[r_num].height = 45

            # 奇數列淡藍色斑馬紋 (idx 1, 3, 5... -> odd_row_fill)
            row_fill = odd_row_fill if (idx % 2 == 1) else even_row_fill

            for col_idx, val in enumerate(row_vals, 1):
                c = ws.cell(row=r_num, column=col_idx)
                c.font = data_font
                c.border = thin_border
                if row_fill.fill_type:
                    c.fill = row_fill
                
                # Alignments
                if col_idx in [1, 2, 4, 5]: # 序號, 日期, 主題分類, 線上/實體
                    c.alignment = center_align
                else:
                    c.alignment = left_align

                # Hyperlink for 研習報名網址 (Col 11)
                if col_idx == 11 and val:
                    c.hyperlink = val
                    c.font = link_font

                # Hyperlink for meet網址 (Col 6)
                if col_idx == 6 and val and val.startswith('http') and '\n' not in val:
                    c.hyperlink = val
                    c.font = link_font

        # Adjust column widths
        col_widths = {
            1: 8,   # 序號
            2: 22,  # 日期
            3: 38,  # 研習名稱
            4: 20,  # 上述主題分類
            5: 12,  # 線上/實體
            6: 35,  # meet網址
            7: 50,  # 研習大綱
            8: 25,  # 研習地點
            9: 16,  # 講師
            10: 28, # 辦理單位
            11: 40  # 研習報名網址
        }
        for col_idx, w in col_widths.items():
            col_letter = openpyxl.utils.get_column_letter(col_idx)
            ws.column_dimensions[col_letter].width = w

    wb.save(excel_path)
    print(f"\n[OK] Excel 檔案已成功產製儲存至: {excel_path}")

    if JSON_OUT:
        json_items = []
        for idx, row in enumerate(sheet1_data, 1):
            json_items.append({
                '序號': idx,
                '日期': row['日期'],
                '研習名稱': row['研習名稱'],
                '上述主題分類': row['上述主題分類'],
                '線上/實體': row['線上/實體'],
                'meet網址': row['meet網址'] or None,
                '研習大綱': row['研習大綱'],
                '研習地點': row['研習地點'],
                '講師': row['講師'],
                '辦理單位': row['辦理單位'],
                '研習報名網址': row['研習報名網址'],
            })
        with open(JSON_OUT, 'w', encoding='utf-8') as jf:
            json.dump(json_items, jf, ensure_ascii=False, indent=2)
        print(f"[OK] JSON 檔案已儲存至: {JSON_OUT}")

if __name__ == '__main__':
    main()

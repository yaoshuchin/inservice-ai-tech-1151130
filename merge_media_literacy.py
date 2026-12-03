import json
import datetime

with open('seminars.json', 'r', encoding='utf-8') as f:
    seminars = json.load(f)

# Filter out any previously merged media literacy items for idempotency
base_seminars = [s for s in seminars if s.get('來源') != '媒體素養講座']
print('Base seminars:', len(base_seminars))

with open('media_literacy_parsed.json', 'r', encoding='utf-8') as f:
    ml = json.load(f)

speakers = ml['speakers']
lectures = ml['lectures']
weekdays = ['一', '二', '三', '四', '五', '六', '日']
next_id = max((s['序號'] for s in base_seminars), default=0) + 1

for lec in lectures:
    dt = datetime.datetime.strptime(lec['date'], '%Y-%m-%d')
    wd = weekdays[dt.weekday()]
    date_str = f"{dt.year}/{dt.month}/{dt.day}({wd}) 20:00-21:00"

    spk_names = []
    spk_bios = []
    for sid in lec['speakers']:
        sp = speakers.get(sid, {})
        if sp:
            spk_names.append(sp['name'])
            spk_bios.append(f"• {sp['name']}（{sp['org']} {sp['role']}）：{sp['bio']}")

    yt_url = f"https://www.youtube.com/watch?v={lec['video']}"
    lec_page_url = f"https://media-literacy-lectures-115-116.yilinteacher.chatgpt.site/#lecture-{lec['id']}"

    tags = ['媒體素養'] + lec.get('tags', [])
    if '科技' in lec['title'] or '科技' in lec['summary']:
        if '科技' not in tags:
            tags.append('科技')

    outline = f"【講座簡介】\n{lec['summary']}\n\n【講師介紹】\n" + "\n".join(spk_bios)

    item = {
        '序號': next_id,
        '日期': date_str,
        '研習名稱': f"【媒體素養第{lec['id']:02d}場】{lec['title']}",
        '上述主題分類': '、'.join(tags),
        '線上/實體': '線上',
        'meet網址': yt_url,
        '研習大綱': outline,
        '研習地點': 'YouTube 線上直播（週一 20:00–21:00，免事先報名）',
        '講師': '、'.join(spk_names),
        '辦理單位': '115–116年中小學媒體素養主題式線上講座',
        '研習報名網址': lec_page_url,
        '來源': '媒體素養講座'
    }
    base_seminars.append(item)
    next_id += 1

with open('seminars.json', 'w', encoding='utf-8') as f:
    json.dump(base_seminars, f, ensure_ascii=False, indent=2)

print('Total seminars after merge:', len(base_seminars))

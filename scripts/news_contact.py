"""HB-1081: fixed contact block at the end of travel news articles.

Run `python3 scripts/news_contact.py` after adding or editing news pages; it is
idempotent. `--check` fails when any travel article lacks the exact block, so a
new article cannot ship without it. Learning and trade articles have their slot
defined (TEXT[category]) but no approved wording yet, so nothing is rendered.
"""
import json
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANGS = ['zh-hans', 'zh-hant', 'en', 'ja']
MAIL = 'info@nice.okinawa'
PHONE = '+81 70-8952-3968'
WA = 'https://wa.me/817089523968'

# Wan-approved wording, 2026-12-29 (HB-1081 column N). Do not edit.
TEXT = {
    'travel': {
        'zh-hans': ('需要在冲绳安排？', 'Nice Okinawa 是冲绳当地的安排窗口，包船钓鱼、浮潜、包车、企业团建都可以找我们，中文、英文、日文都能沟通。', '邮箱：{mail} ｜ WhatsApp：{phone}'),
        'zh-hant': ('需要在沖繩安排？', 'Nice Okinawa 是沖繩當地的安排窗口，包船釣魚、浮潛、包車、企業團建都可以找我們，中文、英文、日文都能溝通。', '信箱：{mail} ｜ WhatsApp：{phone}'),
        'en': ('Planning something in Okinawa?', 'Nice Okinawa is your local contact on the island. We can help you arrange private fishing charters, snorkeling, a private car with driver, and company team building, in English, Chinese or Japanese.', 'Email: {mail} | WhatsApp: {phone}'),
        'ja': ('沖縄での手配をお考えの方へ', 'Nice Okinawaは沖縄現地の手配窓口です。釣り船のチャーター、シュノーケリング、貸切車、企業のチームビルディングまで、日本語・英語・中国語でご相談いただけます。', 'メール：{mail} ｜ WhatsApp：{phone}'),
    },
    # Slots only; wording waits for Wan (HB-1081 step 4).
    'learning': None,
    'trade': None,
}
RELATED = {'zh-hans': '相关服务：', 'zh-hant': '相關服務：', 'en': 'Related service: ', 'ja': '関連サービス：'}
SERVICES = {
    'fishing': ({l: 'https://fishing.nice.okinawa/' for l in LANGS},
                {'zh-hans': '冲绳包船钓鱼', 'zh-hant': '沖繩包船釣魚', 'en': 'Okinawa private fishing charters', 'ja': '沖縄の釣り船チャーター'}),
    'snorkel': ({l: 'https://snorkel.nice.okinawa/' for l in LANGS},
                {'zh-hans': '冲绳浮潜', 'zh-hant': '沖繩浮潛', 'en': 'Okinawa snorkeling', 'ja': '沖縄のシュノーケリング'}),
    'activity': ({'zh-hans': 'https://activity.nice.okinawa/', 'zh-hant': 'https://activity.nice.okinawa/zh-TW/',
                  'en': 'https://activity.nice.okinawa/en/', 'ja': 'https://activity.nice.okinawa/ja/'},
                 {'zh-hans': '冲绳包车与当地活动', 'zh-hant': '沖繩包車與當地活動', 'en': 'Okinawa private car and local activities', 'ja': '沖縄の貸切車・現地アクティビティ'}),
    'mice': ({'zh-hans': 'https://nice.okinawa/zh-hans/partners/mice/', 'zh-hant': 'https://nice.okinawa/zh-hant/partners/mice/',
              'en': 'https://nice.okinawa/en/partners/mice/', 'ja': 'https://nice.okinawa/en/partners/mice/'},
             {'zh-hans': '企业团建与会议（MICE）', 'zh-hant': '企業團建與會議（MICE）', 'en': 'MICE and company team building', 'ja': '企業のチームビルディング・MICE'}),
}
BLOCK = re.compile(r'<section class="news-contact"[^>]*>.*?</section>', re.S)


def category(source):
    names = []
    for raw in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', source, re.S):
        try:
            data = json.loads(raw)
        except ValueError:
            continue
        for node in (data if isinstance(data, list) else data.get('@graph', [data])):
            author = node.get('author', {}) if isinstance(node, dict) else {}
            for item in (author if isinstance(author, list) else [author]):
                names.append(item.get('name', '') if isinstance(item, dict) else str(item))
    dateline = re.search(r'<p class="date">([^<]*)</p>', source)
    if dateline and '·' in dateline.group(1):
        names.append(dateline.group(1).split('·')[-1].strip())
    joined = ' '.join(names)
    if re.search(r'深耕|Shinko|Sinko', joined, re.I):
        return 'learning'
    if re.search(r'CATALINA JAPAN', joined, re.I):
        return 'trade'
    if 'Nice Okinawa' in joined:
        return 'travel'
    return None


def service(slug):
    if re.search(r'fishing|angl|squid|(^|-)gt(-|$)', slug):
        return 'fishing'
    if re.search(r'snorkel|whale|kerama|diving|coral', slug):
        return 'snorkel'
    if re.search(r'mice|conference|convention|incentive|team-building|groups?(-|$)', slug):
        return 'mice'
    return 'activity'


def block(cat, lang, slug):
    text = TEXT.get(cat)
    if not text:
        return ''
    head, body, contact = text[lang]
    contact = escape(contact).format(mail=f'<a href="mailto:{MAIL}">{MAIL}</a>', phone=f'<a href="{WA}">{PHONE}</a>')
    urls, labels = SERVICES[service(slug)]
    return (f'<section class="news-contact" data-news-contact="{cat}" style="margin-top:28px;padding-top:8px;border-top:1px solid #cfd8d3"><p><strong>{escape(head)}</strong></p>'
            f'<p>{escape(body)}</p><p>{contact}</p>'
            f'<p>{escape(RELATED[lang])}<a href="{urls[lang]}">{escape(labels[lang])}</a></p></section>')


def place(source, html):
    source = BLOCK.sub('', source)
    if not html:
        return source
    start = source.find('<main')
    for anchor in ('<p class="source"', '<p class="author"', '<footer', '</main>'):
        at = source.find(anchor, start)
        if at != -1:
            return source[:at] + html + source[at:]
    raise ValueError('no place for contact block')


def articles():
    for lang in LANGS:
        for path in sorted((ROOT / lang / 'news').glob('*/index.html')):
            yield lang, path.parent.name, path


def main(check=False):
    counts, stale, unknown = {}, [], set()
    for lang, slug, path in articles():
        source = path.read_text(encoding='utf-8')
        cat = category(source)
        if cat is None:
            unknown.add(slug)
            continue
        wanted = place(source, block(cat, lang, slug))
        if TEXT.get(cat):
            counts[cat] = counts.get(cat, 0) + 1
        if wanted != source:
            stale.append(str(path.relative_to(ROOT)))
            if not check:
                path.write_text(wanted, encoding='utf-8')
    print('HB-1081 contact block:', counts, '| changed' if not check else '| stale', len(stale), '| unclassified', sorted(unknown))
    return 1 if check and stale else 0


if __name__ == '__main__':
    sys.exit(main('--check' in sys.argv))

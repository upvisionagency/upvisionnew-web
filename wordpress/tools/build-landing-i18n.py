"""Landing pages in other languages: texts from data/landing-i18n/<lang>.json fill the segment dictionary i18n/<lang>.json,
then tools/i18n.py writes pages-<lang>/page-<slug>.json.  Usage: python3 -I tools/build-landing-i18n.py [lang ...]"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
SLUGS = ['marketing-pre-montazne-firmy', 'bezplatny-audit-e-shopu', 'marketingova-agentura-2027', 'webova-stranka-za-490-eur', 'ai-procesy-konzultacia', 'marketing-pre-kozmeticke-firmy-a-salony']
REF = {'cs': 'Reference {}', 'en': '{} case study'}
def tr_seg(m, T, lang):
    if m in T: return T[m]
    x = re.fullmatch(r'UPVISION – (.*)', m)
    if x: return 'UPVISION – ' + T[x.group(1)]
    x = re.fullmatch(r'<span aria-current="page">(.*)</span>', m)
    if x: return f'<span aria-current="page">{T[x.group(1)]}</span>'
    x = re.fullmatch(r'<span class="upv-line">(.*?)</span><span class="upv-line upv-hl-line"><span class="upv-hl">(.*?)</span></span>', m)
    if x: return f'<span class="upv-line">{T[x.group(1)]}</span><span class="upv-line upv-hl-line"><span class="upv-hl">{T[x.group(2)]}</span></span>'
    x = re.fullmatch(r'(.*) <span style="color:#EC1B35">(.*)</span>', m)
    if x:
        a, b = T[x.group(1) + '|' + x.group(2)].split('|'); return f'{a} <span style="color:#EC1B35">{b}</span>'
    x = re.fullmatch(r'<span class="upv-lbl">(.*)</span>', m)
    if x: return f'<span class="upv-lbl">{T[x.group(1)]}</span>'
    if 'Radšej zavoláte?' in m: return m.replace('Radšej zavoláte?', T['Radšej zavoláte?'])
    x = re.fullmatch(r'Referencia (.*)', m)
    if x: return REF[lang].format(T.get(x.group(1), x.group(1)))
    raise KeyError(m)
for lang in sys.argv[1:] or ['cs', 'en']:
    L = json.load(open(os.path.join(ROOT, 'data', 'landing-i18n', lang + '.json'), encoding='utf-8')); T = L['strings']
    files = [os.path.join(ROOT, 'pages', f'page-{s}.json') for s in SLUGS]
    miss = json.loads(subprocess.run([sys.executable, '-I', os.path.join(HERE, 'i18n.py'), 'extract', lang] + files, check=True, capture_output=True, text=True).stdout)
    dp = os.path.join(ROOT, 'i18n', lang + '.json'); d = json.load(open(dp, encoding='utf-8'))
    for m in miss: d[m] = tr_seg(m, T, lang)
    json.dump(d, open(dp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    up = os.path.join(ROOT, 'i18n', lang + '-urls.json'); u = json.load(open(up, encoding='utf-8'))
    pp = os.path.join(ROOT, 'i18n', lang + '-pages.json'); pg = json.load(open(pp, encoding='utf-8'))
    for s in SLUGS:
        t = L['pages'][s]; u['/' + s] = '/' + t['slug'] + '/'
        title = T[json.load(open(os.path.join(ROOT, 'pages', f'page-{s}.json')))['title'].split(' – ', 1)[1]]
        pg = [x for x in pg if x['sk'] != '/' + s]
        pg.append({'sk': '/' + s, 'file': f'page-{s}.json', lang: '/' + t['slug'] + '/', 'slug': t['slug'], 'title': title, 'seo_title': t['seo_title'], 'seo_desc': t['seo_desc'], 'focuskw': t['focuskw']})
    json.dump(u, open(up, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(pg, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for s in SLUGS:
        subprocess.run([sys.executable, '-I', os.path.join(HERE, 'i18n.py'), 'apply', lang, os.path.join(ROOT, 'pages', f'page-{s}.json'), os.path.join(ROOT, 'pages-' + lang, f'page-{s}.json')], check=True)
    print(lang, 'new segments', len(miss))

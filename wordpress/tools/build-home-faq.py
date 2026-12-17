"""FAQ section for the homepage in every language: texts from data/home-faq.json, output pages/home-faq-<lang>.json
(one Elementor section, inserted into the stored homepage layout before the #audit section).
Usage: python3 -I tools/build-home-faq.py"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, HERE)
import upvlib as u
D = json.load(open(os.path.join(ROOT, 'data', 'home-faq.json'), encoding='utf-8'))
for lang, F in D.items():
    eb, btn, urls = 'Časté otázky', 'Všetky otázky', {}
    if lang != 'sk':
        d = json.load(open(os.path.join(ROOT, 'i18n', lang + '.json'), encoding='utf-8'))
        eb, btn = d[eb], d[btn]
        urls = {'/' + k.strip('/'): '/' + v.strip('/') + '/' for k, v in json.load(open(os.path.join(ROOT, 'i18n', lang + '-urls.json'), encoding='utf-8')).items()}
    def href(m):
        p = '/' + m.group(1).strip('/')
        if lang != 'sk' and p not in urls: sys.exit(f'{lang}: no translated path for {p}')
        return 'href="' + (urls.get(p) or p + '/') + '"'
    items = [{'q': f['q'], 'a': [re.sub(r'href="(/[^"#]*)"', href, p) for p in f['a']]} for f in F['items']]
    hd = u.sheader(F['title'], eb); hd['settings']['margin'] = u.mb(40); hd['settings']['margin_mobile'] = u.mb(40)
    all_href = (urls.get('/tipy/caste-otazky') if lang != 'sk' else '/tipy/caste-otazky') or sys.exit(lang + ': no FAQ page path')
    left = u.con([hd, u.con([u.B(btn, all_href, style='outline', tone='light')], d='row', d_m='row')], w=u.px(360, 'px'), w_t=100, w_m=100, extra={'_flex_size': 'none'})
    right = u.con([u.T(u.faq_list(items), extra={'_title': 'Otázky (accordion)'}), u.faq_schema(items)], w=None, extra={'_flex_size': 'grow'})
    sec = u.section([u.con([left, right], d='row', d_t='column', g=48)], 'white', anchor='caste-otazky', title='Časté otázky', cls='upv-page')
    out = os.path.join(ROOT, 'pages', f'home-faq-{lang}.json')
    json.dump(sec, open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(lang, len(json.dumps(sec)), sorted(set(re.findall(r'href=\\?"([^"\\]+)', json.dumps(sec, ensure_ascii=False)))))

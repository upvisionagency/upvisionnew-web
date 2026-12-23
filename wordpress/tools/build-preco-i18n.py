"""Prečo UPVISION in the other languages: text pieces come from data/preco-upvision-i18n.json, the segment dictionary
i18n/<lang>.json gets the pairs it lacks, and tools/i18n.py writes pages-<lang>/page-preco-upvision.json.
Usage: python3 -I tools/build-preco-i18n.py [lang ...]"""
import importlib.util, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, HERE)
sp = importlib.util.spec_from_file_location('upv_i18n', os.path.join(HERE, 'i18n.py')); i18n = importlib.util.module_from_spec(sp); sp.loader.exec_module(i18n)
LANGS = ['en', 'cs', 'de', 'uk']; DIRS = {'en': 'en', 'cs': 'cs', 'de': 'de', 'uk': 'ua'}
SLUG = 'preco-upvision'; SRC = os.path.join(ROOT, 'pages', f'page-{SLUG}.json')
T = json.load(open(os.path.join(ROOT, 'data', 'preco-upvision-i18n.json'), encoding='utf-8')); META = T.pop('_meta')
for lang in sys.argv[1:] or LANGS:
    n = LANGS.index(lang); m = META[lang]
    dp = os.path.join(ROOT, 'i18n', lang + '.json'); d = json.load(open(dp, encoding='utf-8'))
    miss = []
    def fn(t):
        if t not in d and t not in miss: miss.append(t)
        return t
    i18n.walk(json.load(open(SRC, encoding='utf-8')), fn)
    def node(mm):
        raw = mm.group(0); t = raw.strip()
        if not t: return raw
        lead = raw[:len(raw) - len(raw.lstrip())]; trail = raw[len(raw.rstrip()):]
        if t in T: return lead + T[t][n] + trail
        if t in d: return lead + d[t] + trail
        return None
    added = 0; skipped = []
    for s in miss:
        ok = True
        def rep(mm):
            global ok
            r = node(mm)
            if r is None: ok = False; return mm.group(0)
            return r
        out = re.sub(r'[^<>]+(?=<|$)', rep, s)
        if ok: d[s] = out; added += 1
        else: skipped.append(s)
    json.dump(d, open(dp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    up = os.path.join(ROOT, 'i18n', lang + '-urls.json'); u = json.load(open(up, encoding='utf-8')); u['/' + SLUG] = '/' + m['slug'] + '/'
    json.dump(u, open(up, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    pp = os.path.join(ROOT, 'i18n', lang + '-pages.json'); pg = [x for x in json.load(open(pp, encoding='utf-8')) if x['sk'] != '/' + SLUG]
    pg.append({'sk': '/' + SLUG, 'file': f'page-{SLUG}.json', lang: '/' + m['slug'] + '/', 'slug': m['slug'], 'title': m['title'], 'seo_title': m['seo'][0], 'seo_desc': m['seo'][1], 'focuskw': m['seo'][2]})
    json.dump(pg, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out = os.path.join(ROOT, 'pages-' + lang, f'page-{SLUG}.json')
    subprocess.run([sys.executable, '-I', os.path.join(HERE, 'i18n.py'), 'apply', lang, SRC, out], check=True)
    # the AboutPage structured data keeps the Slovak address: point it at the translated page
    txt = open(out, encoding='utf-8').read(); a = f'https://www.upvision.sk/{SLUG}/'; b = f'https://www.upvision.sk/{DIRS[lang]}/{m["slug"]}/'
    assert a in txt; open(out, 'w', encoding='utf-8').write(txt.replace(a, b))
    print(lang, 'added', added, 'skipped:', skipped)

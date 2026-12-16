"""Industry pages in the other languages: texts come from data/odvetvia-i18n/<lang>.json, the segment dictionary i18n/<lang>.json
gets the pairs it lacks, and tools/i18n.py writes pages-<lang>/page-<slug>.json.
Usage: python3 -I tools/build-odvetvia-i18n.py [lang ...]"""
import importlib.util, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, HERE)
def mod(name, file):
    sp = importlib.util.spec_from_file_location(name, os.path.join(HERE, file)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
bp = mod('build_pages', 'build-pages.py'); i18n = mod('upv_i18n', 'i18n.py')
i18n.SK = re.compile('[a-zA-ZáäčďéíĺľňóôŕšťúýžÁÄČĎÉÍĹĽŇÓÔŔŠŤÚÝŽа-яА-ЯіїєґІЇЄҐ]{2}')
DIRS = {'en': 'en', 'cs': 'cs', 'de': 'de', 'uk': 'ua'}
def iter_widgets(els):
    for e in els:
        if e.get('elType') == 'widget': yield e
        yield from iter_widgets(e.get('elements') or [])
def segs(doc):
    out = []
    def fn(t): out.append(t); return t
    i18n.walk(doc, fn); return out
for lang in sys.argv[1:] or list(DIRS):
    L = json.load(open(os.path.join(ROOT, 'data', 'odvetvia-i18n', lang + '.json'), encoding='utf-8'))
    dp = os.path.join(ROOT, 'i18n', lang + '.json'); d = json.load(open(dp, encoding='utf-8')); added = 0; same = []
    up = os.path.join(ROOT, 'i18n', lang + '-urls.json'); u = json.load(open(up, encoding='utf-8'))
    pp = os.path.join(ROOT, 'i18n', lang + '-pages.json'); pg = json.load(open(pp, encoding='utf-8'))
    for a, b in (L.get('urls') or {}).items(): u[a] = b
    for a, b in (L['common'].get('extra') or {}).items(): d[a] = b
    docs = {}
    for slug in bp.IND_PAGES:
        t = L['pages'][slug]; url = f"https://www.upvision.sk/{DIRS[lang]}/{t['slug']}/"
        sk = segs(bp.page_doc('UPVISION – ' + bp.IND_PAGES[slug]['title'], bp.industry_page(slug)))
        tdoc = bp.page_doc('UPVISION – ' + t['title'], bp.industry_page(slug, L, url)); tl = segs(tdoc)
        assert len(sk) == len(tl), (lang, slug, len(sk), len(tl))
        for a, b in zip(sk, tl):
            if a not in d:
                d[a] = b; added += 1
                if a == b: same.append(a)
        u['/' + slug] = '/' + t['slug'] + '/'
        pg = [x for x in pg if x['sk'] != '/' + slug]
        pg.append({'sk': '/' + slug, 'file': f'page-{slug}.json', lang: '/' + t['slug'] + '/', 'slug': t['slug'], 'title': t['title'], 'seo_title': t['seo'][0], 'seo_desc': t['seo'][1], 'focuskw': t['seo'][2]})
        docs[slug] = (tdoc, url)
    json.dump(d, open(dp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(u, open(up, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(pg, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for slug, (tdoc, url) in docs.items():
        out = os.path.join(ROOT, 'pages-' + lang, f'page-{slug}.json')
        subprocess.run([sys.executable, '-I', os.path.join(HERE, 'i18n.py'), 'apply', lang, os.path.join(ROOT, 'pages', f'page-{slug}.json'), out], check=True)
        # the Service structured data is taken from the translated build (url, audience and country are not dictionary segments)
        svc = lambda doc: next(w for w in iter_widgets(doc['content']) if '"BusinessAudience"' in w['settings'].get('html', ''))
        res = json.load(open(out, encoding='utf-8')); svc(res)['settings']['html'] = svc(tdoc)['settings']['html']
        json.dump(res, open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(lang, 'added', added, 'untranslated:', same)

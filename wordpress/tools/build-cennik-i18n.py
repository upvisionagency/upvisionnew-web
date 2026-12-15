"""Price list in the other languages: texts come from data/cennik-i18n/<lang>.json, the segment dictionary i18n/<lang>.json
gets the pairs it lacks, and tools/i18n.py writes pages-<lang>/page-cennik.json.
Usage: python3 -I tools/build-cennik-i18n.py [lang ...]"""
import importlib.util, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, HERE)
def mod(name, file):
    sp = importlib.util.spec_from_file_location(name, os.path.join(HERE, file)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
bp = mod('build_pages', 'build-pages.py'); i18n = mod('upv_i18n', 'i18n.py')
i18n.SK = re.compile('[a-zA-ZáäčďéíĺľňóôŕšťúýžÁÄČĎÉÍĹĽŇÓÔŔŠŤÚÝŽа-яА-ЯіїєґІЇЄҐ]{2}')  # also sees Cyrillic, so both versions split into the same segments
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
    L = json.load(open(os.path.join(ROOT, 'data', 'cennik-i18n', lang + '.json')))
    url = f"https://www.upvision.sk/{DIRS[lang]}/{L['slug']}/"
    dp = os.path.join(ROOT, 'i18n', lang + '.json'); d = json.load(open(dp)); added = 0
    groups = json.load(open(os.path.join(ROOT, 'data', 'cennik.json')))
    L['S'] = [d.get(a, a) if b == '=' else b for a, b in zip(bp.price_strings(groups), L['S'])]  # '=' = use the site's existing translation
    sk = segs(bp.page_doc('UPVISION – Cenník', bp.cennik())); tdoc = bp.page_doc(L['U']['doc'], bp.cennik(L, url)); tl = segs(tdoc)
    assert len(sk) == len(tl), (lang, len(sk), len(tl))
    for a, b in zip(sk, tl):
        if a not in d: d[a] = b; added += 1
    json.dump(d, open(dp, 'w'), ensure_ascii=False, indent=1)
    up = os.path.join(ROOT, 'i18n', lang + '-urls.json'); u = json.load(open(up)); u['/cennik'] = '/' + L['slug'] + '/'; json.dump(u, open(up, 'w'), ensure_ascii=False, indent=1)
    pp = os.path.join(ROOT, 'i18n', lang + '-pages.json'); pg = [x for x in json.load(open(pp)) if x['sk'] != '/cennik']
    pg.append({'sk': '/cennik', 'file': 'page-cennik.json', lang: '/' + L['slug'] + '/', 'slug': L['slug'], 'title': L['title'], 'seo_title': L['seo_title'], 'seo_desc': L['seo_desc'], 'focuskw': L['kw']})
    json.dump(pg, open(pp, 'w'), ensure_ascii=False, indent=1)
    out = os.path.join(ROOT, 'pages-' + lang, 'page-cennik.json')
    subprocess.run([sys.executable, '-I', os.path.join(HERE, 'i18n.py'), 'apply', lang, os.path.join(ROOT, 'pages', 'page-cennik.json'), out], check=True)
    # the price catalogue's structured data is taken from the translated build (i18n.py only translates FAQ-style JSON-LD)
    cat = lambda doc: next(w for w in iter_widgets(doc['content']) if '"OfferCatalog"' in w['settings'].get('html', ''))
    res = json.load(open(out, encoding='utf-8')); cat(res)['settings']['html'] = cat(tdoc)['settings']['html']
    json.dump(res, open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(lang, 'added', added, 'segments', len(sk))

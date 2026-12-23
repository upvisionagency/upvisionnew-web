"""ROAS and PNO calculator in the other languages: texts come from tools/calc_i18n.py, the segment dictionary i18n/<lang>.json gets
the pairs it lacks, tools/i18n.py translates the shared parts (breadcrumbs, FAQ frame, contact section) and the calculator widget and
its structured data are taken from the translated build. Writes pages-<lang>/page-kalkulacka-roas-pno.json.
Usage: python3 -I tools/build-calc-i18n.py [lang ...]"""
import copy, importlib.util, json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, HERE)
def mod(name, file):
    sp = importlib.util.spec_from_file_location(name, os.path.join(HERE, file)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
bp = mod('build_pages', 'build-pages.py'); i18n = mod('upv_i18n', 'i18n.py')
from calc_i18n import TR
i18n.SK = re.compile('[a-zA-ZáäčďéíĺľňóôŕšťúýžÁÄČĎÉÍĹĽŇÓÔŔŠŤÚÝŽа-яА-ЯіїєґІЇЄҐ]{2}')
DIRS = {'en': 'en', 'cs': 'cs', 'de': 'de', 'uk': 'ua'}
SLUG = 'kalkulacka-roas-pno'
def widgets(els):
    for e in els:
        if e.get('elType') == 'widget': yield e
        yield from widgets(e.get('elements') or [])
def own(doc):
    """The two widgets that are not translated by segments: the calculator and its WebApplication data."""
    ws = list(widgets(doc['content']))
    return (next(w for w in ws if 'upv-rp-w' in w['settings'].get('html', '')), next(w for w in ws if '"WebApplication"' in w['settings'].get('html', '')))
def blank(doc):
    d = copy.deepcopy(doc)
    for w in own(d): w['settings']['html'] = '<div></div>'
    return d
def segs(doc):
    out = []
    def fn(t): out.append(t); return t
    i18n.walk(doc, fn); return out
sk_doc = bp.page_doc('UPVISION – ' + bp.CALC_P['title'], bp.calc_roas_page())
for lang in sys.argv[1:] or list(DIRS):
    P, L = TR[lang]['P'], TR[lang]['L']; slug = TR[lang]['slug']
    assert set(L) == set(bp.CALC_SK), (lang, set(L) ^ set(bp.CALC_SK))
    assert set(P) == set(bp.CALC_P), (lang, set(P) ^ set(bp.CALC_P))
    url = f'https://www.upvision.sk/{DIRS[lang]}/{slug}/'
    dp = os.path.join(ROOT, 'i18n', lang + '.json'); d = json.load(open(dp, encoding='utf-8')); added = 0
    up = os.path.join(ROOT, 'i18n', lang + '-urls.json'); u = json.load(open(up, encoding='utf-8'))
    pp = os.path.join(ROOT, 'i18n', lang + '-pages.json'); pg = json.load(open(pp, encoding='utf-8'))
    tdoc = bp.page_doc('UPVISION – ' + P['title'], bp.calc_roas_page(P, L, url))
    a_, b_ = segs(blank(sk_doc)), segs(blank(tdoc))
    assert len(a_) == len(b_), (lang, len(a_), len(b_))
    for a, b in zip(a_, b_):
        if a not in d: d[a] = b; added += 1
    u['/' + SLUG] = '/' + slug + '/'
    pg = [x for x in pg if x['sk'] != '/' + SLUG]
    pg.append({'sk': '/' + SLUG, 'file': f'page-{SLUG}.json', lang: '/' + slug + '/', 'slug': slug, 'title': P['title'], 'seo_title': P['seo'][0], 'seo_desc': P['seo'][1], 'focuskw': P['seo'][2]})
    json.dump(d, open(dp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(u, open(up, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(pg, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out = os.path.join(ROOT, 'pages-' + lang, f'page-{SLUG}.json')
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8') as f: json.dump(blank(sk_doc), f, ensure_ascii=False)
    subprocess.run([sys.executable, '-I', os.path.join(HERE, 'i18n.py'), 'apply', lang, f.name, out], check=True); os.unlink(f.name)
    res = json.load(open(out, encoding='utf-8')); tr = i18n.url_fn(lang)
    for w, t in zip(own_blank := [x for x in widgets(res['content']) if x['settings'].get('html') == '<div></div>'], own(tdoc)):
        w['settings']['html'] = i18n.rewrite_urls(t['settings']['html'], tr)
    assert len(own_blank) == 2
    json.dump(res, open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(lang, 'added', added, url)

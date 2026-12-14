"""Translate generated Elementor JSON (pages, header, footer) with a segment dictionary.
A segment is the text between block-level tags; inline tags (a, b, strong, span, br, em) stay inside it.
  python3 -I tools/i18n.py extract <lang> <file>...   -> prints segments missing in i18n/<lang>.json
  python3 -I tools/i18n.py apply <lang> <in> <out>    -> writes the translated copy (fails on missing segments)
"""
import json, re, sys, os
from urllib.parse import quote_plus, unquote_plus
DICT = {}
HERE = os.path.dirname(os.path.abspath(__file__))
BLOCK = r'(?:p|li|h[1-6]|td|th|div|button|label|option|figcaption|dt|dd|section|ul|ol|table|thead|tbody|tr|form|select|textarea|figure|blockquote|header|footer|nav|address|dl|article|aside|main|details|summary|iframe|video|picture|source|img|input|svg|path|script|style|noscript)'
SPLIT = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<svg\b.*?</svg>|</?' + BLOCK + r'\b[^>]*>)', re.S | re.I)
ATTR = re.compile(r'\b(alt|aria-label|placeholder|title|data-label|data-thx-t|data-thx-d)="([^"]*)"')
SK = re.compile('[a-zA-ZáäčďéíĺľňóôŕšťúýžÁÄČĎÉÍĹĽŇÓÔŔŠŤÚÝŽ]{2}')
SKIPKEYS = {'url', 'id', '_id', 'library', 'custom_css', '_css_classes', 'css_classes', '_element_id', 'elType', 'widgetType',
            'html_tag', 'header_size', 'typography_font_family', 'link', 'background_video_link', 'video_type', 'hosted_url', 'shortcode'}
def norm(s): return re.sub(r'\s+', ' ', s).strip()
TOKENS = {'Poppins', 'Hero', 'SEO', 'AI', 'UX/UI', 'Google Ads', 'Meta Ads', 'Clutch', 'Google Partner'}
def is_text(t):
    if not SK.search(t) or re.match(r'^(https?:|/|#|mailto:|tel:|\{|var\(|rgba?\(|fa[srb]? fa-|eicon-)', t): return False
    if re.fullmatch(r'[a-z_\-]+( [a-z_\-]+)?', t): return False  # Elementor setting values: yes, px, center center
    return True
def segments(s):
    for part in SPLIT.split(s):
        if not part or SPLIT.fullmatch(part):
            for m in ATTR.finditer(part or ''):
                if is_text(m.group(2)): yield m.group(2)
            continue
        t = norm(part)
        if t and is_text(re.sub(r'<[^>]+>', '', t)): yield t
LDJSON = re.compile(r'(<script\b[^>]*application/ld\+json[^>]*>)(.*?)(</script>)', re.S | re.I)
def map_ld(o, fn):
    if isinstance(o, dict): return {k: (map_ld(v, fn) if k in ('name', 'text', 'description', 'mainEntity', 'acceptedAnswer', 'itemListElement') else v) for k, v in o.items()}
    if isinstance(o, list): return [map_ld(v, fn) for v in o]
    if isinstance(o, str) and is_text(o):
        t = norm(o)
        if t not in DICT:
            c = cover(t)
            if c is not None: return c
        return fn(t)
    return o
def cover(t):
    """Translate text that the page shows as several paragraphs but JSON-LD joins with spaces."""
    if t in DICT: return DICT[t]
    for m in re.finditer(r'(?<=[.!?:])\s+', t):
        head = t[:m.start()]
        if head in DICT:
            rest = cover(t[m.end():])
            if rest is not None: return DICT[head] + ' ' + rest
    return None
def map_script(part, fn):
    m = LDJSON.fullmatch(part)
    if m:
        try: return m.group(1) + json.dumps(map_ld(json.loads(m.group(2)), fn), ensure_ascii=False) + m.group(3)
        except ValueError: return part
    # JS string literals that are known UI phrases (e.g. aria-label toggles)
    return re.sub(r"'([^'\\]{2,60})'", lambda q: "'" + (fn(q.group(1)) if q.group(1) in KNOWN else q.group(1)) + "'", part)
KNOWN = set()
def map_string(s, fn):
    out = []
    for part in SPLIT.split(s):
        if not part: continue
        if re.match(r'<script\b', part, re.I):
            out.append(map_script(part, fn)); continue
        if SPLIT.fullmatch(part):
            out.append(ATTR.sub(lambda m: f'{m.group(1)}="{fn(m.group(2)) if is_text(m.group(2)) else m.group(2)}"', part)); continue
        t = norm(part)
        if t and is_text(re.sub(r'<[^>]+>', '', t)):
            lead = part[:len(part) - len(part.lstrip())]; trail = part[len(part.rstrip()):]
            out.append(lead + fn(t) + trail)
        else: out.append(ATTR.sub(lambda m: f'{m.group(1)}="{fn(m.group(2)) if is_text(m.group(2)) else m.group(2)}"', part))
    return ''.join(out)
SC_MISS = set()
def map_shortcode(v):
    def one(m):
        val = m.group(2)
        if val.startswith('/') and URLTR: return f'{m.group(1)}="{URLTR[0](val)}"'
        if is_text(val) and not val.startswith('http'):
            if val in DICT: return f'{m.group(1)}="{DICT[val]}"'
            SC_MISS.add(val)
        return m.group(0)
    return re.sub(r'\b([a-z_]+)="([^"]*)"', one, v)
URLTR = []
def walk(o, fn, key=''):
    if isinstance(o, dict): return {k: (map_shortcode(v) if k == 'shortcode' and isinstance(v, str) and DICT else v if k in SKIPKEYS or k.endswith('_typography') else walk(v, fn, k)) for k, v in o.items()}
    if isinstance(o, list): return [walk(v, fn, key) for v in o]
    if isinstance(o, str): return map_string(o, fn)
    return o
def load_urls(lang):
    p = os.path.join(HERE, '..', 'i18n', lang + '-urls.json')
    return json.load(open(p)) if os.path.exists(p) else {}
def url_fn(lang):
    m = {k.rstrip('/') or '/': v for k, v in load_urls(lang).items()}
    refs = load_urls(lang + '-refs') if False else {}
    rp = os.path.join(HERE, '..', 'i18n', lang + '-refs.json')
    refs = json.load(open(rp)) if os.path.exists(rp) else {}
    def tr(u):
        mm = re.match(r'^(/[^#?"]*)([#?].*)?$', u)
        if not mm: return u
        path, rest = mm.group(1), mm.group(2) or ''
        key = path.rstrip('/') or '/'
        r = re.match(r'^/referencia/([^/]+)$', key)
        if r and r.group(1) in refs: return '/' + {'uk': 'keis', 'de': 'referenz'}.get(lang, 'reference') + '/' + refs[r.group(1)] + '/' + rest
        rest = re.sub(r'([?&]odvetvie=)([^&#]+)', lambda q: q.group(1) + quote_plus(DICT.get(unquote_plus(q.group(2)), unquote_plus(q.group(2)))), rest)
        if key in m: return m[key] + rest
        return u
    return tr
def rewrite_urls(o, tr):
    if isinstance(o, dict):
        return {k: (tr(v) if k == 'url' and isinstance(v, str) and v.startswith('/') else rewrite_urls(v, tr)) for k, v in o.items()}
    if isinstance(o, list): return [rewrite_urls(v, tr) for v in o]
    if isinstance(o, str): return re.sub(r'href="(/[^"]*)"', lambda m: 'href="' + tr(m.group(1)) + '"', o)
    return o
def load(lang):
    p = os.path.join(HERE, '..', 'i18n', lang + '.json')
    return json.load(open(p)) if os.path.exists(p) else {}
if __name__ == '__main__':
    cmd, lang = sys.argv[1], sys.argv[2]
    d = load(lang)
    for k, v in list(d.items()):  # plain-text twins (FAQ JSON-LD repeats the visible question/answer without markup)
        m1, m2 = re.match(r'^<span>(.*?)</span><span class="upv-fq-i"', k), re.match(r'^<span>(.*?)</span><span class="upv-fq-i"', v)
        if m1 and m2: d.setdefault(norm(m1.group(1)), norm(m2.group(1)))
        ks, vs = norm(re.sub(r'<[^>]+>', '', k)), norm(re.sub(r'<[^>]+>', '', v))
        if ks != k and ks: d.setdefault(ks, vs)
    DICT.update(d); KNOWN.update(k for k in d if len(k) <= 60 and "'" not in k)
    if cmd == 'extract':
        miss = {}
        for f in sys.argv[3:]:
            def fn(t):
                if t not in d: miss[t] = miss.get(t, 0) + 1
                return t
            walk(json.load(open(f)), fn)
        json.dump(list(miss), sys.stdout, ensure_ascii=False, indent=0); print()
    elif cmd == 'apply':
        miss = []
        def fn(t):
            if t in d: return d[t]
            miss.append(t); return t
        URLTR.append(url_fn(lang))
        out = rewrite_urls(walk(json.load(open(sys.argv[3])), fn), url_fn(lang))
        if SC_MISS: print('shortcode text kept:', json.dumps(sorted(SC_MISS), ensure_ascii=False), file=sys.stderr)
        if miss: sys.exit('MISSING %d: %s' % (len(miss), json.dumps(miss[:5], ensure_ascii=False)))
        json.dump(out, open(sys.argv[4], 'w'), ensure_ascii=False, separators=(',', ':'))
        print('ok', sys.argv[4])

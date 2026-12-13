"""remap-hrefs.py <lang> <dict.json> <out.json>: rewrite Slovak root-relative hrefs inside translated values
to the language's paths (i18n/<lang>-urls.json, <lang>-refs.json, optional <lang>-articles.json sk_slug->slug)."""
import json, re, sys, os
lang, src, dst = sys.argv[1:4]
base = os.path.join(os.path.dirname(__file__), '..', 'i18n')
def load(n):
    p = os.path.join(base, f'{lang}-{n}.json')
    return json.load(open(p)) if os.path.exists(p) else {}
urls, refs, arts = load('urls'), load('refs'), load('articles')
refbase = {'en': 'reference', 'cs': 'reference', 'uk': 'keis', 'de': 'referenz'}[lang]
def path(h):
    m = re.match(r'^([^?#]*)(.*)$', h); p = '/' + m.group(1).strip('/'); rest = m.group(2)
    if p in urls: return urls[p].rstrip('/') + '/' + rest
    r = re.match(r'^/referencia/([^/]+)$', p)
    if r and r.group(1) in refs: return f'/{refbase}/{refs[r.group(1)]}/' + rest
    a = p[1:]
    if a in arts: return f'/{arts[a]}/' + rest
    return h
d = json.load(open(src)); n = 0
for k, v in d.items():
    nv = re.sub(r'href="(/[^"]*)"', lambda m: 'href="' + path(m.group(1)) + '"', v)
    if nv != v: n += 1; d[k] = nv
json.dump(d, open(dst, 'w'), ensure_ascii=False, indent=1)
print('remapped', n)

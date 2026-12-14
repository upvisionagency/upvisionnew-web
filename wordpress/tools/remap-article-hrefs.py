"""remap-article-hrefs.py <lang>: rewrite /en/... hrefs in i18n/articles-<lang>/*.json to that language's paths
(/<lang>/...). EN path -> SK path via en-urls / en-refs / EN article slugs, then SK -> <lang> via <lang>-urls,
<lang>-refs and the translated article slugs. Writes i18n/<lang>-articles.json (sk_slug -> slug) too."""
import json, re, sys, os, glob
lang = sys.argv[1]
base = os.path.join(os.path.dirname(__file__), '..', 'i18n')
J = lambda n: json.load(open(os.path.join(base, n)))
en_urls, en_refs = J('en-urls.json'), J('en-refs.json')
urls, refs = J(f'{lang}-urls.json'), J(f'{lang}-refs.json')
refbase = {'cs': 'reference', 'uk': 'keis', 'de': 'referenz'}[lang]
en_path2sk = {v.strip('/'): k for k, v in en_urls.items()}
en_ref2sk = {v: k for k, v in en_refs.items()}
en_art = {}
for f in glob.glob(os.path.join(base, 'articles', '*.json')):
    d = json.load(open(f)); en_art[d['slug']] = d['id']
files = sorted(glob.glob(os.path.join(base, f'articles-{lang}', '*.json')))
arts = {}; byid = {}
for f in files:
    d = json.load(open(f)); arts[d['sk_slug']] = d['slug']; byid[d['id']] = d['slug']
json.dump(arts, open(os.path.join(base, f'{lang}-articles.json'), 'w'), ensure_ascii=False, indent=1)
bad = []
def path(h):
    m = re.match(r'^/en(/[^?#]*)?(.*)$', h)
    if not m: return h
    p = (m.group(1) or '/').strip('/'); rest = m.group(2)
    if p == '': return f'/{lang}/' + rest
    if p in en_path2sk:
        sk = en_path2sk[p]
        return f'/{lang}' + urls.get(sk, sk.rstrip('/') + '/') + rest
    r = re.match(r'^reference/([^/]+)$', p)
    if r and r.group(1) in en_ref2sk and en_ref2sk[r.group(1)] in refs:
        return f'/{lang}/{refbase}/{refs[en_ref2sk[r.group(1)]]}/' + rest
    if p in en_art and en_art[p] in byid:
        return f'/{lang}/{byid[en_art[p]]}/' + rest
    bad.append(h); return h
n = 0
for f in files:
    d = json.load(open(f)); ch = False
    for i, s in enumerate(d['seg']):
        ns = re.sub(r'href="(/en(?:/[^"]*)?)"', lambda m: 'href="' + path(m.group(1)) + '"', s)
        if ns != s: d['seg'][i] = ns; ch = True
    if ch: n += 1; json.dump(d, open(f, 'w'), ensure_ascii=False, indent=0)
print('files changed', n, 'unmapped', len(bad)); print('\n'.join(sorted(set(bad))))

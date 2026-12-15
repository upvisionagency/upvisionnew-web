#!/usr/bin/env python3
"""Prevedie wordpress/articles-new/<lang>/*.md na Gutenberg bloky (articles-new/<lang>.json)."""
import json, re, sys, html, pathlib

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', s)
    return s

def blocks(body):
    out, lines, i = [], body.strip().split('\n'), 0
    while i < len(lines):
        l = lines[i]
        if not l.strip():
            i += 1; continue
        if l.startswith('### '):
            out.append('<!-- wp:heading {"level":3} -->\n<h3 class="wp-block-heading">%s</h3>\n<!-- /wp:heading -->' % inline(l[4:]))
        elif l.startswith('## '):
            out.append('<!-- wp:heading -->\n<h2 class="wp-block-heading">%s</h2>\n<!-- /wp:heading -->' % inline(l[3:]))
        elif l.startswith('- '):
            items = []
            while i < len(lines) and lines[i].startswith('- '):
                items.append('<!-- wp:list-item -->\n<li>%s</li>\n<!-- /wp:list-item -->' % inline(lines[i][2:])); i += 1
            out.append('<!-- wp:list -->\n<ul class="wp-block-list">%s</ul>\n<!-- /wp:list -->' % '\n\n'.join(items)); continue
        elif l.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')]); i += 1
            n = len(rows[0]); rows = [r + [''] * (n - len(r)) for r in rows]
            th = ''.join('<th>%s</th>' % inline(c) for c in rows[0])
            tb = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % inline(c) for c in r) for r in rows[1:])
            out.append('<!-- wp:table -->\n<figure class="wp-block-table"><table class="has-fixed-layout"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></figure>\n<!-- /wp:table -->' % (th, tb)); continue
        else:
            out.append('<!-- wp:paragraph -->\n<p>%s</p>\n<!-- /wp:paragraph -->' % inline(l))
        i += 1
    return '\n\n'.join(out)

lang = sys.argv[1] if len(sys.argv) > 1 else 'sk'
root = pathlib.Path(__file__).resolve().parent.parent / 'articles-new'
IDS = {'01': 13576, '02': 13577, '03': 13578, '04': 13579, '05': 13580, '06': 13581, '07': 13582, '08': 13583, '09': 13584, '10': 13585}
HL = {'en': 'en', 'cs': 'cs-CZ', 'de': 'de-AT', 'uk': 'uk'}
PREFIX = {'en': '/en/', 'cs': '/cs/', 'de': '/de/', 'uk': '/ua/'}

def head_of(f):
    return dict(l.split(': ', 1) for l in f.read_text(encoding='utf8').split('\n---\n', 1)[0].strip().split('\n'))

def remap(body):
    """Translations keep Slovak link paths in the source; map them to the language's own URLs."""
    if lang == 'sk': return body
    hl = json.loads((root / 'hreflang.json').read_text(encoding='utf8'))
    own = {'/' + head_of(f)['slug'] + '/': PREFIX[lang] + head_of(root / lang / f.name)['slug'] + '/' for f in (root / 'sk').glob('*.md')}
    def one(m):
        u = m.group(2)
        if not u.startswith('/'): return m.group(0)
        t = own.get(u) or hl.get(u, {}).get(HL[lang])
        if not t: raise SystemExit('no %s URL for %s' % (lang, u))
        return '[%s](%s)' % (m.group(1), t)
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', one, body)
res = []
for f in sorted((root / lang).glob('*.md')):
    head, body = f.read_text(encoding='utf8').split('\n---\n', 1)
    m = dict(l.split(': ', 1) for l in head.strip().split('\n'))
    body = remap(body)
    words = len(re.sub(r'[|#\-*]', ' ', body).split())
    res.append({'n': f.stem, 'source': IDS[f.stem], 'title': m['title'], 'slug': m['slug'], 'seotitle': m['seotitle'], 'desc': m['desc'],
                'kw': m['kw'], 'cats': [int(c) for c in m['cats'].split(',')], 'minutes': max(2, round(words / 200)),
                'excerpt': body.strip().split('\n')[0], 'content': blocks(body)})
    assert len(m['desc']) <= 158, (f.name, len(m['desc']))
(root / (lang + '.json')).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf8')
print(len(res), 'articles', [(r['n'], len(r['desc']), len(r['seotitle'])) for r in res])

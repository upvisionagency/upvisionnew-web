#!/usr/bin/env python3
"""articles-denne/<lang>/*.md -> articles-denne/<lang>.json (Gutenberg blocks). Same markdown subset as tools/build-new-articles.py
on branch claude/project-thread-t78dw2: front matter (title, slug, seotitle, desc, kw, cats), ##, ###, lists, tables, links, **bold**."""
import json, re, sys, html, pathlib
def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', s)
def blocks(body):
    out, lines, i = [], body.strip().split('\n'), 0
    while i < len(lines):
        l = lines[i]
        if not l.strip(): i += 1; continue
        if l.startswith('### '): out.append('<!-- wp:heading {"level":3} -->\n<h3 class="wp-block-heading">%s</h3>\n<!-- /wp:heading -->' % inline(l[4:]))
        elif l.startswith('## '): out.append('<!-- wp:heading -->\n<h2 class="wp-block-heading">%s</h2>\n<!-- /wp:heading -->' % inline(l[3:]))
        elif l.startswith('- '):
            items = []
            while i < len(lines) and lines[i].startswith('- '):
                items.append('<!-- wp:list-item -->\n<li>%s</li>\n<!-- /wp:list-item -->' % inline(lines[i][2:])); i += 1
            out.append('<!-- wp:list -->\n<ul class="wp-block-list">%s</ul>\n<!-- /wp:list -->' % '\n\n'.join(items)); continue
        elif l.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                rows.append([c.strip() for c in lines[i].strip()[1:].rstrip('|').split('|')]); i += 1
            n = len(rows[0]); rows = [r + [''] * (n - len(r)) for r in rows]
            th = ''.join('<th>%s</th>' % inline(c) for c in rows[0])
            tb = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % inline(c) for c in r) for r in rows[1:])
            out.append('<!-- wp:table -->\n<figure class="wp-block-table"><table class="has-fixed-layout"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></figure>\n<!-- /wp:table -->' % (th, tb)); continue
        else: out.append('<!-- wp:paragraph -->\n<p>%s</p>\n<!-- /wp:paragraph -->' % inline(l))
        i += 1
    return '\n\n'.join(out)
lang = sys.argv[1] if len(sys.argv) > 1 else 'sk'
root = pathlib.Path(__file__).resolve().parent; res = []
for f in sorted((root / lang).glob('*.md')):
    head, body = f.read_text(encoding='utf8').split('\n---\n', 1)
    m = dict(l.split(': ', 1) for l in head.strip().split('\n'))
    words = len(re.sub(r'[|#\-*]', ' ', body).split())
    assert len(m['desc']) <= 158, (f.name, len(m['desc']))
    res.append({'n': f.stem, 'title': m['title'], 'slug': m['slug'], 'seotitle': m['seotitle'], 'desc': m['desc'], 'kw': m['kw'], 'cats': [int(c) for c in m['cats'].split(',')],
                'minutes': max(2, round(words / 200)), 'excerpt': body.strip().split('\n')[0], 'content': blocks(body), 'words': words})
    print(f.name, words, 'words', len(m['desc']), 'desc', len(m['seotitle']), 'title')
(root / (lang + '.json')).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf8')

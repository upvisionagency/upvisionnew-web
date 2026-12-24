#!/usr/bin/env python3
"""Slow live check of published article URLs: python3 check.py URL [URL...]. Status, H1, FAQ schema, hreflang, og:image, internal links."""
import sys, re, time, html, subprocess
def get(u):
    for a in range(4):
        p = subprocess.run(['curl', '-s', '-L', '-w', '\n%{http_code}', u], capture_output=True, text=True, timeout=90); t, _, c = p.stdout.rpartition('\n')
        if c != '429': return int(c or 0), t
        time.sleep(25 * (a + 1))
    return 429, ''
seen = {}; bad = 0
for u in sys.argv[1:]:
    s, t = get(u); time.sleep(3); g = lambda p: (re.search(p, t, re.S) or [0, ''])[1]
    print(s, u, '| h1:', html.unescape(re.sub('<[^>]+>', '', g(r'<h1[^>]*>(.*?)</h1>'))).strip()[:45], '| Q:', t.count('"@type":"Question"'), '| hreflang:', t.count('hreflang="'), '| og:', g(r'og:image" content="([^"]+)').split('/')[-1], '| title:', html.unescape(g(r'<title>(.*?)</title>')))
    i = t.find('</h1>'); j = t.find('<footer', i)
    for l in sorted(set(re.findall(r'<a[^>]+href="([^"#]+)', t[i:j]))):
        full = l if l.startswith('http') else 'https://www.upvision.sk' + l
        if 'upvision.sk' not in full: continue
        if full not in seen: seen[full] = get(full)[0]; time.sleep(3)
        if seen[full] != 200: bad += 1; print('  BAD', seen[full], full)
print(len(seen), 'internal links checked,', bad, 'bad')

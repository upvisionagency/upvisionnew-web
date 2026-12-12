"""Exports references and videos from the Lovable source into import JSON for /wp-json/upv/v1/import."""
import json, re, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / 'src'
BASE = 'https://upvisionnew.lovable.app'

def ptr(folder, name):
    p = SRC / 'assets' / folder / f'{name}.asset.json'
    if not p.exists(): return ''
    u = json.loads(p.read_text())['url']
    return BASE + u if u.startswith('/') else u

def lit(s):
    s = re.sub(r'refMedia\("([^"]+)"\)', lambda m: json.dumps(ptr('refs', m.group(1))), s)
    s = re.sub(r'\bmedia\("([^"]+)"\)', lambda m: json.dumps(ptr('wf', m.group(1))), s)
    s = re.sub(r'([{,]\s*)([A-Za-z_]\w*):\s', r'\1"\2": ', s)
    return json.loads(s)

ts = (SRC / 'content/references.ts').read_text()
block = ts.split('const referenceDetails')[1].split('];')[0]
refs = [lit(line.strip().rstrip(',')) for line in block.splitlines() if line.strip().startswith('{ slug:')]
home = re.findall(r'"([a-z0-9-]+)"', ts.split('const homeReferenceSlugs = [')[1].split('];')[0])
out = []
for i, r in enumerate(refs):
    sp = SRC / 'content/reference-stories' / f"{r['slug']}.json"
    story = json.loads(sp.read_text()) if sp.exists() else {'stats': [], 'body': []}
    body = [dict(b, src=ptr('refs', b['src'])) if b.get('t') == 'image' and '/' not in b.get('src', '') else b for b in story['body']]
    meta = {'upv_client': r['client'], 'upv_service': r['category'], 'upv_tag': r['tag'], 'upv_stat': r.get('stat', ''), 'upv_stat_label': r.get('statLabel', ''),
            'upv_filters': r['filters'], 'upv_stats': story.get('stats', []), 'upv_logo': r.get('logo', ''),
            'upv_home': home.index(r['slug']) + 1 if r['slug'] in home else 0}
    if story.get('quote'): meta['upv_quote'] = story['quote']
    out.append({'slug': r['slug'], 'title': r['title'], 'excerpt': r['summary'], 'order': i + 1, 'areas': r['filters'], 'image': r['image'], 'body': body, 'meta': meta})
missing = [r['slug'] for r in out if not r['image']]
vids = []
for m in re.finditer(r'v\("([^"]+)", "([^"]+)", "([^"]+)", "([^"]+)", "([^"]+)"\)', ts):
    client, reach, imp, cover, video = m.groups()
    vids.append({'slug': video, 'title': client, 'order': len(vids) + 1, 'image': ptr('wf', cover), 'video': ptr('videos', video + '.mp4'), 'meta': {'upv_client': client, 'upv_reach': reach, 'upv_impressions': imp}})
d = ROOT / 'wordpress/data'
(d / 'references.json').write_text(json.dumps(out, ensure_ascii=False, indent=1))
(d / 'videos.json').write_text(json.dumps(vids, ensure_ascii=False, indent=1))
print(len(out), 'refs; missing images', missing, '|', len(vids), 'videos; no video', [v['slug'] for v in vids if not v['video']], 'no cover', [v['slug'] for v in vids if not v['image']])

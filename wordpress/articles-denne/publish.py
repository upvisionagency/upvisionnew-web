#!/usr/bin/env python3
"""Publish one daily article from the cloud over REST (env UPV_WP_USER / UPV_WP_APP_PASSWORD, never printed).
  python3 publish.py NN [--rewrite SK_POST_ID] [--covers DIR --cover-slug SLUG]
New article: creates the Slovak post; --rewrite: replaces an existing post in place (slugs of translations are kept, date moves to now).
Translations go through upv/v1/translate. Covers DIR holds clanok-<SLUG>-<lang>.webp from make-covers.cjs. Prints ids and links."""
import os, sys, json, base64, time, datetime, pathlib, argparse, urllib.request, urllib.error
B = 'https://www.upvision.sk/wp-json/'
A = 'Basic ' + base64.b64encode((os.environ['UPV_WP_USER'] + ':' + os.environ['UPV_WP_APP_PASSWORD']).encode()).decode()
def call(path, data=None, raw=None, headers=None):
    h = {'Authorization': A, 'User-Agent': 'curl/8.5.0'}; body = None
    if data is not None: body = json.dumps(data).encode(); h['Content-Type'] = 'application/json'
    if raw is not None: body = raw
    h.update(headers or {})
    for a in range(5):
        try:
            r = urllib.request.urlopen(urllib.request.Request(B + path, data=body, headers=h, method='POST' if body else 'GET'), timeout=180)
            time.sleep(1.5); return json.loads(r.read() or b'null')
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(20 * (a + 1)); continue
            raise SystemExit('%s %s %s' % (path, e.code, e.read().decode()[:400]))
    raise SystemExit('429 ' + path)
ap = argparse.ArgumentParser(); ap.add_argument('n'); ap.add_argument('--rewrite', type=int); ap.add_argument('--covers'); ap.add_argument('--cover-slug')
ar = ap.parse_args(); root = pathlib.Path(__file__).resolve().parent
art = {l: next(a for a in json.loads((root / (l + '.json')).read_text(encoding='utf8')) if a['n'] == ar.n) for l in ['sk', 'en', 'cs', 'de', 'uk']}
sk = art['sk']; meta = {'_yoast_wpseo_title': sk['seotitle'], '_yoast_wpseo_metadesc': sk['desc'], '_yoast_wpseo_focuskw': sk['kw'], 'upv_minutes': sk['minutes']}
body = {'title': sk['title'], 'excerpt': sk['excerpt'], 'content': sk['content'], 'categories': sk['cats'], 'author': 2, 'status': 'publish', 'meta': meta}
slugs = {}
if ar.rewrite:
    body['date_gmt'] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S')
    p = call('wp/v2/posts/%d?lang=sk' % ar.rewrite, body)
    for l in ['en', 'cs', 'de', 'uk']:
        x = next(t for t in call('upv/v1/translate?type=post&lang=' + l) if t['id'] == ar.rewrite)
        pk = next((k for k in x if k.endswith('_path')), None)
        if pk: slugs[l] = x[pk].strip('/').split('/')[-1]
else:
    assert not call('wp/v2/posts?slug=%s&status=any&lang=sk&_fields=id' % sk['slug']), 'slug exists'
    body['slug'] = sk['slug']; p = call('wp/v2/posts?lang=sk', body)
ids = {'sk': p['id']}; print('sk', p['id'], p['link'])
for l in ['en', 'cs', 'de', 'uk']:
    a = art[l]
    r = call('upv/v1/translate', {'source': p['id'], 'lang': l, 'title': a['title'], 'slug': slugs.get(l, a['slug']), 'excerpt': a['excerpt'], 'content': a['content'], 'status': 'publish',
                                  'seo': {'title': a['seotitle'], 'desc': a['desc'], 'focuskw': a['kw']}, 'meta': {'upv_minutes': a['minutes']}, 'terms': {'category': sk['cats']}})
    ids[l] = r['id']; print(l, r['id'], r.get('created'), r['link'])
if ar.covers:
    for l, pid in ids.items():
        name = 'clanok-%s-%s.webp' % (ar.cover_slug, l)
        m = call('wp/v2/media', raw=(pathlib.Path(ar.covers) / name).read_bytes(), headers={'Content-Type': 'image/webp', 'Content-Disposition': 'attachment; filename="%s"' % name})
        call('wp/v2/media/%d' % m['id'], {'alt_text': art[l]['title']})
        q = call('wp/v2/posts/%d?lang=%s' % (pid, l), {'featured_media': m['id'], 'author': 2, 'meta': {'_yoast_wpseo_opengraph-image': m['source_url'], '_yoast_wpseo_opengraph-image-id': str(m['id'])}})
        print(l, 'cover', m['id'], q['featured_media'], q['status'])
print(json.dumps(ids))

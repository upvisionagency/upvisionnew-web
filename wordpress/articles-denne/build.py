#!/usr/bin/env python3
"""articles-denne/<lang>/*.md -> articles-denne/<lang>.json (Gutenberg blocks). Same markdown subset as tools/build-new-articles.py
on branch claude/project-thread-t78dw2: front matter (title, slug, seotitle, desc, kw, cats), ##, ###, lists, tables, links, **bold**."""
import json, re, sys, html, pathlib
def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', s)
IDS = 'roas pno conversion conversion-rate lead cpa-cpl cpc cpm ctr ga4 ppc google-ads meta-ads performance-max remarketing lead-form landing-page ad-budget seo geo ai-overviews keyword organic-traffic backlink local-seo structured-data reach-impressions engagement-rate reels ugc'.split()
def blocks(body, ids=()):
    out, lines, i, k = [], body.strip().split('\n'), 0, 0
    while i < len(lines):
        l = lines[i]
        if not l.strip(): i += 1; continue
        if l.startswith('### ') and k < len(ids):
            out.append('<!-- wp:heading {"level":3,"anchor":"%s"} -->\n<h3 class="wp-block-heading" id="%s">%s</h3>\n<!-- /wp:heading -->' % (ids[k], ids[k], inline(l[4:]))); k += 1
        elif l.startswith('### '): out.append('<!-- wp:heading {"level":3} -->\n<h3 class="wp-block-heading">%s</h3>\n<!-- /wp:heading -->' % inline(l[4:]))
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
MAP = {
 'en': ('/en', {'/sluzby/weby-a-eshopy/':'/services/websites-and-eshops/','/kolko-stoji-webstranka/':'/how-much-does-a-website-cost/','/ako-modernizovat-firemny-web-aby-lepsie-fungoval-na-mobile-aj-vo-vyhladavani/':'/how-to-modernise-a-company-website-for-mobile-and-search/','/naborovy-marketing/':'/recruitment-marketing/','/sluzby/socialne-siete/':'/services/social-media/','/sluzby/branding/':'/services/branding/','/ako-funguje-employer-branding-na-linkedin/':'/employer-branding-on-linkedin/','/pno-a-roas/':'/roas-and-cost-to-revenue-ratio/','/google-ads-alebo-meta-ads/':'/google-ads-or-meta-ads/','/cennik/':'/pricing/','/kontakt/':'/contact/','/pre-marketingovych-riaditelov/':'/for-marketing-directors/','/sluzby/analytika/':'/services/analytics/','/sluzby/google-ads/':'/services/google-ads/','/sluzby/meta-ads/':'/services/meta-ads/','/sluzby/ppc-reklama/':'/services/ppc-advertising/','/sluzby/seo/':'/services/seo/','/sluzby/video-reklamy/':'/services/video-ads/','/referencia/ppc-reklamy-pre-x-bionic/':'/reference/ppc-advertising-for-x-bionic/','/ako-vybrat-marketingovu-agenturu/':'/how-to-choose-a-marketing-agency/','/slovnik-online-marketingu/':'/online-marketing-glossary/','/kolko-stoji-reklama-na-googli/':'/how-much-does-google-advertising-cost/','/kolko-stoji-reklama-na-facebooku-a-instagrame/':'/how-much-does-facebook-and-instagram-advertising-cost/','/kolko-stoji-seo/':'/how-much-does-seo-cost/','/co-je-seo-a-geo/':'/what-are-seo-and-geo/'}),
 'cs': ('/cs', {'/sluzby/weby-a-eshopy/':'/sluzby/weby-a-eshopy/','/kolko-stoji-webstranka/':'/kolik-stoji-webove-stranky/','/ako-modernizovat-firemny-web-aby-lepsie-fungoval-na-mobile-aj-vo-vyhladavani/':'/jak-modernizovat-firemni-web-aby-lepe-fungoval-na-mobilu-i-ve-vyhledavani/','/naborovy-marketing/':'/naborovy-marketing/','/sluzby/socialne-siete/':'/sluzby/socialni-site/','/sluzby/branding/':'/sluzby/branding/','/ako-funguje-employer-branding-na-linkedin/':'/jak-funguje-employer-branding-na-linkedinu/','/pno-a-roas/':'/pno-a-roas/','/google-ads-alebo-meta-ads/':'/google-ads-nebo-meta-ads/','/cennik/':'/cenik/','/kontakt/':'/kontakt/','/pre-marketingovych-riaditelov/':'/pro-marketingove-reditele/','/sluzby/analytika/':'/sluzby/analytika/','/sluzby/google-ads/':'/sluzby/google-ads/','/sluzby/meta-ads/':'/sluzby/meta-ads/','/sluzby/ppc-reklama/':'/sluzby/ppc-reklama/','/sluzby/seo/':'/sluzby/seo/','/sluzby/video-reklamy/':'/sluzby/video-reklamy/','/referencia/ppc-reklamy-pre-x-bionic/':'/reference/ppc-reklama-pro-x-bionic/','/ako-vybrat-marketingovu-agenturu/':'/jak-vybrat-marketingovou-agenturu/','/slovnik-online-marketingu/':'/slovnik-online-marketingu/','/kolko-stoji-reklama-na-googli/':'/kolik-stoji-reklama-na-googlu/','/kolko-stoji-reklama-na-facebooku-a-instagrame/':'/kolik-stoji-reklama-na-facebooku-a-instagramu/','/kolko-stoji-seo/':'/kolik-stoji-seo/','/co-je-seo-a-geo/':'/co-je-seo-a-geo/'}),
 'de': ('/de', {'/sluzby/weby-a-eshopy/':'/leistungen/websites-und-onlineshops/','/kolko-stoji-webstranka/':'/was-kostet-eine-website/','/ako-modernizovat-firemny-web-aby-lepsie-fungoval-na-mobile-aj-vo-vyhladavani/':'/firmenwebsite-modernisieren-mobil-und-suche/','/naborovy-marketing/':'/recruiting-marketing/','/sluzby/socialne-siete/':'/leistungen/social-media/','/sluzby/branding/':'/leistungen/branding/','/ako-funguje-employer-branding-na-linkedin/':'/employer-branding-auf-linkedin/','/pno-a-roas/':'/roas-und-kur/','/google-ads-alebo-meta-ads/':'/google-ads-oder-meta-ads/','/cennik/':'/preise/','/kontakt/':'/kontakt/','/pre-marketingovych-riaditelov/':'/fuer-marketingleiter/','/sluzby/analytika/':'/leistungen/analytics/','/sluzby/google-ads/':'/leistungen/google-ads/','/sluzby/meta-ads/':'/leistungen/meta-ads/','/sluzby/ppc-reklama/':'/leistungen/ppc-werbung/','/sluzby/seo/':'/leistungen/seo/','/sluzby/video-reklamy/':'/leistungen/videowerbung/','/referencia/ppc-reklamy-pre-x-bionic/':'/referenz/ppc-werbung-fuer-x-bionic/','/ako-vybrat-marketingovu-agenturu/':'/marketingagentur-auswaehlen/','/slovnik-online-marketingu/':'/online-marketing-glossar/','/kolko-stoji-reklama-na-googli/':'/was-kostet-google-werbung/','/kolko-stoji-reklama-na-facebooku-a-instagrame/':'/was-kostet-werbung-auf-facebook-und-instagram/','/kolko-stoji-seo/':'/was-kostet-seo/','/co-je-seo-a-geo/':'/was-sind-seo-und-geo/'}),
 'uk': ('/ua', {'/sluzby/weby-a-eshopy/':'/posluhy/saity-ta-internet-mahazyny/','/kolko-stoji-webstranka/':'/skilky-koshtuie-sait/','/ako-modernizovat-firemny-web-aby-lepsie-fungoval-na-mobile-aj-vo-vyhladavani/':'/iak-modernizuvaty-sait-kompanii-dlia-mobilnykh-i-poshuku/','/naborovy-marketing/':'/rekrutynhovyi-marketynh/','/sluzby/socialne-siete/':'/posluhy/sotsmerezhi/','/sluzby/branding/':'/posluhy/brendynh/','/ako-funguje-employer-branding-na-linkedin/':'/yak-pratsiuie-employer-branding-u-linkedin/','/pno-a-roas/':'/roas-i-drv/','/google-ads-alebo-meta-ads/':'/google-ads-chy-meta-ads/','/cennik/':'/tsiny/','/kontakt/':'/kontakty/','/pre-marketingovych-riaditelov/':'/dlia-marketynh-dyrektoriv/','/sluzby/analytika/':'/posluhy/analityka/','/sluzby/google-ads/':'/posluhy/google-ads/','/sluzby/meta-ads/':'/posluhy/meta-ads/','/sluzby/ppc-reklama/':'/posluhy/ppc-reklama/','/sluzby/seo/':'/posluhy/seo/','/sluzby/video-reklamy/':'/posluhy/videoreklama/','/referencia/ppc-reklamy-pre-x-bionic/':'/keis/ppc-reklama-dlia-x-bionic/','/ako-vybrat-marketingovu-agenturu/':'/yak-obraty-marketynhovu-ahentsiiu/','/slovnik-online-marketingu/':'/slovnyk-onlain-marketynhu/','/kolko-stoji-reklama-na-googli/':'/skilky-koshtuie-reklama-v-google/','/kolko-stoji-reklama-na-facebooku-a-instagrame/':'/skilky-koshtuie-reklama-u-facebook-ta-instagram/','/kolko-stoji-seo/':'/skilky-koshtuie-seo/','/co-je-seo-a-geo/':'/shcho-take-seo-i-geo/'}),
}
lang = sys.argv[1] if len(sys.argv) > 1 else 'sk'
def remap(body):
    if lang not in MAP: return body
    pre, mp = MAP[lang]
    return re.sub(r'\]\((/[^)#]*)(#[^)]*)?\)', lambda m: '](%s%s%s)' % (pre, mp[m.group(1)], m.group(2) or ''), body)
root = pathlib.Path(__file__).resolve().parent; res = []
for f in sorted((root / lang).glob('*.md')):
    head, body = f.read_text(encoding='utf8').split('\n---\n', 1)
    body = remap(body)
    m = dict(l.split(': ', 1) for l in head.strip().split('\n'))
    words = len(re.sub(r'[|#\-*]', ' ', body).split())
    assert len(m['desc']) <= 158, (f.name, len(m['desc']))
    res.append({'n': f.stem, 'title': m['title'], 'slug': m['slug'], 'seotitle': m['seotitle'], 'desc': m['desc'], 'kw': m['kw'], 'cats': [int(c) for c in m['cats'].split(',')],
                'minutes': max(2, round(words / 200)), 'excerpt': body.strip().split('\n')[0], 'content': ('<!-- wp:html -->\n<style>h3.wp-block-heading[id]{scroll-margin-top:112px}</style>\n<!-- /wp:html -->\n\n' if f.stem == '01' else '') + blocks(body, IDS if f.stem == '01' else ()), 'words': words})
    print(f.name, words, 'words', len(m['desc']), 'desc', len(m['seotitle']), 'title')
(root / (lang + '.json')).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf8')

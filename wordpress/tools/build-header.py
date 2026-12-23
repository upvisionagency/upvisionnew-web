"""Builds the UPVISION site header (HFE template) as Elementor JSON. Usage: python3 -I build-header.py OUT.json"""
import json, os, sys, random, html
HERE=os.path.dirname(os.path.abspath(__file__)); random.seed(11)
def uid(): return "%07x"%random.getrandbits(28)
D=json.load(open(os.path.join(HERE,"menu-data.json"))); I=json.load(open(os.path.join(HERE,"icons.json")))
CSS=open(os.path.join(HERE,"upv-header.css")).read(); JS=open(os.path.join(HERE,"upv-header.js")).read()
e=html.escape
def ic(n,cls=""): s=I[n]; return s.replace('class="lucide',f'class="{cls} lucide') if cls else s
SVC_ICONS={"google-ads":"Search","meta-ads":"Facebook","chatgpt-ads":"MessageSquareText","seo-audit":"ClipboardCheck","technicke-seo":"Wrench","obsahove-seo":"FileSearch","linkbuilding":"Link2","lokalne-seo":"MapPin","ai-vyhladavanie":"BrainCircuit","sprava-socialnych-sieti":"UsersRound","video-reklamy":"Clapperboard","foto-a-video":"Camera","copywriting":"PenLine","tvorba-webovych-stranok":"PanelsTopLeft","eshopy":"ShoppingCart","ux-ui-dizajn":"MousePointer2","vstupne-stranky":"PanelTop","integracie-a-api":"Plug","sprava-webu":"ShieldCheck","strategia-znacky":"Compass","logo-a-identita":"Fingerprint","graficky-dizajn":"Palette","reklamne-kampane":"Megaphone","pos-a-tlacoviny":"Printer","analyza-procesov":"Workflow","ai-asistenti":"Bot","automatizacia-marketingu":"Zap","ai-skolenia":"GraduationCap","ga4":"ChartNoAxesCombined","server-side-tracking":"Server","reporting":"FileChartColumn"}
SOL={"viac-predajov-z-eshopu":("ShoppingCart","Kampane podľa marží"),"viac-dopytov":("MessageSquare","Kampane s formulármi."),"prva-strana-na-googli":("Search","Pozície na Googli aj odporúčania v AI asistentoch."),"silna-znacka":("Megaphone","Kampane a video, ktoré dostanú značku k ľuďom."),"novy-web-alebo-eshop":("Globe","Dizajn, ktorý predáva"),"firma-s-ai":("Bot","Menej rutiny, viac času na to podstatné."),"kompletny-marketing-na-kluc":("Handshake","Jeden report mesačne.")}
ORDER={"weby-a-eshopy":["eshopy","ux-ui-dizajn","vstupne-stranky","integracie-a-api","sprava-webu","tvorba-webovych-stranok"],"branding":["strategia-znacky","graficky-dizajn","reklamne-kampane","pos-a-tlacoviny","logo-a-identita"],"ai-riesenia":["analyza-procesov","ai-skolenia","ai-asistenti","automatizacia-marketingu"],"analytika":["server-side-tracking","reporting","ga4"]}
WORDMARK=open(os.path.join(HERE,"..","..","src","components","site","UpvisionWordmark.tsx")).read().split('d="')[1].split('"')[0]
LOGO=f'<svg viewBox="0 0 184 57" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="UPVISION"><rect width="184" height="57" fill="#EC1B35"/><svg x="26.5" y="14" width="131" height="31" viewBox="27 13 131 31" overflow="visible"><path fill="#fff" d="{WORDMARK}"/></svg></svg>'
def card(href,icon,title,desc=None):
    return (f'<li><a class="upvh-card" href="{href}">{ic(icon)}<span class="upvh-card-t">{title}</span>'
            +(f'<span class="upvh-card-d">{e(desc)}</span>' if desc else "")+ic("ArrowUpRight","upvh-arr")+'</a></li>')
areas=[a for g in D["groups"] for a in g["areas"]]
left="".join(f'<div><p class="upvh-cat">{e(g["name"])}</p><ul>'+"".join(
    f'<li><a class="upvh-area" data-area="{a["slug"]}" href="/sluzby/{a["slug"]}"{" data-active" if a is areas[0] else ""}>{e(a["name"])}{ic("ArrowRight")}</a></li>' for a in g["areas"])+'</ul></div>' for g in D["groups"])
panes=""
for a in areas:
    items=a["items"]; o=ORDER.get(a["slug"])
    if o: items=sorted(items,key=lambda i:o.index(i["slug"]))
    more="Všetko o PPC reklame" if a["slug"]=="ppc-reklama" else f'Viac: {a["name"]}'
    panes+=(f'<div class="upvh-pane" data-area="{a["slug"]}"{" data-active" if a is areas[0] else ""}><p class="upvh-pane-t">{e(a["name"])}</p><p class="upvh-pane-s">{e(a["short"])}</p><ul class="upvh-grid">'
            +"".join(card(i["href"],SVC_ICONS.get(i["slug"],"Globe"),e(i["name"])+(' <span class="upvh-new">Nové</span>' if i["isNew"] else ""),i.get("desc")) for i in items)
            +f'</ul><a class="upvh-more" href="/sluzby/{a["slug"]}">{e(more)} {ic("ArrowRight")}</a></div>')
AI_STRIP=('<div class="upvh-ai"><span class="upvh-ai-t"><span class="upvh-new">AI</span>Umelá inteligencia v našich službách</span>'
          '<a href="/sluzby/ai-riesenia#ai-asistenti">AI asistenti a chatboty</a><a href="/sluzby/ai-riesenia#automatizacia-marketingu">Automatizácia marketingu</a>'
          '<a href="/sluzby/seo#ai-vyhladavanie">AI vyhľadávanie (GEO)</a><a href="/sluzby/chatgpt-ads">ChatGPT Ads</a><a href="/sluzby/ai-riesenia#ai-skolenia">AI školenia</a></div>')
svc=f'<div class="upvh-svc"><div class="upvh-svc-l">{left}</div><div>{panes}</div></div>'+AI_STRIP
sol=('<div class="upvh-sol"><div><p class="upvh-cat">Podľa cieľa</p><ul class="upvh-grid">'
     +"".join(card(f'/riesenia/{s["slug"]}',SOL.get(s["slug"],("Target",""))[0],e(s["want"]),SOL.get(s["slug"],("",""))[1]) for s in D["solutions"])
     +card('/spolupraca-pre-korporacie','UsersRound','Spolupráca pre korporácie','Celý marketing aj report pre centrálu.')
     +card('/skolenie-tvorba-webu','GraduationCap','Školenie: vlastný web','Postavte si web sami, s pomocou AI.')
     +'</ul></div><div><p class="upvh-cat">Podľa odvetvia</p><ul class="upvh-grid">'
     +"".join(card("/kontakt?odvetvie="+e(i["name"]).replace(" ","+"),"ind:"+i["name"],e(i["long"])) for i in D["industries"])
     +'</ul></div></div>')
CH=ic("ChevronDown").replace('stroke-width="1.5"','stroke-width="2"')
LANGS=[("SK","Slovenčina"),("CZ","Čeština"),("EN","English"),("DE","Deutsch"),("UA","Українська")]
lang=('<div class="upvh-lang"><button type="button" aria-haspopup="menu" aria-expanded="false" aria-label="Jazyk: SK">SK'+CH+'</button><div class="upvh-lm" role="menu">'
      +"".join(f'<a role="menuitem" href="#" data-lang="{c}"><span><b translate="no">{c}</b> <span>{n}</span></span>{ic("Check") if c=="SK" else ""}</a>' for c,n in LANGS)+'</div></div>')
c=D["contact"]
mob_s="".join(f'<div><p class="upvh-cat">{e(g["name"])}</p>'+"".join(f'<a href="/sluzby/{a["slug"]}">{e(a["name"])}</a>' for a in g["areas"])+'</div>' for g in D["groups"])
mob_r="".join(f'<li><a href="/riesenia/{s["slug"]}">{e(s["short"])}</a></li>' for s in D["solutions"])+'<li><a href="/spolupraca-pre-korporacie">Pre korporácie</a></li>'+'<li><a href="/skolenie-tvorba-webu">Školenie: vlastný web</a></li>'
mob=(f'<div class="upvh-mob"><div class="upvh-mob-in">'
     f'<button type="button" class="upvh-row" aria-expanded="false" aria-controls="upvh-acc-s">Služby {ic("ChevronDown")}</button><div class="upvh-acc" id="upvh-acc-s"><div class="upvh-acc-s">{mob_s}</div></div>'
     f'<a class="upvh-row" href="/referencie">Referencie</a>'
     f'<button type="button" class="upvh-row" aria-expanded="false" aria-controls="upvh-acc-r">Riešenia {ic("ChevronDown")}</button><div class="upvh-acc" id="upvh-acc-r"><ul class="upvh-acc-r">{mob_r}</ul></div>'
     f'<a class="upvh-row" href="/o-nas">O nás</a><a class="upvh-row" href="/tipy">Tipy</a>'
     f'<a class="upvh-btn" href="/kontakt">Bezplatný audit</a>'
     '<div class="upvh-lrow" role="group" aria-label="Jazyk">'+"".join(f'<button type="button" aria-pressed="{"true" if l=="SK" else "false"}" data-lang="{l}">{l}</button>' for l,_ in LANGS)+'</div>'
     f'<a class="upvh-phone" href="{c["phoneHref"]}">{e(c["phone"])}</a></div></div>')
burger_open=ic("Menu").replace('stroke-width="1.5"','stroke-width="2"'); burger_close=ic("X").replace('stroke-width="1.5"','stroke-width="2"')
HTML=(f'<style>{CSS}</style><div class="upvh" data-tone="dark"><div class="upvh-strip" aria-hidden="true"></div><div class="upvh-bar"><div class="upvh-in">'
      f'<a class="upvh-logo" href="/" aria-label="UPVISION – domov">{LOGO}</a>'
      f'<nav class="upvh-nav" aria-label="Hlavné menu">'
      f'<a class="upvh-ni upvh-gh" href="/sluzby" data-panel="sluzby" aria-expanded="false">Služby{CH}</a>'
      f'<a class="upvh-ni" href="/referencie" data-nopanel>Referencie</a>'
      f'<a class="upvh-ni upvh-gh" href="/riesenia" data-panel="riesenia" aria-expanded="false">Riešenia{CH}</a>'
      f'<a class="upvh-ni" href="/o-nas" data-nopanel>O nás</a>'
      f'<a class="upvh-ni" href="/tipy" data-nopanel>Tipy</a></nav>'
      f'<div class="upvh-right"><a class="upvh-btn" href="/kontakt" data-nopanel>Bezplatný audit</a>{lang}</div>'
      f'<button type="button" class="upvh-burger" aria-label="Otvoriť menu" aria-expanded="false" data-open=\'{burger_open}\' data-close=\'{burger_close}\'>{burger_open}</button>'
      f'</div>{mob}</div>'
      f'<div class="upvh-mega" data-mega="sluzby"><div class="upvh-mega-in">{svc}</div></div>'
      f'<div class="upvh-mega" data-mega="riesenia"><div class="upvh-mega-in">{sol}</div></div>'
      f'</div><script>{JS}</script>')
w={"id":uid(),"elType":"widget","widgetType":"html","isInner":True,"settings":{"html":HTML,"_title":"Hlavička UPVISION (menu, mega menu, mobilné menu)"},"elements":[]}
root={"id":uid(),"elType":"container","isInner":False,"settings":{"content_width":"full","padding":{"unit":"px","top":"0","right":"0","bottom":"0","left":"0","isLinked":True},"flex_gap":{"column":"0","row":"0","isLinked":True,"unit":"px","size":0},"_title":"Hlavička"},"elements":[w]}
json.dump({"version":"0.4","title":"UPVISION – Hlavička","type":"section","content":[root]},open(sys.argv[1],"w"),ensure_ascii=False,separators=(",",":"))
print("ok",os.path.getsize(sys.argv[1]))

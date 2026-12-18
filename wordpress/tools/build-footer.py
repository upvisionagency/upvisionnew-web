"""Builds the UPVISION site footer (HFE template) as Elementor JSON. Usage: python3 -I build-footer.py OUT.json"""
import json, os, sys, random, html
HERE=os.path.dirname(os.path.abspath(__file__)); random.seed(13)
def uid(): return "%07x"%random.getrandbits(28)
D=json.load(open(os.path.join(HERE,"menu-data.json"))); I=json.load(open(os.path.join(HERE,"icons.json")))
BASE="https://upvisionnew.lovable.app"; R=os.path.join(HERE,"..","..","src","assets")
def asset(p): return BASE+json.load(open(os.path.join(R,p+".asset.json")))["url"]
e=html.escape; c=D["contact"]
WORDMARK=open(os.path.join(HERE,"..","..","src","components","site","UpvisionWordmark.tsx")).read().split('d="')[1].split('"')[0]
CSS='''
.upvf,.upvf *{box-sizing:border-box}
.upvf{font-family:Poppins,sans-serif;-webkit-font-smoothing:antialiased;color:#FAFAFA}
.upvf a{color:inherit;text-decoration:none;transition:color .2s,opacity .2s}
.upvf p{margin:0}
.upvf-top{display:flex;flex-direction:column;gap:48px;padding:56px 0 24px}
.upvf-brand{display:flex;flex-direction:column}
.upvf-logo{display:inline-block;color:#FAFAFA;line-height:0}.upvf-logo:hover{opacity:.8}.upvf-logo svg{width:176px;height:auto}
.upvf-info{margin-top:24px;font-size:14px;line-height:1.625;color:#A4A4A4;display:flex;flex-direction:column;gap:16px}
.upvf-info b{font-weight:500;color:#FAFAFA}
.upvf-contact{margin-top:24px;display:flex;flex-direction:column;align-items:flex-start;gap:8px;font-size:14px;line-height:20px;font-style:normal}
.upvf-contact a{padding:4px 0}.upvf-contact a:first-child{font-weight:500;color:#FAFAFA}.upvf-contact a:first-child:hover{color:#A4A4A4}
.upvf-contact a:last-child{color:#A4A4A4;max-width:100%;overflow-wrap:break-word}.upvf-contact a:last-child:hover{color:#FAFAFA}
.upvf-soc{display:flex;gap:8px;padding-top:16px}
.upvf-soc a{display:flex;width:44px;height:44px;align-items:center;justify-content:center;color:#A4A4A4;transition:color .2s,background-color .2s}
.upvf-soc a:hover{color:#FAFAFA;background:#2E2E2E}
.upvf-cols{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:48px 32px;flex:1}
.upvf-h{font-size:15px;font-weight:600;line-height:1.5;color:#FAFAFA;margin-bottom:16px!important}
.upvf-cols ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:10px;font-size:14px;line-height:20px;color:#A4A4A4}
.upvf-cols a:hover,.upvf-bot a:hover,.upvf-bot button:hover{color:#FAFAFA}
.upvf-bot{display:flex;flex-direction:column;gap:16px;border-top:1px solid rgba(255,255,255,.11);padding:32px 0;font-size:12px;line-height:16px;color:#A4A4A4}
.upvf-bot div{display:flex;flex-wrap:wrap;gap:20px}
.upvf-bot button{font:inherit;color:inherit;background:none!important;border:0;padding:0;cursor:pointer;transition:color .2s}
.upvf-badges{opacity:1}.upvf-badges img{height:24px!important;width:auto!important;opacity:.8;filter:brightness(0) invert(1)}
.upvf-badges .upvf-sep{width:1px;height:20px;background:rgba(255,255,255,.11)}
.upvf-top-btn{position:fixed;right:20px;bottom:20px;z-index:40;width:44px;height:44px;display:flex;align-items:center;justify-content:center;background:#EC1B35!important;color:#fff!important;border:0;border-radius:0;padding:0;cursor:pointer;transition:background-color .2s}.upvf-top-btn[hidden]{display:none}.upvf-top-btn:hover{background:#D6182F!important}
@media(max-width:767px){.upvf-badges{justify-content:center!important;--justify-content:center!important}}
@media(min-width:640px){.upvf-top-btn{right:32px;bottom:32px}.upvf-cols{grid-template-columns:repeat(4,minmax(0,1fr))}.upvf-bot{flex-direction:row;align-items:center;justify-content:space-between}}
@media(min-width:1024px){.upvf-top{flex-direction:row;gap:64px}.upvf-brand{width:300px;flex-shrink:0}}
'''
areas=[a for g in D["groups"] for a in g["areas"]]
def col(t,items): return f'<div><p class="upvf-h">{t}</p><ul>'+"".join(f'<li><a href="{h}">{e(n)}</a></li>' for h,n in items)+'</ul></div>'
cols=(col("Služby",[(f'/sluzby/{a["slug"]}',a["name"]) for a in areas])
     +col("Riešenia",[(f'/riesenia/{s["slug"]}',s["short"]) for s in D["solutions"]])
     +col("Odvetvia",[("/kontakt?odvetvie="+e(i["name"]).replace(" ","+"),i["name"]) for i in D["industries"]])
     +col("Agentúra",[("/o-nas","O nás"),("/preco-upvision/","Prečo UPVISION"),("/pre-marketingovych-riaditelov","Pre marketingových riaditeľov"),("/spolupraca-pre-korporacie","Spolupráca pre korporácie"),("/skolenie-tvorba-webu","Školenie: vlastný web"),("/o-nas#tim","Tím"),("/referencie","Referencie"),("/reklamy","Portfólio video reklám"),("/o-nas#kariera","Kariéra"),("/tipy","Tipy"),("/tipy/caste-otazky","Časté otázky"),("/kontakt","Kontakt")]))
SOC=[(s["name"],s["href"]) for s in c["socials"] if s["name"] in ("Instagram","Facebook")]+[("LinkedIn","https://www.linkedin.com/in/majekjan/")]
ICON_KEY={"LinkedIn":"Linkedin"}
soc="".join(f'<a href="{h}" target="_blank" rel="noopener noreferrer" aria-label="{n}" title="{n}">{I[ICON_KEY.get(n,n)]}</a>' for n,h in SOC)
TOP=(f'<style>{CSS}</style><div class="upvf"><div class="upvf-top"><div class="upvf-brand">'
     f'<a class="upvf-logo" href="/" aria-label="UPVISION – úvodná stránka"><svg viewBox="27 13 131 31" fill="currentColor" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="{WORDMARK}"/></svg></a>'
     f'<div class="upvf-info"><p><b>{e(c["billing"][0])}</b><br>{e(c["billing"][1])}<br>{e(c["billing"][2])}</p><p>IČO: {c["ico"]}<br>DIČ: {c["dic"]}<br>IČ DPH: {c["icdph"]}</p><p><b>Kancelária</b><br>{e(", ".join(c["office"][1:]))}</p></div>'
     f'<address class="upvf-contact"><a href="{c["phoneHref"]}">{e(c["phone"])}</a><a href="mailto:{c["email"]}">{c["email"]}</a></address>'
     f'<div class="upvf-soc">{soc}</div></div><div class="upvf-cols">{cols}</div></div></div>')
BOT=('<div class="upvf"><div class="upvf-bot"><p>© <span class="upvf-year">2026</span> upvision.s.r.o. · Certifikovaný Google Partner · 4,8 na Clutch</p>'
     '<div><a href="/informacna-povinnost-gdpr">GDPR</a><a href="/cookies">Cookies</a><button type="button" class="upvf-cookie">Nastavenia cookies</button></div></div></div>'
     '<button type="button" class="upvf-top-btn" aria-label="Späť na začiatok" title="Späť na začiatok" hidden><svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12 7-7 7 7"/><path d="M12 19V5"/></svg></button>'
     '<script>(function(){var b=document.querySelector(".upvf-top-btn");if(!b)return;document.body.appendChild(b);function u(){b.hidden=!(scrollY>400)}u();addEventListener("scroll",u,{passive:true});b.addEventListener("click",function(){scrollTo({top:0,behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"instant":"smooth"})})})();</script>'
     '<script>document.querySelectorAll(".upvf-year").forEach(function(e){e.textContent=new Date().getFullYear()})</script>')
def px(v,u="px"): return {"unit":u,"size":v,"sizes":[]}
def box(t,r,b,l): return {"unit":"px","top":str(t),"right":str(r),"bottom":str(b),"left":str(l),"isLinked":False}
def W(t,s): return {"id":uid(),"elType":"widget","widgetType":t,"isInner":True,"settings":s,"elements":[]}
def IMGW(url,alt): return W("image",{"image":{"url":url,"id":"","alt":alt,"source":"library"},"image_size":"medium","_element_width":"auto","_flex_size":"none"})
badges={"id":uid(),"elType":"container","isInner":True,"elements":[
    IMGW(asset("wf/21a8b6e8364658e249407cd83bd0d521.png"),"Clutch"),
    W("html",{"html":'<span style="font:400 12px/16px Poppins,sans-serif;color:#A4A4A4">4,8 / 5</span>',"_element_width":"auto"}),
    W("html",{"html":'<span class="upvf-sep" style="display:block"></span>',"_element_width":"auto"}),
    IMGW(asset("wf/2c3392b955cc4615f73ad7c80c416b61.png"),"Google Partner")],
  "settings":{"content_width":"full","flex_direction":"row","flex_direction_tablet":"row","flex_direction_mobile":"row","flex_wrap":"wrap","flex_justify_content":"flex-end","flex_align_items":"center",
              "flex_gap":{"column":"16","row":"16","isLinked":True,"unit":"px","size":16},"padding":box(24,0,14,0),"css_classes":"upvf-badges","_title":"Odznaky Clutch a Google"}}
root={"id":uid(),"elType":"container","isInner":False,"elements":[W("html",{"html":TOP,"_title":"Pätička – údaje a odkazy"}),badges,W("html",{"html":BOT,"_title":"Pätička – spodný pás"})],
  "settings":{"content_width":"boxed","boxed_width":px(1216),"flex_direction":"column","flex_gap":{"column":"0","row":"0","isLinked":True,"unit":"px","size":0},
              "background_background":"classic","background_color":"#171717","padding":box(64,32,0,32),"padding_mobile":box(64,20,0,20),"html_tag":"footer","css_classes":"upv-tone-dark","_title":"Pätička"}}
json.dump({"version":"0.4","title":"UPVISION – Pätička","type":"section","content":[root]},open(sys.argv[1],"w"),ensure_ascii=False,separators=(",",":"))
print("ok",os.path.getsize(sys.argv[1]))

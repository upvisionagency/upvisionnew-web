"""Shared Elementor builders for the UPVISION pages (Lovable 1:1)."""

import json, os, random, sys
from urllib.parse import quote
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "..", "..", "src", "assets")
BASE = "https://upvisionnew.lovable.app"
random.seed(7)
def uid(): return "%07x" % random.getrandbits(28)
def asset(path):
    p = os.path.join(R, path + ".asset.json")
    if not os.path.exists(p): sys.exit("missing " + p)
    return BASE + json.load(open(p))["url"]

RED="#EC1B35"; RED_H="#D6182F"; DARK="#171717"; SOFT="#202020"; MUTED_D="#262626"
LIGHT="#F9F9F9"; WHITE="#FFFFFF"; MUTED_L="#F5F5F5"; PANEL_L="#FAFAFA"
FG_D="#FAFAFA"; FG_L="#161616"; MFG_D="#A4A4A4"; MFG_L="#5B5B5B"
BORDER_D="rgba(255,255,255,0.11)"; BORDER_L="#DEDEDE"; GLASS="rgba(38,38,38,0.75)"
FONT="Poppins"
def isdark(t): return t in ("dark","deep","soft")
def px(v,u="px"): return {"unit":u,"size":v,"sizes":[]}
def box(t,r=None,b=None,l=None,u="px"):
    r=t if r is None else r; b=t if b is None else b; l=r if l is None else l
    return {"unit":u,"top":str(t),"right":str(r),"bottom":str(b),"left":str(l),"isLinked":t==r==b==l}
def mt(v): return {"unit":"px","top":str(v),"right":"0","bottom":"0","left":"0","isLinked":False}
def mb(v): return {"unit":"px","top":"0","right":"0","bottom":str(v),"left":"0","isLinked":False}
def typo(prefix,size,weight="400",lh=None,m=None,t=None,lh_unit="em"):
    p=prefix+"typography_"
    d={p+"typography":"custom",p+"font_family":FONT,p+"font_size":px(size),p+"font_weight":str(weight)}
    if lh: d[p+"line_height"]=px(lh,lh_unit)
    if m: d[p+"font_size_mobile"]=px(m)
    if t: d[p+"font_size_tablet"]=px(t)
    return d
def el(et,s,kids=None,w=None):
    for k in ("_max_width","max_width"):
        if k in s:
            mw=s.pop(k)["size"]; ck="css_classes" if et=="container" else "_css_classes"
            s[ck]=(s.get(ck,"")+f" upv-mw-{mw}").strip()
    e={"id":uid(),"elType":et,"isInner":True,"settings":s,"elements":kids or []}
    if w: e["widgetType"]=w
    return e
def gap(v): return {"column":str(v),"row":str(v),"isLinked":True,"unit":"px","size":v}
def con(kids,d="column",g=0,bg=None,pad=None,pad_t=None,pad_m=None,w=None,w_t=None,w_m=None,cls="",align=None,justify=None,
        wrap=False,g_t=None,g_m=None,d_t=None,d_m=None,extra=None,boxed=False):
    s={"content_width":"boxed" if boxed else "full","flex_direction":d,"flex_gap":gap(g),"padding":pad or box(0)}
    if boxed: s["boxed_width"]=px(1216)
    if g_t is not None: s["flex_gap_tablet"]=gap(g_t)
    if g_m is not None: s["flex_gap_mobile"]=gap(g_m)
    if d_t: s["flex_direction_tablet"]=d_t
    if d_m: s["flex_direction_mobile"]=d_m
    elif d=="row" and not d_t: s["flex_direction_mobile"]="column"
    if bg: s.update({"background_background":"classic","background_color":bg})
    if pad_t: s["padding_tablet"]=pad_t
    if pad_m: s["padding_mobile"]=pad_m
    if w is not None: s["width"]=w if isinstance(w,dict) else px(w,"%")
    if w_t is not None: s["width_tablet"]=w_t if isinstance(w_t,dict) else px(w_t,"%")
    if w_m is not None: s["width_mobile"]=w_m if isinstance(w_m,dict) else px(w_m,"%")
    if align: s["flex_align_items"]=align
    if justify: s["flex_justify_content"]=justify
    if wrap: s["flex_wrap"]="wrap"
    if cls: s["css_classes"]=cls
    if extra: s.update(extra)
    fs=s.get("_flex_size")
    if fs=="grow" and w is None:
        s["width"]=px(1,"%"); s.setdefault("width_tablet",px(100,"%")); s.setdefault("width_mobile",px(100,"%"))
    if fs=="none" and w is None:
        s["css_classes"]=(s.get("css_classes","")+" upv-auto").strip()
    return el("container",s,kids)
def grid(kids,c,c_t=2,c_m=1,g=12,cls="",extra=None):
    s={"container_type":"grid","content_width":"full","padding":box(0),
       "grid_columns_grid":{"unit":"fr","size":c,"sizes":[]},"grid_columns_grid_tablet":{"unit":"fr","size":c_t,"sizes":[]},
       "grid_columns_grid_mobile":{"unit":"fr","size":c_m,"sizes":[]},"grid_rows_grid":{"unit":"fr","size":1,"sizes":[]},
       "grid_rows_grid_tablet":{"unit":"fr","size":1,"sizes":[]},"grid_rows_grid_mobile":{"unit":"fr","size":1,"sizes":[]},
       "grid_auto_flow":"row","grid_gaps":{"column":str(g),"row":str(g),"isLinked":True,"unit":"px"}}
    if cls: s["css_classes"]=cls
    if extra: s.update(extra)
    return el("container",s,kids)
def section(kids,tone,anchor=None,title=None,cls=""):
    bg={"dark":DARK,"deep":DARK,"soft":SOFT,"light":LIGHT,"surface":LIGHT,"white":WHITE}[tone]
    ex={"html_tag":"section"}
    if anchor: ex["_element_id"]=anchor
    if title: ex["_title"]=title
    tc={"deep":"dark","surface":"light"}.get(tone,tone)
    e=con(kids,bg=bg,pad=box(112,32),pad_m=box(80,20),boxed=True,cls=(cls+" upv-tone-"+tc).strip(),extra=ex); e["isInner"]=False; return e
def H(text,tag="h2",size=44,m=32,t=None,weight="500",lh=1.22,color=FG_L,cls="",extra=None,lh_unit="em"):
    s={"title":text,"header_size":tag,"title_color":color}; s.update(typo("",size,weight,lh,m,t,lh_unit))
    if cls: s["_css_classes"]=cls
    if extra: s.update(extra)
    return el("widget",s,w="heading")
def T(html,color=MFG_L,size=16,lh=1.625,m=None,t=None,weight="400",cls="",extra=None):
    s={"editor":html,"text_color":color}; s.update(typo("",size,weight,lh,m,t))
    if cls: s["_css_classes"]=cls
    if extra: s.update(extra)
    return el("widget",s,w="text-editor")
def eyebrow(label,extra=None):
    s={"title":label,"header_size":"p","title_color":WHITE,"_element_width":"auto","_flex_align_self":"flex-start",
       "_background_background":"classic","_background_color":RED,"_padding":box(5.6,10.5),"_margin":mb(24)}
    s.update(typo("",14,"600",1.35))
    if extra: s.update(extra)
    return el("widget",s,w="heading")
ARROW={"value":"fas fa-arrow-right","library":"fa-solid"}
def B(label,url,style="primary",tone="dark",lg=False,icon=True,cls="",ext=False,extra=None):
    s={"text":label,"link":{"url":url,"is_external":"on" if ext else "","nofollow":""},"border_radius":box(0),
       "text_padding":box(16,24) if lg else box(12,20),"_element_width":"auto","icon_align":"row-reverse","icon_indent":px(8)}
    s.update(typo("",16 if lg else 14,"600",1.25))
    if icon: s["selected_icon"]=ARROW
    fg=FG_D if isdark(tone) else FG_L
    if style=="primary":
        s.update({"background_color":RED,"button_text_color":WHITE,"button_background_hover_color":RED_H,"hover_color":WHITE,
                  "border_border":"solid","border_width":box(1),"border_color":RED})
    else:
        s.update({"background_color":"rgba(0,0,0,0)","button_text_color":fg,"border_border":"solid","border_width":box(1),
                  "border_color":BORDER_D if isdark(tone) else BORDER_L,"button_background_hover_color":"#2B2B2B" if isdark(tone) else MUTED_L,
                  "hover_color":fg,"button_hover_border_color":fg})
    c=("upv-lg " if lg else "")+cls
    if c.strip(): s["_css_classes"]=c.strip()
    if extra: s.update(extra)
    return el("widget",s,w="button")
def IMG(url,alt="",cls="",extra=None,link=None):
    s={"image":{"url":url,"id":"","alt":alt,"source":"library"},"image_size":"full","align":"left","width":px(100,"%")}
    if cls: s["_css_classes"]=cls
    if link: s.update({"link_to":"custom","link":{"url":link,"is_external":"","nofollow":""}})
    if extra: s.update(extra)
    return el("widget",s,w="image")
def IB(icon,title,desc,tone,ts=20,tw="600",stacked=False,link=None,isz=20,ds=14,cls="",extra=None,tm=None,dcol=None):
    fg=FG_D if isdark(tone) else FG_L; mf=MFG_D if isdark(tone) else MFG_L
    s={"selected_icon":{"value":icon,"library":"fa-solid"},"title_text":title,"description_text":desc,"position":"top",
       "text_align":"left","title_size":"h3","primary_color":RED,"icon_size":px(isz),"icon_space":px(20),
       "title_color":fg,"description_color":dcol or mf,"title_bottom_space":px(12)}
    if stacked: s.update({"view":"stacked","shape":"square","secondary_color":WHITE,"icon_padding":px(12)})
    s.update(typo("title_",ts,tw,1.3,tm)); s.update(typo("description_",ds,"400",1.625))
    if link: s["link"]={"url":link,"is_external":"","nofollow":""}
    if cls: s["_css_classes"]=cls
    if extra: s.update(extra)
    return el("widget",s,w="icon-box")
def header(eb,title,lead=None,action=None,tone="light",lead_size=18):
    fg=FG_D if isdark(tone) else FG_L; mf=MFG_D if isdark(tone) else MFG_L
    left=[eyebrow(eb),H(title,color=fg)]
    if lead: left.append(T(f"<p>{lead}</p>",color=mf,size=lead_size,extra={"_margin":mt(20),"_max_width":px(672)},cls="upv-lead"))
    kids=[con(left,w=None,cls="upv-sh",extra={"_flex_size":"grow"})]
    if action: kids.append(con([action],w=None,extra={"_flex_size":"none"}))
    return con(kids,d="row",d_t="column",d_m="column",justify="space-between",align="flex-end",g=24,
               extra={"flex_align_items_tablet":"flex-start","flex_align_items_mobile":"flex-start","margin":mb(64),"margin_mobile":mb(48)})
def glow_panel(kids,pad=box(32),pad_m=box(24),g=0,extra=None,cls=""):
    return con(kids,g=g,bg=GLASS,pad=pad,pad_m=pad_m,cls=("upv-glass upv-glow "+cls).strip(),extra=extra)

CSS=open(os.path.join(HERE,"upv.css")).read(); JS=open(os.path.join(HERE,"upv.js")).read()
assets_widget=el("widget",{"html":"<style>\n"+CSS+"\n</style>\n<script>\n"+JS+"\n</script>","_title":"UPVISION štýly a skripty (nemazať)",
                            "_css_classes":"upv-assets","_element_width":"initial","_element_custom_width":px(0),"_position":"absolute"},w="html")
CLUTCH="https://clutch.co/profile/upvision"
CLUTCH="https://clutch.co/profile/upvision"
# ---------- REFERENCES (expanding strips) ----------
refs=[("Deutsche Telekom","Web a integrácia","Komplexné online riešenie prepája vizuálne príťažlivý web s HR CRM systémom Datacruit – od štruktúry a dizajnu cez WordPress až po API integráciu.",None,None,"wf/reference_telekom_wide.webp","webova-platforma-s-integraciou-hr-systemu-pre-dtse"),
 ("Finanzpartner","Webstránka","Webová aplikácia ePodpis pre Finanzpartner zjednodušuje a digitalizuje celý proces uzatvárania zmlúv vo finančnom sprostredkovaní.",None,None,"refs/ref-4406858c99-wide.webp","webova-aplikacia-epodpis-pre-finanzpartner"),
 ("SLNCO","Získavanie dopytov","Prémiová fotovoltika si zaslúži prémiový marketing. Pre SLNCO sme vybudovali lead generation, ktorý hovorí jazykom regiónu. Doslova.","160+","leadov mesačne","refs/ref-slnco-wide-16x9.webp","generovanie-leadov-pre-slnco-sk"),
 ("Syngenta","Sociálne siete","Social media marketing pre popredného svetového producenta prípravkov na ochranu rastlín a osív. Syngenta potrebovala posilniť svoju online komunikáciu na českom a slovenskom trhu. Cieľom bolo zvýšiť povedomie o značke, zlepšiť interakciu so zákazníkmi a efektívne propagovať dôležité kampane prostredníctvom Facebook reklám a optimalizovaného obsahu.","6,5 mil.+","impresií ročne","refs/ref-c9ab6fbb03-wide.webp","sprava-socials-pre-svetoveho-producenta-pripravkov-na-ochranu-rastlin"),
 ("Schweppes","Kampaň a web","Sezónna TMA kampaň prepája nákup produktov Schweppes s letnou súťažou, hudobným zážitkom a gastro prevádzkami.",None,None,"wf/reference_schweppes_wide.webp","namiesali-sme-zazitok-pre-schweppes-behind-the-tma-campaign")]
def strip(r):
    client,cat,summ,stat,statl,img,slug=r
    copy=con([T(f"<p>{cat}</p>",color=MFG_D,size=12),
              H(client,tag="h3",size=30,m=24,weight="600",lh=1.2,color=FG_D,extra={"_margin":mt(8)}),
              T(f"<p>{summ}</p>",color=MFG_D,size=14,extra={"_margin":mt(16),"_max_width":px(576)}),
              con([B("Pozrieť referenciu",f"/referencia/{slug}/",style="outline",tone="dark")],extra={"margin":mt(20)})],
             w=None,extra={"_flex_size":"grow"})
    body=[copy]
    if stat:
        body.append(glow_panel([H(stat,tag="p",size=30,m=30,weight="600",lh=1,color=FG_D,cls="upv-count upv-num",extra={"_css_classes":"upv-count upv-num"}),
                                T(f"<p>{statl}</p>",color=MFG_D,size=14,extra={"_margin":mt(12)})],
                               pad=box(20),pad_m=box(20),extra={"background_color":MUTED_D,"width":px(208,"px"),"width_tablet":px(100,"%"),"width_mobile":px(100,"%"),"_flex_size":"none"},cls=""))
    detail=con([con(body,d="row",d_t="column",g=24,g_t=24,align="center",cls="upv-strip-body",extra={"flex_align_items_tablet":"flex-start"})],
               bg=DARK,pad=box(28),pad_m=box(24),cls="upv-strip-detail")
    return con([IMG(asset(img),f"Referencia {client}",cls="upv-strip-img"),
                H(client,tag="p",size=16,m=16,weight="500",lh=1.3,color=FG_D,cls="upv-strip-name"),
                detail],bg=DARK,cls="upv-strip")
def refs_section(title="Výsledky, ktoré vieme ukázať aj s menom klienta",lead="Každé číslo na tomto webe pochádza z kampane, ktorú sme sami nastavili a riadime. Žiadne priemery za celú agentúru.",cta="Všetky prípadové štúdie",items=None):
    return section([
    header("Referencie",title,lead,B(cta,"/referencie",style="outline",tone="dark"),tone="dark"),
    con([strip(r) for r in (items or refs)],cls="upv-showcase",g=8),
],"dark",title="Referencie",cls="upv-page")

# ---------- shared subpage components (mirror src/components/site) ----------
ICONS=json.load(open(os.path.join(HERE,"icons.json")))
ICONS["Clock"]='<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>'
ICONS["ChevronRight"]='<svg xmlns="http://www.w3.org/2000/svg" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg>'
def icon(name): return ICONS[name]
LOGOS=[("Deutsche Telekom","05"),("Finanzpartner reality","08"),("SLNCO","25"),("Syngenta","29"),("Schweppes","19"),
 ("Annemarie Börlind","01"),("Bauer","02"),("Henima","03"),("Komparz.tv","06"),("Digfin","07"),("Gepard","09"),("Grand Castle","10"),
 ("Hypotéka z mobilu","11"),("Devens","12"),("Lux Prešov","13"),("Poctivá limonáda","14"),("Markízy","15"),("Euro Sports","16"),
 ("Keylight Group","17"),("Akupiercing","18"),("Lugera","20"),("OKMONT Moravia","21"),("OKMONT","22"),("RE/MAX Vista","23"),
 ("Sentop","24"),("Solo Spirits","26"),("S.R-Weldingsteel","27"),("Storadis","28"),("Talent Solutions","30"),("Adonea","31"),
 ("WindowGlass","32"),("X-BIONIC","33"),("Žiža","34")]
def logo_gallery():
    return el("widget",{"wp_gallery":[{"id":"","url":asset(f"clients/client-supplied-{n}.png")} for _,n in LOGOS],
                     "thumbnail_size":"medium","gallery_columns":"10","gallery_link":"none","gallery_display_caption":"none",
                     "_css_classes":"upv-logos","_title":"Logá klientov (pás)"},w="image-gallery")
def logo_marquee():
    """LogoMarquee: dark band (hero-band) with the client logo loop."""
    e=con([con([logo_gallery()],boxed=True,pad=box(0,32),pad_m=box(0,20))],bg="#1E1E1E",cls="upv-tone-dark",pad=box(40,0),pad_m=box(40,0),extra={"_title":"Logá klientov"})
    e["isInner"]=False; return e
def crumbs_html(items):
    out=['<nav aria-label="Omrvinky" class="upv-crumbs"><a href="/">Domov</a>']
    for label,url in items:
        out.append(icon("ChevronRight")+(f'<a href="{url}">{label}</a>' if url else f'<span aria-current="page">{label}</span>'))
    return "".join(out)+"</nav>"
def display_title(lines,highlight=None,tag="h1",small=False):
    html="".join(f'<span class="upv-line">{l}</span>' for l in lines)
    if highlight: html+=f'<span class="upv-line upv-hl-line"><span class="upv-hl">{highlight}</span></span>'
    if small: return H(html,tag=tag,size=48,t=48,m=40,weight="600",lh=1.1,color=FG_D,cls="upv-dt")
    return H(html,tag=tag,size=72,t=60,m=40,weight="600",lh=1.1,color=FG_D,cls="upv-dt")
def page_hero(crumbs,lines,highlight=None,lead=None,actions=None,eyebrow_text=None,children=None,aside=None,title="Úvod",compact=False,aside_w=360,big=False):
    left=[]
    if eyebrow_text: left.append(eyebrow(eyebrow_text))
    left.append(display_title(lines,highlight,small=bool(aside) and not big))
    if lead: left.append(T(f"<p>{lead}</p>",color=MFG_D,size=18,extra={"_margin":mt(32),"_max_width":px(672)},cls="upv-lead"))
    if actions: left.append(con(actions,d="row",d_m="row",wrap=True,g=12,align="center",extra={"margin":mt(36),"flex_wrap_mobile":"wrap"}))
    body=con(left,w=None,extra={"_flex_size":"grow"})
    if aside: body=con([body,con(aside,w=None,extra={"width":px(aside_w,"px"),"width_tablet":px(100,"%"),"width_mobile":px(100,"%"),"_flex_size":"none"})],d="row",d_t="column",g=48,align="flex-end",extra={"flex_align_items_tablet":"stretch"})
    kids=[T(crumbs_html(crumbs),color=MFG_D,size=12,extra={"_margin":mb(24 if compact else 40)}),body]
    if children: kids.append(con(children,extra={"margin":mt(64)}))
    e=con(kids,bg=DARK,boxed=True,pad=box(24,32,40,32) if compact else box(40,32,96,32),pad_m=box(24,20,32,20) if compact else box(40,20,64,20),cls="upv-page upv-page-hero upv-tone-dark",extra={"html_tag":"section","_title":title})
    e["isInner"]=False; return e
def sheader(title,eb=None,lead=None,action=None,tone="light"):
    """SectionHeader: eyebrow is optional on subpages."""
    fg=FG_D if isdark(tone) else FG_L; mf=MFG_D if isdark(tone) else MFG_L
    left=([eyebrow(eb)] if eb else [])+[H(title,color=fg)]
    if lead: left.append(T(f"<p>{lead}</p>",color=mf,size=18,extra={"_margin":mt(20),"_max_width":px(672)},cls="upv-lead"))
    kids=[con(left,w=None,cls="upv-sh",extra={"_flex_size":"grow"})]
    if action: kids.append(con([action],w=None,extra={"_flex_size":"none"}))
    return con(kids,d="row",d_t="column",d_m="column",justify="space-between",align="flex-end",g=24,
               extra={"flex_align_items_tablet":"flex-start","flex_align_items_mobile":"flex-start","margin":mb(64),"margin_mobile":mb(48)})
def checklist(items,tone="dark",size=18,cls=""):
    fg=FG_D if isdark(tone) else FG_L
    lis="".join(f'<li>{icon("Check")}<span>{i}</span></li>' for i in items)
    return T(f'<ul class="upv-check">{lis}</ul>',color=fg,size=size,cls=("upv-mw-768 "+cls).strip())
def contact_row(ic,label,value,href,wrap=False):
    ext=' target="_blank" rel="noreferrer"' if href.startswith("http") else ""
    return f'<a class="upv-crow" href="{href}"{ext}><span class="upv-crow-ic">{icon(ic)}</span><span class="upv-crow-t"><span class="upv-crow-l">{label}</span><span class="upv-crow-v{" upv-wrap" if wrap else ""}">{value}</span></span></a>'
GOALS=["Viac predajov z e-shopu","Viac dopytov","Silnejšia značka","Nový web","Kompletný marketing na kľúč","Iné"]
def lead_form(variant="full",submit="Odoslať správu",form_type="contact",note=None):
    f=[f'<form class="upv-form" method="post" novalidate><input type="hidden" name="formType" value="{form_type}"><input type="text" name="fax" class="upv-hp" tabindex="-1" autocomplete="off" aria-hidden="true" aria-label="Toto pole nevypĺňajte">',
       ('<h2 class="upv-span upv-form-h">Čo vás na marketingu dnes najviac trápi?</h2>' if variant=="contact" else ""),
       '<label><span class="upv-lbl">Meno</span><input required name="name" autocomplete="name" type="text"></label>',
       '<label><span class="upv-lbl">E-mail</span><input required type="email" name="email" autocomplete="email"></label>',
       '<label><span class="upv-lbl">Telefón</span><input type="tel" name="phone" autocomplete="tel"></label>',
       f'<label><span class="upv-lbl">{"Adresa webu" if variant in ("audit","contact") else "Váš web"}</span><input name="web" type="text" placeholder="www.vasafirma.sk"></label>']
    if variant=="full": f.append('<label class="upv-span"><span class="upv-lbl">Odvetvie</span><input type="text" name="industry"></label>')
    if variant=="contact": f.append('<label class="upv-span"><span class="upv-lbl">Aký výsledok potrebujete?</span><select name="goal"><option value="">Vyberte</option>'+"".join(f"<option>{g}</option>" for g in GOALS)+'</select></label>')
    if variant!="short":
        lbl={"audit":"Čo vás na marketingu dnes najviac trápi? (nepovinné)","contact":"Správa (nepovinné)"}.get(variant,"Čo chcete dosiahnuť?")
        f.append(f'<label class="upv-span"><span class="upv-lbl">{lbl}</span><textarea name="message" rows="4"></textarea></label>')
    f.append('<label class="upv-consent upv-span"><input type="checkbox" required name="privacyConsent"><span><a href="/informacna-povinnost-gdpr" target="_blank">Súhlasím so spracovaním osobných údajov na účely odpovede na dopyt.</a></span></label>')
    f.append(f'<div class="upv-span" style="display:flex;flex-wrap:wrap;align-items:center;gap:16px"><button type="submit">{submit}</button><p class="upv-msg" role="status" style="margin:0"></p></div>')
    if note: f.append(f'<p class="upv-span upv-note">{note}</p>')
    f.append('</form>')
    return "".join(f)
CONTACT={"phone":"+421 918 995 516","phoneHref":"tel:+421918995516","email":"jan.majek@upvision.sk","office":"Hurbanova 40/2941, 905 01 Senica","maps":"https://maps.google.com/?q=Hurbanova+40,+905+01+Senica"}
def contact_section(title="Prediskutujme vaše ciele.",lead="Napíšte nám, čo chcete dosiahnuť. Do 24 hodín vám zavoláme a dohodneme si nezáväzné stretnutie.",anchor=None,submit=None,variant="full"):
    rows=contact_row("Phone","Zavolajte nám",CONTACT["phone"],CONTACT["phoneHref"])+contact_row("Mail","Napíšte e-mail",CONTACT["email"],"mailto:"+CONTACT["email"])+contact_row("MapPin","Kancelária",CONTACT["office"],CONTACT["maps"])
    left=con([eyebrow("Kontakt"),H(title,color=FG_L),T(f"<p>{lead}</p>",size=18,extra={"_margin":mt(20),"_max_width":px(448)}),
              T(f'<div class="upv-crows">{rows}</div>',cls="upv-crows-w",extra={"_margin":mt(40)})],w=None,cls="upv-contact-l",extra={"_flex_size":"grow"})
    right=con([T(f'<p class="upv-24">{icon("Clock")} Odpovedáme do 24 hodín</p>',size=14,extra={"_margin":mb(32)}),
               el("widget",{"html":lead_form(variant,submit or ("Odoslať" if variant=="short" else "Odoslať správu")),"_title":"Formulár (odosielanie doplníme)"},w="html")],
              bg="#FAFAFA",pad=box(40),pad_m=box(24),w=55,w_t=100,w_m=100,cls="upv-form-light",extra={"_flex_size":"none","align_self":"flex-start"})
    ex={"html_tag":"section","_title":"Kontakt"}
    if anchor: ex["_element_id"]=anchor
    e=con([con([left,right],d="row",d_t="column",g=64,g_t=48,g_m=48)],bg=WHITE,pad=box(112,32),pad_m=box(80,20),boxed=True,cls="upv-page upv-tone-white",extra=ex)
    e["isInner"]=False; return e
def fix_widths(els,parent_dir="column"):
    """A grow container gets width 1% so it can shrink inside a row; inside a column that would collapse it, so use 100%."""
    for e in els:
        st=e.get("settings",{})
        if e.get("elType")=="container":
            if parent_dir=="column" and st.get("width")==px(1,"%"): st["width"]=px(100,"%")
            fix_widths(e.get("elements",[]),"grid" if st.get("container_type")=="grid" else st.get("flex_direction","column"))
    return els
def page_doc(title,content):
    fix_widths(content)
    return {"version":"0.4","title":title,"type":"page",
            "page_settings":{"hide_title":"yes","background_background":"classic","background_color":LIGHT,"template":"elementor_header_footer"},"content":content}
import html as _html, re as _re
def legal_name(s):
    return _re.sub(r"(?i)\bupvision\.? ?s\.r\.o\.", "upvision.s.r.o.", s)
def _inline(t):
    t=_html.escape(legal_name(t),quote=False)
    return _re.sub(r"(https?://[^\s<]+)",r'<a href="\1" target="_blank" rel="noreferrer">\1</a>',t)
def blocks_html(blocks):
    out=[]
    for b in blocks:
        t=b["t"]
        if t=="p": out.append(f"<p>{legal_name(b['html']) if b.get('html') else _inline(b['text'])}</p>")
        elif t in("h2","h3"): out.append(f"<{t}>{_inline(b['text'])}</{t}>")
        elif t in("ul","ol"):
            hs=b.get("html") or []
            out.append(f"<{t}>"+"".join(f"<li>{legal_name(hs[i]) if i<len(hs) and hs[i] else _inline(x)}</li>" for i,x in enumerate(b["items"]))+f"</{t}>")
        elif t=="quote": out.append(f"<blockquote><p>{_inline(b['text'])}</p></blockquote>")
        elif t=="dl": out.append("".join(f"<p><strong>{_inline(i['term'])}</strong> {_inline(i['text'])}</p>" for i in b["items"]))
        elif t=="table":
            head=b.get("head") or []; rows=b["rows"]
            if not head and rows: head,rows=rows[0],rows[1:]
            out.append('<figure class="wp-block-table"><table><thead><tr>'+"".join(f'<th scope="col">{_inline(c)}</th>' for c in head)+"</tr></thead><tbody>"
                       +"".join("<tr>"+"".join(f"<td>{_inline(c)}</td>" for c in r)+"</tr>" for r in rows)+"</tbody></table></figure>")
        elif t=="image": out.append(f'<figure><img src="{b["src"]}" alt="{_html.escape(b.get("alt",""))}" loading="lazy"></figure>')
    return "".join(out)
def prose(blocks,cls=""):
    return T(f'<div class="upvt-prose {cls}">{blocks_html(blocks)}</div>',color=FG_L,size=18,extra={"_title":"Text"})
def legal_page(label,lines,blocks,lead=None,after=None):
    kids=[prose(blocks,"upv-legal")]
    if after: kids+=after
    body=con(kids,bg=LIGHT,boxed=True,pad=box(40,32,112,32),pad_m=box(24,20,80,20),cls="upv-page upv-tone-light",extra={"html_tag":"section","_title":"Text"})
    body["isInner"]=False
    return [page_hero([(label,None)],lines,lead=lead),body]

def process_steps(steps,cols=None,tone="light"):
    fg=FG_D if isdark(tone) else FG_L
    sc=[con([H(f"{i+1:02d}",tag="span",size=15,m=15,weight="500",lh=1,color=MFG_L,cls="upv-step-num"),
             H(t,tag="h3",size=18,m=18,weight="600",lh=1.556,color=fg,extra={"_margin":mt(20)})]+([T(f"<p>{d}</p>",size=14,extra={"_margin":mt(12)})] if d else []),cls="upv-step") for i,(t,d) in enumerate(steps)]
    n=cols or len(steps)
    return grid(sc,n,n,1,g=0,cls="upv-steps")
MAP_HTML=('<div style="display:flex;height:100%;flex-direction:column;align-items:center;justify-content:center;gap:16px;padding:0 24px;text-align:center;font-family:Poppins,sans-serif">'
    '<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#EC1B35" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/></svg>'
    '<p style="margin:0;font-weight:600;color:#161616">Hurbanova 40/2941, 905 01 Senica</p>'
    '<p style="margin:0;max-width:32rem;font-size:14px;line-height:1.6;color:#5B5B5B">Google mapa sa načíta až po kliknutí. Pri načítaní Google dostane vašu IP adresu a môže uložiť cookies.</p>'
    '<a href="#" class="upv-map-load" data-q="Hurbanova 40, 905 01 Senica" style="display:inline-flex;align-items:center;min-height:40px;padding:8px 16px;border:1px solid #DEDEDE;color:#161616;font-size:14px;font-weight:500;text-decoration:none">Zobraziť mapu</a></div>')
def map_box(h=420,hm=320):
    return con([el("widget",{"html":MAP_HTML,"_title":"Mapa (načíta sa po kliknutí)"},w="html")],cls="upv-map upv-tone-light",bg="rgba(245,245,245,0.5)",
               extra={"min_height":px(h),"min_height_tablet":px(h),"min_height_mobile":px(hm),"height":px(h),"_title":"Mapa"})
def icon_card(ic,title,text,bg=WHITE):
    return con([T(f'<span class="upv-ic44">{icon(ic) if ic in ICONS else ic}</span>',extra={"_margin":mb(24)}),
                H(title,tag="h3",size=20,m=20,weight="600",lh=1.375,cls="upv-min2"),T(f"<p>{text}</p>",size=14,extra={"_margin":mt(12)})],bg=bg,pad=box(28))
def trust_badges():
    clutch=glow_panel([
        IMG(asset("wf/21a8b6e8364658e249407cd83bd0d521.png"),"Clutch",extra={"width":px(128),"height":px(36),"object-fit":"contain","align":"left"}),
        con([H('<span class="upv-count-n">4,8</span><span style="font-size:14px;font-weight:400;color:#A4A4A4;margin-left:4px">/ 5</span> <span style="color:#EC1B35;font-size:13px;letter-spacing:1px;margin-left:6px">★★★★★</span>',
               tag="p",size=20,m=20,weight="600",lh=1,color=FG_D,cls="upv-count"),
             T("<p>8 recenzií</p>",color=MFG_D,size=14,extra={"_margin":mt(8)})])
    ],pad=box(24),pad_m=box(20),cls="upv-clutch",extra={"justify_content":"space-between","flex_justify_content":"space-between","min_height":px(144)})
    google=glow_panel([IMG(asset("partners/google-partner-dark.png"),"Google Partner",cls="upv-gp",extra={"align":"center","width":px(100,"%"),"height":px(128),"object-fit":"contain"})],
                      pad=box(16),pad_m=box(12),extra={"flex_justify_content":"center","flex_align_items":"center","min_height":px(144)})
    return grid([clutch,google],2,2,1)
def stats_row(stats,count=True):
    n=len(stats)
    cards=[glow_panel([H(v,tag="p",size=36 if n==4 else 48,t=48,m=36,weight="700",lh=1.1,color=FG_D,cls="upv-count upv-num" if count else "upv-num"),
                       T(f"<p>{l}</p>",color=MFG_D,size=14,lh=1.43,extra={"_margin":mt(8),"_max_width":px(288)})],pad=box(32),pad_m=box(24)) for v,l in stats]
    return grid(cards,n,2 if n==4 else n,1)
def cta_band(title,lead=None,cta="Bezplatný marketingový audit",url="/kontakt",aside=None):
    left=[H(title,color=WHITE)]
    if lead: left.append(T(f"<p>{lead}</p>",color="rgba(255,255,255,0.85)",size=18,extra={"_margin":mt(16)}))
    btn=B(cta,url,style="primary",extra={"background_color":WHITE,"button_text_color":FG_L,"border_color":WHITE,"button_background_hover_color":"#F5F5F5","hover_color":FG_L,"button_hover_border_color":"#F5F5F5"})
    right=[btn]+([T(f"<p>{aside}</p>",color="rgba(255,255,255,0.85)")] if aside else [])
    inner=con([con(left,w=None,cls="upv-mw-672",extra={"_flex_size":"grow"}),con(right,d="row",d_m="row",wrap=True,g=20,align="center",w=None,extra={"_flex_size":"none"})],
              d="row",d_t="column",g=32,justify="space-between",align="center",extra={"flex_align_items_tablet":"flex-start","flex_align_items_mobile":"flex-start"})
    e=con([inner],bg=RED,boxed=True,pad=box(80,32),pad_m=box(64,20),cls="upv-page upv-tone-red",extra={"html_tag":"section","_title":"Výzva (CTA)"})
    e["isInner"]=False; return e
CLUTCH_Q={"leads":("PPC kampaň bola veľmi úspešná. Počet dopytov stúpol o 400 %. Kvalita dopytov je tiež veľmi dobrá.","Barbora Kalčoková","Head of Marketing, Gepard Finance"),
 "demand":("UPVISION zvládol všetky úlohy bezchybne a vždy ochotne vyšiel v ústrety potrebám a požiadavkám klienta, vďaka čomu bola spolupráca bezproblémová. Rýchlo reagovali, riešili problémy a po celý čas poskytovali špičkovú podporu.","Adecco Croatia","Marketing &amp; Communications Specialist"),
 "promises":("Team ľudí v Upvision je zložený zo skutočných profesionálov vo svojom obore, čo dokazovali svojím proklientským prístupom počas celej realizácie nášho projektu a naviac máme promptný support aj po odovzdaní a spustení diela.","Mgr. Martina Gojdič","marketingová riaditeľka"),
 "design":("Zákazníkom sa dizajn veľmi páči a dostali sme veľa pozitívnych reakcií.","Lenka Macova","majiteľka, Pralinkovo s.r.o."),
 "tasks":("Všetky úlohy zvládli výborne, vždy pomôžu a problémy riešia rýchlo.",None,"Marketing & Communications Specialist, Adecco Croatia"),
 "communication":("V porovnaní s inými dodávateľmi, s ktorými sme pracovali, UPVISION vynikal v komunikácii.",None,"Konateľ, predajca strešných krytín")}
def quote_block(keys,summary=True):
    cards=[]
    for k in keys:
        q,n,r=CLUTCH_Q[k]
        cap=([H(n,tag="p",size=16,m=16,weight="600",lh=1.375,color=FG_D),T(f"<p>{r}</p>",color=MFG_D,size=14,extra={"_margin":mt(4)})] if n
             else [T(f"<p>{r}</p>",color=FG_D,size=14,weight="600")])
        cards.append(con([T(f"<p>„{q}“</p>",color=FG_D,size=18,weight="500",lh=1.625),
                          con(cap+[T("<p>Overená recenzia na Clutch</p>",color=MFG_D,size=12,extra={"_margin":mt(8)})],extra={"margin":mt(24)})],
                         bg=GLASS,pad=box(32),pad_m=box(24),extra={"flex_justify_content":"space-between"}))
    kids=[grid(cards,3,2,1)]
    if summary:
        kids.append(con([T("<p>Clutch 4,8 / 5 z 8 overených recenzií</p>",color=MFG_D,size=14),
             T(f'<p><a href="{CLUTCH}" target="_blank" rel="noopener">Všetky recenzie na Clutch <span style="color:#EC1B35">↗</span></a></p>',color=FG_D,size=14,cls="upv-ulink")],
            d="row",d_m="row",g=16,g_m=8,align="center",wrap=True,extra={"margin":mt(32)}))
    return section(kids,"soft",title="Recenzie",cls="upv-page")
def SC(code,title=None):
    return el("widget",{"shortcode":code,"_title":title or code},w="shortcode")
def newsletter_banner():
    form=('<form class="upv-form upv-nl" method="post" novalidate><input type="hidden" name="formType" value="newsletter"><input type="text" name="fax" class="upv-hp" tabindex="-1" autocomplete="off" aria-hidden="true" aria-label="Toto pole nevypĺňajte">'
          '<div class="upv-nl-row"><input required type="email" name="email" autocomplete="email" aria-label="E-mail" placeholder="E-mail"><button type="submit">Odoberať tipy</button></div>'
          '<label class="upv-consent"><input type="checkbox" required name="newsletterConsent"><span><a href="/informacna-povinnost-gdpr" target="_blank">Súhlasím so spracovaním e-mailu na zasielanie newslettera.</a></span></label>'
          '<p class="upv-msg" role="status" style="margin:0"></p></form>')
    card=con([H("Newsletter",tag="p",size=15,m=15,weight="600",lh=1.5,color=RED),H("Marketingové tipy, ktoré sa dajú hneď použiť",color=FG_D,cls="upv-mw-672",extra={"_margin":mt(12)}),
              T("<p>Raz za čas vám pošleme praktické tipy z Google Ads, Meta Ads, SEO a webov, ktoré overujeme na projektoch našich klientov. Žiadny spam, odhlásiť sa môžete jedným klikom.</p>",color=MFG_D,cls="upv-mw-672",extra={"_margin":mt(12)}),
              el("widget",{"html":form,"_title":"Newsletter formulár (odosielanie doplníme)","_margin":mt(28)},w="html")],bg=SOFT,pad=box(48),pad_m=box(32))
    e=con([card],bg=DARK,boxed=True,pad=box(80,32),pad_m=box(80,20),cls="upv-page upv-tone-dark",extra={"html_tag":"section","_title":"Newsletter"})
    e["isInner"]=False; return e

# ---------- shared sections ported from the homepage ----------
CONTENT=json.load(open(os.path.join(HERE,"..","data","content.json")))
SVC_FA={"ppc-reklama":"fas fa-bullseye","seo":"fas fa-search","socialne-siete":"fas fa-bullhorn","weby-a-eshopy":"fas fa-globe",
        "branding":"fas fa-palette","ai-riesenia":"fas fa-robot","analytika":"fas fa-chart-bar"}
def services_ecosystem(current=None,detailed=False):
    """ServicesEcosystem (tone light): groups with a 220px label column; `current` gets the red ring and "Ste tu"."""
    rows=[]
    for g in CONTENT["serviceGroups"]:
        cards=[]
        for a in g["areas"]:
            sel=a["slug"]==current
            ext={"icon_space":px(28),"title_bottom_space":px(16),"title_typography_line_height":px(1.375,"em")}
            kids=[IB(SVC_FA[a["slug"]],a["name"],"" if detailed else a["summary"],"light",isz=28,ts=20,extra=ext)]
            if detailed:
                kids+=[T(f"<p>{a['short']}</p>",color=FG_L,size=14),
                       T(f"<p>{a['proof']}</p>",color=RED,size=14,weight="500",extra={"_margin":mt(12)}),
                       T(f"<p>{a['summary']}</p>",size=14,cls="upv-mt-auto",extra={"_padding":box(24,0,0,0)})]
            if sel: kids.append(T("<p>Ste tu</p>",size=12,cls="upv-here"))
            ex={"min_height":px(230),"html_tag":"a","link":{"url":f"/sluzby/{a['slug']}/","is_external":"","nofollow":""}}
            cards.append(con(kids,bg=PANEL_L,pad=box(28),pad_m=box(24),cls="upv-hover upv-hover-l "+("upv-ring" if sel else "upv-arrow-card"),extra=ex))
        n=len(g["areas"])
        rows.append(con([con([H(g["name"],tag="h3",size=20,m=20,weight="500",lh=1.375)],w=px(220,"px"),w_t=100,w_m=100,pad=box(28,0,0,0),pad_t=box(0),pad_m=box(0),extra={"_flex_size":"none"}),
                         con([grid(cards,n,n,1)],w=None,extra={"_flex_size":"grow"})],
                        d="row",d_t="column",g=32,g_t=20,g_m=20))
    return con(rows,g=48,g_m=40)

SOLS=[("viac-predajov-z-eshopu","Viac predajov z e-shopu","Produktové kampane riadime podľa marží a návratnosti a napojíme ich na rýchly e-shop, ktorý návštevu premení na nákup.",["Google Shopping","Meta Ads","Rýchly e-shop","Objednávka"],"1 166 %","priemerný mesačný ROAS pre Annemarie Börlind","eshop"),
 ("viac-dopytov","Viac dopytov od zákazníkov","Kampane na Googli a sociálnych sieťach privedú ľudí na vstupnú stránku, ktorá z návštevy spraví dopyt. Každý dopyt zmeriame.",["Google Ads","Meta Ads","Vstupná stránka","Dopyt"],"190+","dopytov mesačne pre Markízy","dopyty"),
 ("prva-strana-na-googli","Prvá strana na Googli","Spojíme SEO, obsah a Google Ads, aby vás zákazníci našli platene aj organicky, a pripravíme web aj na odporúčania AI asistentov.",["SEO audit","Obsah","Linkbuilding","Top pozície"],"SEO","a správa korporátneho webu pre Syngentu","google"),
 ("silna-znacka","Silná a známa značka","Stratégia značky, identita a video kampane, vďaka ktorým si vás ľudia zapamätajú ešte predtým, než budú nakupovať.",["Stratégia","Identita","Video a Reels","Povedomie"],"1 136 834","celkový dosah 12 videí","znacka"),
 ("novy-web-alebo-eshop","Nový web alebo e-shop","Navrhneme a postavíme rýchly web alebo e-shop napojený na vaše systémy, pripravený na reklamu, SEO aj meranie od prvého dňa.",["UX/UI","Vývoj","Integrácie","Spustenie"],"53 295","reakcií kandidátov cez job portál LUGERA","web"),
 ("firma-s-ai","Firma s AI","Zmapujeme procesy, nasadíme AI asistentov a automatizácie a naučíme váš tím s nimi pracovať.",["Analýza procesov","AI asistenti","Automatizácia","Úspora času"],"AI","na bezplatnom audite ukážeme, kde AI ušetrí čas","ai"),
 ("kompletny-marketing-na-kluc","Kompletný marketing na kľúč","Prevezmeme stratégiu, výber kanálov, procesy medzi marketingom a obchodom, produkciu aj reklamy. Vy dostanete jeden report mesačne.",["Stratégia","Kanály","Procesy","Produkcia a reklama"],"1 dodávateľ",None,None)]
def solutions_explorer(eb="Riešenia",title='S čím vám pomôžeme? Vy poviete cieľ, <strong style="font-weight:700">my postavíme cestu.</strong>',
                       lead="Žiadne univerzálne balíčky. Každé riešenie skladáme podľa toho, čo má vašej firme priniesť.",show_all=True):
    tabs=[]; panes=[]
    icons=["fas fa-bullseye","fas fa-layer-group","fas fa-bolt","fas fa-check"]
    for slug,short,lead_,chain,stat,statl,photo in SOLS:
        tabs.append(con([H(short,tag="p",size=18,m=16,weight="500",lh=1.4,color=FG_L)],cls="upv-sol-tab",pad=box(20),
                        extra={"min_height":px(76),"min_height_mobile":px(80),"flex_justify_content":"center"}))
        chain_w=el("widget",{"icon_list":[{"text":c,"selected_icon":{"value":icons[0] if i==0 else icons[1] if i==1 else icons[3] if i==len(chain)-1 else icons[2],"library":"fa-solid"},"_id":uid()} for i,c in enumerate(chain)],
                             "view":"traditional","text_color":FG_D,"icon_size":px(18),"text_indent":px(0),**typo("icon_",14,"500",1.4),"_css_classes":"upv-chain","_margin":mt(36)},w="icon-list")
        if statl: label=T(f"<p>{statl}</p>",color=MFG_D,size=14,extra={"_margin":mt(12),"_max_width":px(384)})
        else: label=T('<figure style="margin:0"><blockquote style="margin:0;padding:0;border:0;font-style:normal">„Zaujali nás ich skúsenosti z mnohých oblastí a široký rozsah služieb.“</blockquote><figcaption style="margin-top:8px">Barbora Kalčoková, Head of Marketing, Gepard Finance<br><span style="font-size:12px">Overená recenzia na Clutch</span></figcaption></figure>',color=MFG_D,size=14,extra={"_margin":mt(12),"_max_width":px(384)})
        ex={"min_height":px(520),"_title":short,"flex_justify_content":"space-between"}
        if photo: ex.update({"background_background":"classic","background_color":DARK,"background_image":{"url":asset(f"solutions/solution-photo-{photo}.webp"),"id":"","source":"library"},
            "background_position":"center center","background_size":"cover","background_overlay_background":"gradient","background_overlay_color":"rgba(23,23,23,0.89)",
            "background_overlay_color_b":"rgba(23,23,23,0.53)","background_overlay_gradient_angle":px(90,"deg"),"background_overlay_opacity":px(1)})
        else: ex.update({"background_background":"classic","background_color":DARK})
        panes.append(con([
            con([H(short,tag="h3",size=36,m=30,weight="600",lh=1.2,color=FG_D,cls="upv-sol-pane-title",extra={"_max_width":px(448)}),
                 T(f"<p>{lead_}</p>",color=MFG_D,size=16,cls="upv-sol-pane-lead",extra={"_margin":mt(20),"_max_width":px(576)}),chain_w],pad=box(48),pad_t=box(40),pad_m=box(24)),
            glow_panel([H(stat,tag="p",size=60,m=44,weight="600",lh=1,color=FG_D,cls="upv-count upv-num"),label,
                        con([B("Celé riešenie",f"/riesenia/{slug}/",style="outline",tone="dark")],extra={"margin":mt(24)})],
                       pad=box(32,48),pad_m=box(24),extra={"margin":mt(0)})],cls="upv-sol-pane",extra=ex))
    left=[con(tabs,cls="upv-sol-tabs")]
    if show_all:
        left.append(B("Všetky riešenia","/riesenia",style="outline",tone="light",cls="upv-sol-all",
                    extra={"_element_width":"","border_border":"none","text_padding":box(26,20),"align":"justify",**typo("",18,"500",1.4,16),"button_hover_border_color":"rgba(0,0,0,0)"}))
    sol_left=con(left,bg=LIGHT,pad=box(32),pad_t=box(24),pad_m=box(16),w=45,w_t=100,w_m=100,cls="upv-sol-list",extra={"flex_justify_content":"space-between"})
    return section([
        con([eyebrow(eb),H(title),T(f"<p>{lead}</p>",size=16,extra={"_margin":mt(20),"_max_width":px(672)})],
            extra={"max_width":px(896),"margin":mb(48),"margin_mobile":mb(40)}),
        con([sol_left,con(panes,w=None,cls="upv-sol-panes",extra={"_flex_size":"grow"})],d="row",d_t="column",cls="upv-sol",g=0)
    ],"white",title="Riešenia",cls="upv-page")

INDS=[("fotovoltika","fas fa-sun","Fotovoltika","Kampane cielené na ľudí, ktorí naozaj plánujú inštaláciu, a meranie, ktoré ukáže, čo prináša zákazky."),
 ("pergoly","fas fa-tree","Zimné záhrady a pergoly","Kampane pripravíme vopred a rozpočet presúvame podľa sezóny, aby ste boli vidieť práve vtedy, keď ľudia vyberajú."),
 ("eshopy","fas fa-shopping-cart","E-shopy","Produktové kampane riadime podľa marží a návratnosti a e-shop upravíme tak, aby lepšie predával."),
 ("salony","fas fa-magic","Salóny a kliniky","Lokálne kampane na Googli a Instagrame a profil, vďaka ktorému si vás ľudia z okolia vyberú."),
 ("b2b","fas fa-industry","Výrobné a B2B firmy","Oslovíme ľudí, ktorí o nákupe rozhodujú, a postupne v nich budujeme dôveru až po dopyt."),
 ("nabor","fas fa-user-plus","Nábor zamestnancov","Kariérny web a náborové kampane na sociálnych sieťach, ktoré oslovia aj ľudí, čo prácu aktívne nehľadajú.")]
IND_LONG={i["name"]:i["long"] for i in CONTENT["industries"]}
def industries_grid(compact=False):
    cards=[con([IB(ic,IND_LONG[name] if compact else name,desc,"dark",stacked=True,isz=20,ds=14,dcol="rgba(250,250,250,0.85)",extra={"icon_space":px(24)}),
                T('<p><span>Chcem návrh pre toto odvetvie</span> <span style="color:#EC1B35">↗</span></p>',color=FG_D,size=14,weight="600",cls="upv-ind-cta",extra={"_margin":mt(28)})],
               pad=box(28),cls="upv-ind",extra={"html_tag":"a","link":{"url":f"/kontakt?odvetvie={quote(name)}","is_external":"","nofollow":""},
               "min_height":px(320),"flex_justify_content":"space-between","background_background":"classic","background_color":DARK,
               "background_image":{"url":asset(f"industries/industry-{f}.webp"),"id":"","source":"library"},"background_position":"center center","background_size":"cover",
               "background_overlay_background":"gradient","background_overlay_color":"rgba(23,23,23,0.78)","background_overlay_color_b":"rgba(23,23,23,0.12)",
               "background_overlay_gradient_angle":px(0,"deg"),"background_overlay_opacity":px(1)}) for f,ic,name,desc in INDS]
    return grid(cards,3,2,1)

# ---------- service / solution page blocks ----------
def obtn(label,href,arrow=True):
    return f'<a class="upv-obtn" href="{href}">{label}{icon("ArrowRight") if arrow else ""}</a>'
def faq_list(items,open_=0):
    pm=f'<span class="upv-fq-i" aria-hidden="true"><span class="upv-plus">{icon("Plus")}</span><span class="upv-minus">{icon("Minus")}</span></span>'
    h='<div class="upv-faqs">'
    for i,f in enumerate(items):
        o=i==open_
        h+=(f'<div class="upv-fq"{" data-open" if o else ""}><button type="button" class="upv-fq-b" aria-expanded="{"true" if o else "false"}"><span>{f["q"]}</span>{pm}</button>'
            f'<div class="upv-fq-a"><div>'+"".join(f"<p>{p}</p>" for p in f["a"])+'</div></div></div>')
    return h+'</div>'
def faq_schema(items):
    """FAQPage structured data for the questions shown on the page."""
    import re as _re
    plain=lambda t:_re.sub(r"<[^>]+>","",t)
    data={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":plain(f["q"]),"acceptedAnswer":{"@type":"Answer","text":" ".join(plain(p) for p in f["a"])}} for f in items]}
    js=json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("</","<\\/")
    return el("widget",{"html":f'<script type="application/ld+json">{js}</script>',"_title":"Štruktúrované dáta FAQ (pre Google a AI)"},w="html")
def faq_section(title,items,eb="Časté otázky"):
    hd=sheader(title,eb); hd["settings"]["margin"]=mb(40); hd["settings"]["margin_mobile"]=mb(40)
    left=con([hd,con([B("Všetky otázky","/tipy/caste-otazky",style="outline",tone="light")],d="row",d_m="row")],w=px(360,"px"),w_t=100,w_m=100,extra={"_flex_size":"none"})
    right=con([T(faq_list(items),extra={"_title":"Otázky (accordion)"}),faq_schema(items)],w=None,extra={"_flex_size":"grow"})
    return section([con([left,right],d="row",d_t="column",g=48)],"light",title="Časté otázky",cls="upv-page")
def hero_proof(p):
    lab=p["l"]
    if p.get("ref"): lab=f'<a href="/referencia/{p["ref"]}/">{lab}</a>'
    elif p.get("href"): lab=f'<a href="{p["href"]}" target="_blank" rel="noopener">{lab}</a>'
    kids=[]
    if p.get("v"):
        kids.append(H(p["v"],tag="p",size=48,t=48,m=36,weight="700",lh=1,color=FG_D,cls="upv-count upv-num"))
        kids.append(T(f"<p>{lab}</p>",color=MFG_D,size=14,cls="upv-hproof",extra={"_margin":mt(8)}))
    else:
        kids.append(T(f"<p>{lab}</p>",color=FG_D,size=20,weight="600",lh=1.375,cls="upv-hproof"))
    return glow_panel(kids,pad=box(32),pad_m=box(24),extra={"max_width":px(576)})
def area_items(area,sections):
    n=len(area["items"])
    lis=""
    for i,it in enumerate(area["items"]):
        sec=sections.get(it["slug"]) or {}
        new=' <span class="upv-new">Nové</span>' if it.get("isNew") else ""
        lis+=f'<li id="{it["slug"]}" class="upv-ai"><span class="upv-ai-n" aria-hidden="true">{i+1:02d}</span><h3><span>{it["name"]}</span>{new}</h3>'
        if sec.get("text"): lis+=f'<p>{sec["text"]}</p>'
        if sec.get("links"): lis+='<p class="upv-ai-links">'+"".join(obtn(l["label"],l["to"]) for l in sec["links"])+'</p>'
        lis+='</li>'
    return T(f'<ul class="upv-ais{" upv-ais-4" if n==4 else ""}">{lis}</ul>',extra={"_title":"Služby v oblasti"})
def proof_cards(proofs,bg=None):
    lis=""
    for p in proofs:
        body=f'<span class="upv-proof-top"><span class="upv-proof-c" translate="no">{p["client"]}</span>{icon("ArrowUpRight")}</span>'
        if p.get("text"): body+=f'<h3>{p["text"]}</h3>'
        if p.get("figures"): body+='<dl>'+"".join(f'<div><dt>{f["l"]}</dt><dd>{f["v"]}</dd></div>' for f in p["figures"])+'</dl>'
        if p.get("note"): body+=f'<span class="upv-proof-note">{p["note"]}</span>'
        st=f' style="background:{bg}"' if bg else ""
        if p.get("ref"): lis+=f'<li><a class="upv-proof" href="/referencia/{p["ref"]}/"{st}>{body}</a></li>'
        elif p.get("href"): lis+=f'<li><a class="upv-proof" href="{p["href"]}" target="_blank" rel="noopener"{st}>{body}</a></li>'
        else: lis+=f'<li><div class="upv-proof"{st}>{body}</div></li>'
    return T(f'<ul class="upv-proofs{" upv-proofs-4" if len(proofs)==4 else ""}">{lis}</ul>',extra={"_title":"Výsledky klientov"})
def svc_href(slug):
    """serviceLink: areas and dedicated pages have their own URL, other sub-services are anchors on their area page."""
    for g in CONTENT["serviceGroups"]:
        for a in g["areas"]:
            if a["slug"]==slug: return f"/sluzby/{slug}/"
            for it in a["items"]:
                if it["slug"]==slug:
                    return f"/sluzby/{slug}/" if slug in OWN_PAGES else f"/sluzby/{a['slug']}/#{slug}"
    return f"/sluzby/{slug}/"
OWN_PAGES={"google-ads","meta-ads","chatgpt-ads","video-reklamy","ppc-reklama"}
def related_cards(title,items):
    cards="".join(f'<a href="{svc_href(i["slug"])}"><span class="upv-rel-t"><span>{i["name"]}</span>{icon("ArrowUpRight")}</span><span class="upv-rel-d">{i["desc"]}</span></a>' for i in items)
    return section([sheader(title,"Prepojené služby"),T(f'<div class="upv-rel">{cards}</div>',extra={"_title":"Prepojené služby"})],"white",title="Prepojené služby",cls="upv-page")
def ecosystem_section(current=None):
    return section([sheader("Služby najlepšie fungujú v tíme","Celý ekosystém"),services_ecosystem(current)],"white",title="Celý ekosystém",cls="upv-page")
def audit_actions(label="Bezplatný marketingový audit",note="Ozveme sa do 24 hodín.",url="/kontakt"):
    a=[B(label,url,lg=True)]
    if note: a.append(T(f"<p>{note}</p>",color=MFG_D,size=14,extra={"_element_width":"initial","_element_custom_width":px(100,"%")}))
    return a

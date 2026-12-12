"""Builds the UPVISION homepage as an Elementor (free) template JSON, 1:1 with the Lovable design.
Usage: python3 -I build-homepage.py OUT.json"""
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
content=[]

# ---------- HERO ----------
h1=H('<span class="upv-line">Online marketingová agentúra,</span><span class="upv-line upv-hl-line"><span class="upv-hl">ktorá predáva.</span></span>',
     tag="h1",size=72,t=60,m=40,weight="600",lh=1.1,color=FG_D,cls="upv-typing upv-rise")
hero_text=con([
    T('<p>UPVISION je online marketingová a IT agentúra z Bratislavy a Senice, ktorá funguje od roku 2015. Firmám na Slovensku, v Česku a Chorvátsku spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e-shopy, robíme SEO a nasadzujeme AI riešenia. <span style="color:#FAFAFA">Marketing aj vývoj robí jeden tím</span>, takže reklama, web a dáta fungujú ako jeden systém.</p>',
      color=MFG_D,size=20,t=18,m=18),
    con([B("Bezplatný marketingový audit","#audit",lg=True),
         T('<p><a href="/referencie">Pozrieť výsledky klientov</a></p>',color=MFG_D,size=16,cls="upv-quiet")],
        d="row",d_m="row",g=24,g_m=16,align="center",wrap=True,extra={"margin":mt(40)}),
    T("<p>Ozveme sa do 24 hodín. Bez záväzkov.</p>",color=MFG_D,size=14,extra={"_margin":mt(16)}),
],w=50,w_t=100,w_m=100,cls="upv-rise upv-rise-1")
clutch=glow_panel([
    IMG(asset("wf/21a8b6e8364658e249407cd83bd0d521.png"),"Clutch",extra={"width":px(128),"height":px(36),"object-fit":"contain","align":"left"}),
    con([H('<span class="upv-count-n">4,8</span><span style="font-size:14px;font-weight:400;color:#A4A4A4;margin-left:4px">/ 5</span> <span style="color:#EC1B35;font-size:13px;letter-spacing:1px;margin-left:6px">★★★★★</span>',
           tag="p",size=20,m=20,weight="600",lh=1,color=FG_D,cls="upv-count"),
         T("<p>8 recenzií</p>",color=MFG_D,size=14,extra={"_margin":mt(8)})])
],pad=box(24),pad_m=box(20),extra={"justify_content":"space-between","flex_justify_content":"space-between","min_height":px(144)})
google=glow_panel([IMG(asset("partners/google-partner-dark.png"),"Google Partner",cls="upv-gp",extra={"align":"center","width":px(100,"%"),"height":px(128),"object-fit":"contain"})],
                  pad=box(16),pad_m=box(12),extra={"flex_justify_content":"center","flex_align_items":"center","min_height":px(144)})
trust=con([grid([clutch,google],2,2,1)],w=None,extra={"_flex_size":"grow","flex_justify_content":"flex-end","align_self":"flex-end"},cls="upv-rise upv-rise-2")
stats=[("fas fa-chart-line","1 166 %","priemerný mesačný ROAS pre e-shop Annemarie Börlind"),("fas fa-inbox","190+","dopytov mesačne pre Markízy"),
       ("fas fa-shopping-cart","440 %","nárast nákupov z PPC pre X-BIONIC"),("fas fa-users","1 136 834","celkový dosah 12 videí")]
stat_cards=[glow_panel([IB(i,v,l,"dark",ts=36,tw="700",stacked=True,isz=20,cls="upv-count upv-stat",tm=36,
                            extra={"icon_space":px(24),"title_bottom_space":px(8),"title_typography_font_size_tablet":px(48),"title_typography_line_height":px(1.1,"em")})],
                       pad=box(32),pad_m=box(24)) for i,v,l in stats]
logos=[("Deutsche Telekom","05"),("Finanzpartner reality","08"),("SLNCO","25"),("Syngenta","29"),("Schweppes","19"),
 ("Annemarie Börlind","01"),("Bauer","02"),("Henima","03"),("Komparz.tv","06"),("Digfin","07"),("Gepard","09"),("Grand Castle","10"),
 ("Hypotéka z mobilu","11"),("Devens","12"),("Lux Prešov","13"),("Poctivá limonáda","14"),("Markízy","15"),("Euro Sports","16"),
 ("Keylight Group","17"),("Akupiercing","18"),("Lugera","20"),("OKMONT Moravia","21"),("OKMONT","22"),("RE/MAX Vista","23"),
 ("Sentop","24"),("Solo Spirits","26"),("S.R-Weldingsteel","27"),("Storadis","28"),("Talent Solutions","30"),("Adonea","31"),
 ("WindowGlass","32"),("X-BIONIC","33"),("Žiža","34")]
gallery=el("widget",{"wp_gallery":[{"id":"","url":asset(f"clients/client-supplied-{n}.png")} for _,n in logos],
                     "thumbnail_size":"medium","gallery_columns":"10","gallery_link":"none","gallery_display_caption":"none",
                     "_css_classes":"upv-logos","_title":"Logá klientov (pás)"},w="image-gallery")
logo_band=con([con([gallery],boxed=True,pad=box(0,32),pad_m=box(0,20))],bg="rgba(38,38,38,0.6)",cls="upv-glass",pad=box(24,0),pad_m=box(16,0))
hero_inner=con([
    h1,
    con([hero_text,trust],d="row",d_t="column",g=104,g_t=40,g_m=40,justify="space-between",align="flex-end",
        extra={"margin":mt(40),"flex_align_items_tablet":"stretch"}),
    grid(stat_cards,4,2,1,extra={"margin":mt(80)}),
    T("<p>Bratislava a Senica · od roku 2015 · Slovensko, Česko, Chorvátsko · Google Partner · marketing aj vývoj v jednom tíme</p>",color=MFG_D,size=14,extra={"_margin":mt(24)}),
],boxed=True,pad=box(48,32,64,32),pad_t=box(64,32,64,32),pad_m=box(48,20,64,20))
hero=con([assets_widget,hero_inner,logo_band],bg=DARK,cls="upv-hero upv-page upv-tone-dark",extra={
    "html_tag":"section","_title":"Hero",
    "background_background":"video","background_video_link":asset("hero/home-hero-seamless.mp4"),
    "background_video_fallback":{"url":asset("hero/home-hero-poster.jpg"),"id":"","source":"library"},"background_play_on_mobile":"yes",
    "background_overlay_background":"gradient","background_overlay_color":"rgba(23,23,23,0.94)","background_overlay_color_stop":px(0,"%"),
    "background_overlay_color_b":"rgba(23,23,23,0.25)","background_overlay_color_b_stop":px(100,"%"),
    "background_overlay_gradient_type":"linear","background_overlay_gradient_angle":px(90,"deg"),"background_overlay_opacity":px(1)})
hero["isInner"]=False
content.append(hero)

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
content.append(section([
    header("Referencie","Výsledky, ktoré vieme ukázať aj s menom klienta","Každé číslo na tomto webe pochádza z kampane, ktorú sme sami nastavili a riadime. Žiadne priemery za celú agentúru.",
           B("Všetky prípadové štúdie","/referencie",style="outline",tone="dark"),tone="dark"),
    con([strip(r) for r in refs],cls="upv-showcase",g=8),
],"dark",title="Referencie",cls="upv-page"))

# ---------- WHY ----------
reasons=[("fas fa-chart-line","Výsledky v objednávkach, nie v klikoch","Kampane riadime podľa ROAS, PNO a počtu dopytov. V reporte vidíte, čo vám priniesla každá investovaná suma."),
 ("fas fa-film","Video, ktoré si ľudia pozrú","Reels a video reklamy natáčame a strihame sami. Celkový dosah 12 videí: 1 136 834."),
 ("fas fa-handshake","Korporátna skúsenosť, priamy kontakt","Robili sme pre Deutsche Telekom aj Syngentu, no s vaším projektom hovoríte priamo so zakladateľom Jánom Májekom."),
 ("fas fa-layer-group","Marketing aj vývoj v jednom tíme","Reklamu, web aj meranie robí ten istý tím, takže reklama, web a dáta fungujú ako jeden systém.")]
owner=con([eyebrow("Majitelia a konatelia firiem",{"_margin":mb(20)}),
   H("Marketing vám berie čas aj peniaze a nevidíte, čo prináša.",tag="p",size=24,m=24,weight="600",lh=1.375,color=FG_D),
   T("<p>Jeden tím namiesto piatich dodávateľov: stratégia, kanály, produkcia, reklamy a nastavené procesy. Jeden mesačný report v eurách.</p>",color=MFG_D,size=16,extra={"_margin":mt(16)}),
   con([B("Bezplatný marketingový audit","#audit"),
        T('<p><a href="/riesenia/kompletny-marketing-na-kluc">Ako funguje kompletný marketing na kľúč <span style="color:#EC1B35">↗</span></a></p>',color=FG_D,size=14,cls="upv-ulink")],
       d="row",d_m="row",g=24,g_m=8,align="center",wrap=True,extra={"margin":mt(32)})],
  bg=DARK,pad=box(40),pad_m=box(28),extra={"flex_justify_content":"flex-start"})
cmo=con([eyebrow("Marketingoví riaditelia",{"_margin":mb(20)}),
   H("Máte stratégiu, chýbajú ruky, produkcia a čísla pre vedenie.",tag="p",size=24,m=24,weight="600",lh=1.375,color=FG_L),
   T("<p>Výkonnostný tím pre PPC, video a web, ktorý pracuje podľa vašej stratégie. Reporty, ktoré obhájite pred vedením.</p>",color=MFG_L,size=16,extra={"_margin":mt(16)}),
   T('<p><a href="/pre-marketingovych-riaditelov">Dohodnúť hovor so špecialistom <span style="color:#EC1B35">↗</span></a></p>',color=FG_L,size=14,cls="upv-ulink upv-ulink-l",extra={"_margin":mt(32)})],
  bg=WHITE,pad=box(40),pad_m=box(28))
content.append(section([
    header("Prečo UPVISION","Prečo si nás vyberajú veľké značky aj rodinné firmy","Ako online marketingová agentúra za vás prevezmeme celý marketing: stratégiu, výber kanálov, procesy medzi marketingom a obchodom, produkciu aj reklamy. Vy sledujete jedno číslo: koľko objednávok a dopytov marketing priniesol.",tone="light"),
    grid([con([IB(i,t,d,"light",isz=20,ts=20,extra={"icon_space":px(20)})],bg=WHITE,pad=box(28)) for i,t,d in reasons],4,2,1),
    H("S kým spolupracujeme",tag="h3",size=30,m=24,weight="600",lh=1.25,extra={"_margin":{"unit":"px","top":"80","right":"0","bottom":"32","left":"0","isLinked":False},
      "_margin_mobile":{"unit":"px","top":"64","right":"0","bottom":"32","left":"0","isLinked":False}}),
    grid([owner,cmo],2,1,1),
],"light",title="Prečo UPVISION",cls="upv-page"))

# ---------- SERVICES ----------
groups=[("Získajte zákazníkov",[("fas fa-bullseye","PPC reklama","Google Ads · Meta Ads · ChatGPT Ads","ppc-reklama"),("fas fa-search","SEO a AI vyhľadávanie","SEO audit · Technické a obsahové SEO · Linkbuilding · GEO","seo"),("fas fa-bullhorn","Sociálne siete a video","Správa sietí · Video reklamy a Reels · Foto a video · Copywriting","socialne-siete")]),
        ("Vybudujte základ",[("fas fa-globe","Weby a e-shopy","Tvorba webov · E-shopy · UX/UI · Vstupné stránky · Integrácie a API","weby-a-eshopy"),("fas fa-palette","Branding a kreatíva","Stratégia značky · Logo a identita · Grafický dizajn · Kampane","branding")]),
        ("Rastite efektívnejšie",[("fas fa-robot","AI a automatizácia","Analýza procesov · AI asistenti · Automatizácia · AI školenia","ai-riesenia"),("fas fa-chart-bar","Analytika a meranie","GA4 a konverzie · Server-side tracking · Reporting","analytika")])]
rows=[]
for gname,areas in groups:
    cards=[con([IB(i,n,s,"light",isz=28,ts=20,extra={"icon_space":px(28),"title_bottom_space":px(16),"title_typography_line_height":px(1.375,"em")})],
               bg=PANEL_L,pad=box(28),pad_m=box(24),cls="upv-hover upv-hover-l upv-arrow-card",
               extra={"min_height":px(230),"html_tag":"a","link":{"url":f"/sluzby/{slug}/","is_external":"","nofollow":""}}) for i,n,s,slug in areas]
    rows.append(con([con([H(gname,tag="h3",size=20,m=20,weight="500",lh=1.375)],w=px(220,"px"),w_t=100,w_m=100,pad=box(28,0,0,0),pad_t=box(0),pad_m=box(0),extra={"_flex_size":"none"}),
                     con([grid(cards,len(areas),len(areas),1)],w=None,extra={"_flex_size":"grow"})],
                    d="row",d_t="column",g=32,g_t=20,g_m=20))
content.append(section([
    header("Služby","Čo pre vás urobí naša online marketingová agentúra","Začíname tým, čo potrebujete dosiahnuť. Služby potom skladáme tak, aby sa navzájom posilňovali.",
           B("Všetky služby","/sluzby",style="outline",tone="light"),tone="light"),
    con(rows,g=48,g_m=40)],"white",title="Služby",cls="upv-page"))

# ---------- SOLUTIONS (custom tabs) ----------
sols=[("viac-predajov-z-eshopu","Viac predajov z e-shopu","Produktové kampane riadime podľa marží a návratnosti a napojíme ich na rýchly e-shop, ktorý návštevu premení na nákup.",["Google Shopping","Meta Ads","Rýchly e-shop","Objednávka"],"1 166 %","priemerný mesačný ROAS pre Annemarie Börlind","eshop"),
 ("viac-dopytov","Viac dopytov od zákazníkov","Kampane na Googli a sociálnych sieťach privedú ľudí na vstupnú stránku, ktorá z návštevy spraví dopyt. Každý dopyt zmeriame.",["Google Ads","Meta Ads","Vstupná stránka","Dopyt"],"190+","dopytov mesačne pre Markízy","dopyty"),
 ("prva-strana-na-googli","Prvá strana na Googli","Spojíme SEO, obsah a Google Ads, aby vás zákazníci našli platene aj organicky, a pripravíme web aj na odporúčania AI asistentov.",["SEO audit","Obsah","Linkbuilding","Top pozície"],"SEO","a správa korporátneho webu pre Syngentu","google"),
 ("silna-znacka","Silná a známa značka","Stratégia značky, identita a video kampane, vďaka ktorým si vás ľudia zapamätajú ešte predtým, než budú nakupovať.",["Stratégia","Identita","Video a Reels","Povedomie"],"1 136 834","celkový dosah 12 videí","znacka"),
 ("novy-web-alebo-eshop","Nový web alebo e-shop","Navrhneme a postavíme rýchly web alebo e-shop napojený na vaše systémy, pripravený na reklamu, SEO aj meranie od prvého dňa.",["UX/UI","Vývoj","Integrácie","Spustenie"],"53 295","reakcií kandidátov cez job portál LUGERA","web"),
 ("firma-s-ai","Firma s AI","Zmapujeme procesy, nasadíme AI asistentov a automatizácie a naučíme váš tím s nimi pracovať.",["Analýza procesov","AI asistenti","Automatizácia","Úspora času"],"AI","na bezplatnom audite ukážeme, kde AI ušetrí čas","ai"),
 ("kompletny-marketing-na-kluc","Kompletný marketing na kľúč","Prevezmeme stratégiu, výber kanálov, procesy medzi marketingom a obchodom, produkciu aj reklamy. Vy dostanete jeden report mesačne.",["Stratégia","Kanály","Procesy","Produkcia a reklama"],"1 dodávateľ",None,None)]
tabs=[]; panes=[]
icons=["fas fa-bullseye","fas fa-layer-group","fas fa-bolt","fas fa-check"]
for slug,short,lead,chain,stat,statl,photo in sols:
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
             T(f"<p>{lead}</p>",color=MFG_D,size=16,cls="upv-sol-pane-lead",extra={"_margin":mt(20),"_max_width":px(576)}),chain_w],pad=box(48),pad_t=box(40),pad_m=box(24)),
        glow_panel([H(stat,tag="p",size=60,m=44,weight="600",lh=1,color=FG_D,cls="upv-count upv-num"),label,
                    con([B("Celé riešenie",f"/riesenia/{slug}/",style="outline",tone="dark")],extra={"margin":mt(24)})],
                   pad=box(32,48),pad_m=box(24),extra={"margin":mt(0)})],cls="upv-sol-pane",extra=ex))
sol_left=con([con(tabs,cls="upv-sol-tabs"),
              B("Všetky riešenia","/riesenia",style="outline",tone="light",cls="upv-sol-all",
                extra={"_element_width":"","border_border":"none","text_padding":box(26,20),"align":"justify",**typo("",18,"500",1.4,16),"button_hover_border_color":"rgba(0,0,0,0)"})],
             bg=LIGHT,pad=box(32),pad_t=box(24),pad_m=box(16),w=45,w_t=100,w_m=100,cls="upv-sol-list",extra={"flex_justify_content":"space-between"})
content.append(section([
    con([eyebrow("Riešenia"),H('S čím vám pomôžeme? Vy poviete cieľ, <strong style="font-weight:700">my postavíme cestu.</strong>'),
         T("<p>Žiadne univerzálne balíčky. Každé riešenie skladáme podľa toho, čo má vašej firme priniesť.</p>",size=16,extra={"_margin":mt(20),"_max_width":px(672)})],
        extra={"max_width":px(896),"margin":mb(48),"margin_mobile":mb(40)}),
    con([sol_left,con(panes,w=None,cls="upv-sol-panes",extra={"_flex_size":"grow"})],d="row",d_t="column",cls="upv-sol",g=0)
],"white",title="Riešenia",cls="upv-page"))

# ---------- INDUSTRIES ----------
inds=[("fotovoltika","fas fa-sun","Fotovoltika","Kampane cielené na ľudí, ktorí naozaj plánujú inštaláciu, a meranie, ktoré ukáže, čo prináša zákazky."),
 ("pergoly","fas fa-tree","Zimné záhrady a pergoly","Kampane pripravíme vopred a rozpočet presúvame podľa sezóny, aby ste boli vidieť práve vtedy, keď ľudia vyberajú."),
 ("eshopy","fas fa-shopping-cart","E-shopy","Produktové kampane riadime podľa marží a návratnosti a e-shop upravíme tak, aby lepšie predával."),
 ("salony","fas fa-magic","Salóny a kliniky","Lokálne kampane na Googli a Instagrame a profil, vďaka ktorému si vás ľudia z okolia vyberú."),
 ("b2b","fas fa-industry","Výrobné a B2B firmy","Oslovíme ľudí, ktorí o nákupe rozhodujú, a postupne v nich budujeme dôveru až po dopyt."),
 ("nabor","fas fa-user-plus","Nábor zamestnancov","Kariérny web a náborové kampane na sociálnych sieťach, ktoré oslovia aj ľudí, čo prácu aktívne nehľadajú.")]
ind_cards=[con([IB(ic,name,desc,"dark",stacked=True,isz=20,ds=14,dcol="rgba(250,250,250,0.85)",extra={"icon_space":px(24)}),
                T('<p><span>Chcem návrh pre toto odvetvie</span> <span style="color:#EC1B35">↗</span></p>',color=FG_D,size=14,weight="600",cls="upv-ind-cta",extra={"_margin":mt(28)})],
               pad=box(28),cls="upv-ind",extra={"html_tag":"a","link":{"url":f"/kontakt?odvetvie={quote(name)}","is_external":"","nofollow":""},
               "min_height":px(320),"flex_justify_content":"space-between","background_background":"classic","background_color":DARK,
               "background_image":{"url":asset(f"industries/industry-{f}.webp"),"id":"","source":"library"},"background_position":"center center","background_size":"cover",
               "background_overlay_background":"gradient","background_overlay_color":"rgba(23,23,23,0.78)","background_overlay_color_b":"rgba(23,23,23,0.12)",
               "background_overlay_gradient_angle":px(0,"deg"),"background_overlay_opacity":px(1)}) for f,ic,name,desc in inds]
content.append(section([
    con([con([eyebrow("Odvetvia"),H("Vaše odvetvie poznáme zvnútra"),
              T("<p>V týchto oblastiach máme najviac skúseností a výsledkov. Kliknite na svoje odvetvie a pripravíme vám návrh na mieru.</p>",size=18,extra={"_margin":mt(20)}),
              con([B("Bezplatný marketingový audit","#audit")],extra={"margin":mt(32)}),
              T('<p>Vaše odvetvie tu nie je? <a href="/kontakt">Napíšte nám aj tak.</a></p>',size=14,cls="upv-quiet-l",extra={"_margin":mt(16)})],
             w=px(340,"px"),w_t=100,w_m=100,extra={"_flex_size":"none"} ),
         con([grid(ind_cards,3,2,1)],w=None,extra={"_flex_size":"grow"})],d="row",d_t="column",g=48,align="center",extra={"flex_align_items_tablet":"stretch"})
],"surface",title="Odvetvia",cls="upv-page"))

# ---------- TESTIMONIALS ----------
quotes=[("PPC kampaň bola veľmi úspešná. Počet dopytov stúpol o 400 %. Kvalita dopytov je tiež veľmi dobrá.","Barbora Kalčoková","Head of Marketing, Gepard Finance"),
        ("Dopyt nám stúpol o 50 %. Spolupráca bola rýchla a transparentná.","Matej Kratochvíl","CEO, Fashion Sound"),
        ("Vždy splnili, čo sľúbili, a vďaka tomu sme si vybudovali úprimný pracovný vzťah.","Peter Drinka","riaditeľ, Maslen")]
qc=[con([T(f"<p>„{q}“</p>",color=FG_D,size=18,weight="500",lh=1.625),
         con([H(n,tag="p",size=16,m=16,weight="600",lh=1.375,color=FG_D),T(f"<p>{r}</p>",color=MFG_D,size=14,extra={"_margin":mt(4)}),
              T("<p>Overená recenzia na Clutch</p>",color=MFG_D,size=12,extra={"_margin":mt(8)})],extra={"margin":mt(24)})],
        bg=GLASS,pad=box(32),pad_m=box(24),extra={"flex_justify_content":"space-between"}) for q,n,r in quotes]
content.append(section([grid(qc,3,2,1),
    con([T("<p>Clutch 4,8 / 5 z 8 overených recenzií</p>",color=MFG_D,size=14),
         T(f'<p><a href="{CLUTCH}" target="_blank" rel="noopener">Všetky recenzie na Clutch <span style="color:#EC1B35">↗</span></a></p>',color=FG_D,size=14,cls="upv-ulink")],
        d="row",d_m="row",g=16,g_m=8,align="center",wrap=True,extra={"margin":mt(32)})],"soft",title="Recenzie",cls="upv-page"))

# ---------- PROCESS ----------
steps=[("Do 24 hodín sa ozveme","a dohodneme krátky hovor."),("Pozrieme sa na vaše čísla","Účty, web a meranie."),("Navrhneme riešenie a cenu","Ponuku pošleme až keď je jasné, čo vám prinesie."),("Spustíme a meriame","Výsledky vám pravidelne reportujeme v eurách.")]
sc=[con([H(f"{i+1:02d}",tag="span",size=15,m=15,weight="500",lh=1,color=MFG_L,cls="upv-step-num"),
         H(t,tag="h3",size=18,m=18,weight="600",lh=1.4,extra={"_margin":mt(20)}),T(f"<p>{d}</p>",size=14,extra={"_margin":mt(12)})],cls="upv-step") for i,(t,d) in enumerate(steps)]
content.append(section([header("Ako spolupracujeme","Od prvého telefonátu k spusteným kampaniam",tone="light"),
    grid(sc,4,4,1,g=0,cls="upv-steps")],"light",title="Ako spolupracujeme",cls="upv-page"))

# ---------- VIDEOS ----------
vids=[("OKMONT","214 624","333 293","wf/2197531189f6f451c9fff2c0542d15e3.jpg","reklama-okmont-vyska"),
      ("Annemarie Börlind","102 400","306 402","wf/8cf9cbf9338cd1ee9943236fd5756a34.jpg","reklama-annemarie-borlind-makeup"),
      ("Akupiercing","187 122","409 873","wf/a1b7ae87b54e2b3135ef5b39cb99fffe.jpg","reklama-akupiercing"),
      ("ZIZA","51 879","93 456","wf/0faad2027fe040bbfd035c44a45f6054.jpg","reklama-ziza"),
      ("Proktovena","112 689","232 986","wf/612e9b984c8ea37b33d97aca81e5c152.jpg","reklama-proktovena-1")]
reels=[con([
    el("widget",{"video_type":"hosted","insert_url":"yes","external_url":{"url":asset(f"videos/{v}.mp4"),"is_external":"","nofollow":""},
                 "aspect_ratio":"916","controls":"yes","show_image_overlay":"yes","image_overlay":{"url":asset(cover),"id":"","alt":f"Video reklama {c}","source":"library"},
                 "image_overlay_size":"full","show_play_icon":"yes","lightbox":"","play_icon_color":WHITE,"_title":f"Video {c}"},w="video"),
    con([H(c,tag="h3",size=18,m=18,weight="600",lh=1.375,color=FG_D),
         grid([T(f'<p><span class="upv-k">Dosah</span><span class="upv-v">{r}</span></p>',color=MFG_D,size=14,cls="upv-count"),
               T(f'<p><span class="upv-k">Impresie</span><span class="upv-v">{im}</span></p>',color=MFG_D,size=14,cls="upv-count")],2,2,2,g=12,extra={"margin":mt(16)})],
        bg="#1F1F1F",pad=box(24),pad_m=box(20),cls="upv-reel-cap",extra={"border_border":"solid","border_width":{"unit":"px","top":"1","right":"0","bottom":"0","left":"0","isLinked":False},"border_color":BORDER_D})
],cls="upv-reel") for c,r,im,cover,v in vids]
content.append(section([header("Video reklamy a Reels",'Videá, ktoré si ľudia naozaj pozrú. Celkový dosah 12 videí: <span class="upv-nowrap" style="font-weight:700">1 136 834</span>',
        action=B("Všetky video reklamy","/reklamy",style="outline",tone="dark"),tone="dark"),
    con(reels,d="row",d_t="row",d_m="row",g=20,cls="upv-reels")],"deep",title="Video reklamy",cls="upv-page"))

# ---------- TIPS ----------
art=con([con([IMG(BASE+"/__l5e/assets-v1/0a539118-44be-47ef-ab44-f5b1ac0d3e41/blog-d5be1ef45bd0.webp","",cls="upv-tip-img",link="/backend-co-je-skryte-pozadie-webu-a-preco-je-dolezite")]),
   con([T('<p>Článok · 5 min čítania</p>',color=RED,size=14,weight="500"),
        H('<a href="/backend-co-je-skryte-pozadie-webu-a-preco-je-dolezite">Backend: Čo je skryté pozadie webu a prečo je dôležité?</a>',tag="h3",size=28,m=24,weight="600",lh=1.375,extra={"_margin":mt(12),"_max_width":px(576)}),
        T("<p>Backend je časť webu, ktorú návštevník nevidí. Prijíma požiadavky, overuje údaje, ukladá ich a posiela späť výsledok. Beží na serveri, teda na počítači, ktorý je stále pripojený na internet. Údaje ukladá do databázy, ktorú si môžete…</p>",size=14,cls="upv-clamp3",extra={"_margin":mt(12)}),
        T('<div class="upv-byline"><svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="5"/><path d="M20 21a8 8 0 0 0-16 0"/></svg><div><p class="upv-by-n">Alena Šimeková</p><p class="upv-by-d">8. decembra 2026</p></div></div>',size=14,
          extra={"_margin":mt(20)})],
       pad=box(32,80,32,32),pad_m=box(28,76,28,28),cls="upv-tip-body upv-arrow-card upv-arrow-red")],bg=WHITE,w=58,w_t=100,w_m=100,cls="upv-tip upv-hover upv-hover-l",extra={"_title":"Najnovší článok (upraviť ručne)"})
Q_ICON='<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"/><path d="M12 17h.01"/></svg>'
faq=con([T(f'<span class="upv-faq-ic">{Q_ICON}</span><p class="upv-faq-k">Časté otázky</p><p class="upv-faq-t">Koľko stojí PPC reklama a za ako dlho prinesie výsledky?</p><p class="upv-faq-d">Odpovede na časté otázky o PPC reklame, Googli, sociálnych sieťach, remarketingu a meraní výsledkov.</p>',size=14,cls="upv-faq")],
        bg=WHITE,pad=box(28),pad_m=box(24),w=None,cls="upv-hover upv-hover-l upv-arrow-card upv-arrow-red",
        extra={"html_tag":"a","link":{"url":"/tipy/caste-otazky","is_external":"","nofollow":""},"_title":"Časté otázky"})
content.append(section([header("Tipy","Tipy na online marketing z našej praxe",action=B("Všetky tipy","/tipy",style="outline",tone="light"),tone="light"),
    con([art,con([faq],w=None,extra={"_flex_size":"grow"})],d="row",d_t="column",g=12)],"surface",title="Tipy",cls="upv-page"))

# ---------- AUDIT ----------
pts=[("Stratégia:","komu predávate, s akým odkazom a ako sa odlišujete"),("Kanály a rozpočet:","Google Ads, Meta, SEO, video. Ktoré zarábajú a ktoré len míňajú"),
     ("Meranie:","či GA4 a reklamné účty správne zapíšu objednávky a dopyty"),("Proces od dopytu k obchodu:","kam dopyty padajú a ako rýchlo sa obchod ozve"),("Web:","či z návštevy spraví objednávku alebo dopyt")]
pc=[con([H(f"{i+1:02d}",tag="span",size=14,m=14,weight="600",lh=1.7,color=RED,extra={"_element_width":"auto","_flex_size":"none"}),
         T(f'<p><strong style="color:#FAFAFA;font-weight:600">{l}</strong> {t}</p>',color=MFG_D,size=16,extra={"_flex_size":"grow"})],d="row",d_m="row",g=16,bg="rgba(38,38,38,0.5)",pad=box(16),cls="upv-pt",
         extra={"flex_wrap":"nowrap","flex_wrap_tablet":"nowrap","flex_wrap_mobile":"nowrap"}) for i,(l,t) in enumerate(pts)]
FORM='''<form class="upv-form" method="post" novalidate>
<input type="hidden" name="formType" value="audit"><input type="text" name="fax" class="upv-hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<label><span class="upv-lbl">Meno</span><input required name="name" autocomplete="name" type="text"></label>
<label><span class="upv-lbl">E-mail</span><input required type="email" name="email" autocomplete="email"></label>
<label><span class="upv-lbl">Telefón</span><input type="tel" name="phone" autocomplete="tel"></label>
<label><span class="upv-lbl">Adresa webu</span><input name="web" type="text" placeholder="www.vasafirma.sk"></label>
<fieldset class="upv-span upv-chips"><legend class="upv-lbl">Čo chcete vyriešiť? (môžete vybrať viac)</legend><div><label class="upv-chip"><input type="checkbox" name="goals[]" value="Viac predajov z e-shopu"><span>Viac predajov z e-shopu</span></label><label class="upv-chip"><input type="checkbox" name="goals[]" value="Viac dopytov od zákazníkov"><span>Viac dopytov od zákazníkov</span></label><label class="upv-chip"><input type="checkbox" name="goals[]" value="Prvá strana na Googli"><span>Prvá strana na Googli</span></label><label class="upv-chip"><input type="checkbox" name="goals[]" value="Silná a známa značka"><span>Silná a známa značka</span></label><label class="upv-chip"><input type="checkbox" name="goals[]" value="Nový web alebo e-shop"><span>Nový web alebo e-shop</span></label><label class="upv-chip"><input type="checkbox" name="goals[]" value="Firma s AI"><span>Firma s AI</span></label><label class="upv-chip"><input type="checkbox" name="goals[]" value="Kompletný marketing na kľúč"><span>Kompletný marketing na kľúč</span></label></div></fieldset>
<label class="upv-span"><span class="upv-lbl">Čo vás na marketingu dnes najviac trápi? (nepovinné)</span><textarea name="message" rows="4"></textarea></label>
<label class="upv-consent upv-span"><input type="checkbox" required name="privacyConsent"><span><a href="/informacna-povinnost-gdpr" target="_blank">Súhlasím so spracovaním osobných údajov na účely odpovede na dopyt.</a></span></label>
<div class="upv-span" style="display:flex;flex-wrap:wrap;align-items:center;gap:16px"><button type="submit">Chcem bezplatný audit</button><p class="upv-msg" role="status" style="margin:0"></p></div>
<p class="upv-span" style="margin:0;font-size:14px;line-height:1.6;color:#A4A4A4">Ozveme sa do 24 hodín. Do účtov nič nemeníme bez vášho súhlasu.</p>
</form>'''
content.append(section([con([
    con([eyebrow("Zadarmo"),H("Bezplatný marketingový audit vašej firmy",color=FG_D),
         T("<p>Prejdeme váš marketing od stratégie po poslednú reklamu a ukážeme vám, kde strácate peniaze a dopyty. Na stretnutí dostanete zoznam konkrétnych krokov zoradených podľa dopadu. Audit robí senior špecialista spolu so zakladateľom, nie automat.</p>",color=MFG_D,size=18,extra={"_margin":mt(20)}),
         con(pc,g=12,extra={"margin":mt(40)}),
         T("<p>Termín stretnutia dohodneme pri prvom telefonáte, osobne v Senici alebo online.</p>",color=MFG_D,size=14,extra={"_margin":mt(32)})],w=45,w_t=100,w_m=100),
    con([H("Chcem bezplatný audit",tag="h3",size=30,m=24,weight="600",lh=1.25,color=FG_D,extra={"_margin":mb(32)}),
         el("widget",{"html":FORM,"_title":"Formulár audit (odosielanie doplníme)"},w="html")],
        bg="rgba(38,38,38,0.5)",pad=box(40),pad_m=box(24),w=None,extra={"_flex_size":"grow","align_self":"flex-start"})],
    d="row",d_t="column",g=64,g_t=48,g_m=48)],"dark",anchor="audit",title="Bezplatný audit",cls="upv-page"))

# ---------- MAP ----------
mapbox=con([el("widget",{"html":'<div style="display:flex;height:100%;flex-direction:column;align-items:center;justify-content:center;gap:16px;padding:0 24px;text-align:center;font-family:Poppins,sans-serif">'
    '<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#EC1B35" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/></svg>'
    '<p style="margin:0;font-weight:600;color:#161616">Hurbanova 40/2941, 905 01 Senica</p>'
    '<p style="margin:0;max-width:32rem;font-size:14px;line-height:1.6;color:#5B5B5B">Google mapa sa načíta až po kliknutí. Pri načítaní Google dostane vašu IP adresu a môže uložiť cookies.</p>'
    '<a href="#" class="upv-map-load" data-q="Hurbanova 40, 905 01 Senica" style="display:inline-flex;align-items:center;min-height:40px;padding:8px 16px;border:1px solid #DEDEDE;color:#161616;font-size:14px;font-weight:500;text-decoration:none">Zobraziť mapu</a></div>',
    "_title":"Mapa (načíta sa po kliknutí)"},w="html")],
    cls="upv-map upv-tone-light",bg="rgba(245,245,245,0.5)",extra={"min_height":px(420),"min_height_mobile":px(320),"height":px(420),"_title":"Mapa"})
mapbox["isInner"]=False; mapbox["settings"]["min_height_tablet"]=px(420)
content.append(mapbox)

tpl={"version":"0.4","title":"UPVISION – Homepage (SK)","type":"page",
     "page_settings":{"hide_title":"yes","background_background":"classic","background_color":LIGHT,"template":"elementor_header_footer"},"content":content}
json.dump(tpl,open(sys.argv[1],"w"),ensure_ascii=False,separators=(",",":"))
print("ok",os.path.getsize(sys.argv[1]))

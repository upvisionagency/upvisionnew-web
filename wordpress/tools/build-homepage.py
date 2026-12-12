import json, os, random, glob, sys
R = "/home/user/upvisionnew-web/src/assets"
BASE = "https://upvisionnew.lovable.app"
random.seed(42)
def uid(): return "%07x" % random.getrandbits(28)
def asset(path):
    p = os.path.join(R, path + ".asset.json")
    if not os.path.exists(p): sys.exit("missing " + p)
    return BASE + json.load(open(p))["url"]

# ---------- design tokens ----------
RED = "#EC1B35"; RED_H = "#D6182F"
DARK = "#171717"; SOFT = "#202020"; CARD_D = "#202020"; MUTED_D = "#262626"
LIGHT = "#F9F9F9"; WHITE = "#FFFFFF"; MUTED_L = "#F5F5F5"
FG_D = "#FAFAFA"; FG_L = "#161616"; MFG_D = "#A4A4A4"; MFG_L = "#5B5B5B"
BORDER_D = "rgba(255,255,255,0.14)"; BORDER_L = "#DEDEDE"
FONT = "Poppins"

def px(v, unit="px"): return {"unit": unit, "size": v, "sizes": []}
def box(t, r=None, b=None, l=None, unit="px"):
    r = t if r is None else r; b = t if b is None else b; l = r if l is None else l
    return {"unit": unit, "top": str(t), "right": str(r), "bottom": str(b), "left": str(l), "isLinked": t == r == b == l}
def typo(prefix, size, weight="400", lh=None, size_m=None, size_t=None):
    p = prefix + "typography_"
    d = {p + "typography": "custom", p + "font_family": FONT, p + "font_size": px(size), p + "font_weight": str(weight)}
    if lh: d[p + "line_height"] = px(lh, "em")
    if size_m: d[p + "font_size_mobile"] = px(size_m)
    if size_t: d[p + "font_size_tablet"] = px(size_t)
    return d

def el(eltype, settings, elements=None, widget=None, inner=True):
    e = {"id": uid(), "elType": eltype, "isInner": inner, "settings": settings, "elements": elements or []}
    if widget: e["widgetType"] = widget
    return e

def container(children, direction="column", gap=0, bg=None, pad=None, pad_m=None, width=None, width_m=None,
              boxed=False, inner=True, extra=None, align=None, justify=None, wrap=False, gap_m=None):
    s = {"content_width": "boxed" if boxed else "full", "flex_direction": direction,
         "flex_gap": {"column": str(gap), "row": str(gap), "isLinked": True, "unit": "px", "size": gap}}
    if boxed: s["boxed_width"] = px(1280)
    if gap_m is not None: s["flex_gap_mobile"] = {"column": str(gap_m), "row": str(gap_m), "isLinked": True, "unit": "px", "size": gap_m}
    if bg: s.update({"background_background": "classic", "background_color": bg})
    s["padding"] = pad if pad else box(0)
    if pad_m: s["padding_mobile"] = pad_m
    if width is not None: s["width"] = px(width, "%")
    if width_m is not None: s["width_mobile"] = px(width_m, "%")
    if align: s["flex_align_items"] = align
    if justify: s["flex_justify_content"] = justify
    if wrap: s["flex_wrap"] = "wrap"
    if direction == "row": s["flex_direction_mobile"] = "column"
    if extra: s.update(extra)
    return el("container", s, children, inner=inner)

def grid(children, cols, cols_t=2, cols_m=1, gap=12, extra=None):
    s = {"container_type": "grid", "content_width": "full",
         "grid_columns_grid": {"unit": "fr", "size": cols, "sizes": []},
         "grid_columns_grid_tablet": {"unit": "fr", "size": cols_t, "sizes": []},
         "grid_columns_grid_mobile": {"unit": "fr", "size": cols_m, "sizes": []},
         "grid_rows_grid": {"unit": "fr", "size": 1, "sizes": []},
         "grid_auto_flow": "row",
         "grid_gaps": {"column": str(gap), "row": str(gap), "isLinked": True, "unit": "px"},
         "padding": box(0)}
    if extra: s.update(extra)
    return el("container", s, children)

def section(children, tone, anchor=None, title=None):
    bg = {"dark": DARK, "deep": DARK, "soft": SOFT, "light": LIGHT, "surface": LIGHT, "white": WHITE}[tone]
    extra = {"html_tag": "section"}
    if anchor: extra["_element_id"] = anchor
    if title: extra["_title"] = title
    return container(children, gap=0, bg=bg, pad=box(112, 32), pad_m=box(80, 20), boxed=True, inner=False, extra=extra)

def dark(tone): return tone in ("dark", "deep", "soft")

def heading(text, tag="h2", size=44, size_m=32, weight="500", lh=1.22, color=None, extra=None, size_t=None):
    s = {"title": text, "header_size": tag, "title_color": color or FG_L}
    s.update(typo("", size, weight, lh, size_m, size_t))
    if extra: s.update(extra)
    return el("widget", s, widget="heading")

def text(html, color=None, size=16, lh=1.65, extra=None, size_m=None, weight="400"):
    s = {"editor": html, "text_color": color or MFG_L}
    s.update(typo("", size, weight, lh, size_m))
    if extra: s.update(extra)
    return el("widget", s, widget="text-editor")

def eyebrow(label):
    s = {"title": label, "header_size": "p", "title_color": WHITE,
         "_element_width": "auto", "_flex_align_self": "flex-start", "_background_background": "classic", "_background_color": RED,
         "_padding": box(6, 12), "_margin": {"unit": "px", "top": "0", "right": "0", "bottom": "24", "left": "0", "isLinked": False}}
    s.update(typo("", 14, "600", 1.35))
    return el("widget", s, widget="heading")

def button(label, url, style="primary", tone="dark", lg=False, extra=None):
    s = {"text": label, "link": {"url": url, "is_external": "", "nofollow": ""},
         "border_radius": box(0), "align": "left",
         "text_padding": box(16, 24) if lg else box(13, 20)}
    s.update(typo("", 16 if lg else 14, "600", 1.25))
    if style == "primary":
        s.update({"background_color": RED, "button_text_color": WHITE, "button_background_hover_color": RED_H, "hover_color": WHITE})
    elif style == "outline":
        fg = FG_D if dark(tone) else FG_L
        s.update({"background_color": "rgba(0,0,0,0)", "button_text_color": fg, "border_border": "solid",
                  "border_width": box(1), "border_color": BORDER_D if dark(tone) else BORDER_L,
                  "button_background_hover_color": MUTED_D if dark(tone) else MUTED_L, "hover_color": fg,
                  "button_hover_border_color": fg})
    else:  # link
        fg = FG_D if dark(tone) else FG_L
        s.update({"background_color": "rgba(0,0,0,0)", "button_text_color": fg, "text_padding": box(12, 0),
                  "selected_icon": {"value": "fas fa-arrow-right", "library": "fa-solid"}, "icon_align": "right",
                  "icon_indent": px(8), "hover_color": RED, "button_background_hover_color": "rgba(0,0,0,0)"})
    s["_element_width"] = "auto"
    if extra: s.update(extra)
    return el("widget", s, widget="button")

def image(url, alt="", width=None, extra=None, link=None):
    s = {"image": {"url": url, "id": "", "alt": alt, "source": "library"}, "image_size": "full", "align": "left"}
    if width: s["width"] = px(width, "%")
    if link: s.update({"link_to": "custom", "link": {"url": link, "is_external": "", "nofollow": ""}})
    if extra: s.update(extra)
    return el("widget", s, widget="image")

def icon_box(icon, title, desc, tone, title_size=20, title_weight="600", stacked=False, link=None, icon_size=22, extra=None, desc_size=14):
    fg = FG_D if dark(tone) else FG_L; mfg = MFG_D if dark(tone) else MFG_L
    s = {"selected_icon": {"value": icon, "library": "fa-solid"}, "title_text": title, "description_text": desc,
         "position": "top", "text_align": "left", "title_size": "h3",
         "primary_color": RED, "icon_size": px(icon_size), "icon_space": px(20),
         "title_color": fg, "description_color": mfg, "title_bottom_space": px(12)}
    if stacked:
        s.update({"view": "stacked", "shape": "square", "primary_color": RED, "secondary_color": WHITE, "icon_padding": px(12, "px")})
    s.update(typo("title_", title_size, title_weight, 1.3))
    s.update(typo("description_", desc_size, "400", 1.6))
    if link: s["link"] = {"url": link, "is_external": "", "nofollow": ""}
    if extra: s.update(extra)
    return el("widget", s, widget="icon-box")

def section_header(eb, title, lead=None, action=None, tone="light", lead_size=18):
    fg = FG_D if dark(tone) else FG_L; mfg = MFG_D if dark(tone) else MFG_L
    left = [eyebrow(eb), heading(title, color=fg)]
    if lead: left.append(text(f"<p>{lead}</p>", color=mfg, size=lead_size, extra={"_margin": {"unit":"px","top":"20","right":"0","bottom":"0","left":"0","isLinked":False}}))
    kids = [container(left, extra={"width": px(70, "%"), "width_mobile": px(100, "%")})]
    if action: kids.append(container([action], align="flex-end", extra={"width": px(26, "%"), "width_mobile": px(100, "%")}))
    return container(kids, direction="row", justify="space-between", align="flex-end", gap=24,
                     extra={"margin": {"unit":"px","top":"0","right":"0","bottom":"64","left":"0","isLinked":False},
                            "margin_mobile": {"unit":"px","top":"0","right":"0","bottom":"48","left":"0","isLinked":False}})

# ---------- data ----------
CLUTCH = "https://clutch.co/profile/upvision"
logos = [("Deutsche Telekom","05"),("Finanzpartner reality","08"),("SLNCO","25"),("Syngenta","29"),("Schweppes","19"),
 ("Annemarie Börlind","01"),("Bauer","02"),("Henima","03"),("Komparz.tv","06"),("Digfin","07"),("Gepard","09"),("Grand Castle","10"),
 ("Hypotéka z mobilu","11"),("Devens","12"),("Lux Prešov","13"),("Poctivá limonáda","14"),("Markízy","15"),("Euro Sports","16"),
 ("Keylight Group","17"),("Akupiercing","18"),("Lugera","20"),("OKMONT Moravia","21"),("OKMONT","22"),("RE/MAX Vista","23"),
 ("Sentop","24"),("Solo Spirits","26"),("S.R-Weldingsteel","27"),("Storadis","28"),("Talent Solutions","30"),("Adonea","31"),
 ("WindowGlass","32"),("X-BIONIC","33"),("Žiža","34")]

content = []

# 1 HERO -------------------------------------------------------------
hero_title = heading('Online marketingová agentúra,<br><span class="upv-hl">ktorá predáva.</span>',
                     tag="h1", size=72, size_t=60, size_m=40, weight="600", lh=1.1, color=FG_D)
hero_left = container([
    text('<p>UPVISION je online marketingová a IT agentúra z Bratislavy a Senice, ktorá funguje od roku 2015. Firmám na Slovensku, v Česku a Chorvátsku spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e-shopy, robíme SEO a nasadzujeme AI riešenia. <span style="color:#FAFAFA">Marketing aj vývoj robí jeden tím</span>, takže reklama, web a dáta fungujú ako jeden systém.</p>',
         color=MFG_D, size=20, size_m=18),
    container([button("Bezplatný marketingový audit", "#audit", lg=True),
               button("Pozrieť výsledky klientov", "/referencie", style="link", tone="dark")],
              direction="row", gap=24, align="center", wrap=True, extra={"flex_direction_mobile": "row", "margin": {"unit":"px","top":"40","right":"0","bottom":"0","left":"0","isLinked":False}}),
    text("<p>Ozveme sa do 24 hodín. Bez záväzkov.</p>", color=MFG_D, size=14, extra={"_margin": {"unit":"px","top":"16","right":"0","bottom":"0","left":"0","isLinked":False}}),
], width=53, width_m=100)
clutch_panel = container([
    image(asset("wf/21a8b6e8364658e249407cd83bd0d521.png"), "Clutch", extra={"width": px(128)}),
    heading('4,8 <span style="font-size:14px;font-weight:400;color:#A4A4A4">/ 5</span> <span style="color:#EC1B35;font-size:14px;letter-spacing:2px">★★★★★</span>', tag="p", size=20, size_m=20, weight="600", lh=1.2, color=FG_D,
            extra={"link": {"url": CLUTCH, "is_external": "on", "nofollow": ""}}),
    text("<p>8 recenzií</p>", color=MFG_D, size=14),
], gap=8, bg="rgba(38,38,38,0.75)", pad=box(24), justify="space-between", extra={"min_height": px(144)})
google_panel = container([image(asset("partners/google-partner-dark.png"), "Google Partner", extra={"align": "center", "width": px(128)})],
                         bg="rgba(38,38,38,0.75)", pad=box(16), justify="center", align="center", extra={"min_height": px(144)})
hero_right = container([grid([clutch_panel, google_panel], 2, 2, 2)], width=40, width_m=100, justify="flex-end")
stats = [("fas fa-chart-line","1 166 %","priemerný mesačný ROAS pre e-shop Annemarie Börlind"),
         ("fas fa-inbox","190+","dopytov mesačne pre Markízy"),
         ("fas fa-shopping-cart","440 %","nárast nákupov z PPC pre X-BIONIC"),
         ("fas fa-users","1 136 834","celkový dosah 12 videí")]
stat_cards = [container([icon_box(i, v, l, "dark", title_size=40, title_weight="700", stacked=True, icon_size=20)],
                        bg="rgba(38,38,38,0.75)", pad=box(32), pad_m=box(24)) for i, v, l in stats]
logo_carousel = el("widget", {
    "carousel": [{"id": "", "url": asset(f"clients/client-supplied-{n}.png"), "alt": name} for name, n in logos],
    "thumbnail_size": "medium", "slides_to_show": "6", "slides_to_show_tablet": "4", "slides_to_show_mobile": "2",
    "slides_to_scroll": "1", "navigation": "none", "image_stretch": "no", "link_to": "none", "caption_type": "",
    "autoplay": "yes", "pause_on_hover": "no", "pause_on_interaction": "no", "autoplay_speed": 0, "speed": 4000, "infinite": "yes",
    "image_spacing": "custom", "image_spacing_custom": px(48),
    "_background_background": "classic", "_background_color": "rgba(38,38,38,0.6)", "_padding": box(28, 32),
    "_margin": {"unit":"px","top":"64","right":"0","bottom":"0","left":"0","isLinked":False}, "_css_classes": "upv-logos",
}, widget="image-carousel")
CSS = """<style>
.upv-hl{display:inline-block;background:rgba(38,38,38,.75);padding:.08em .18em;margin-left:-.18em;margin-top:.18em}
.upv-nowrap{white-space:nowrap}
.upv-logos .swiper-slide{display:flex;align-items:center;justify-content:center;height:72px}
.upv-logos .swiper-slide-image{height:52px!important;width:auto!important;max-width:100%;object-fit:contain}
.upv-logos .swiper-wrapper{transition-timing-function:linear!important}
</style>"""
css_widget = el("widget", {"html": CSS, "_title": "UPVISION štýly (nemazať)"}, widget="html")
hero = container([
    css_widget,
    hero_title,
    container([hero_left, hero_right], direction="row", gap=80, justify="space-between", align="flex-end",
              extra={"margin": {"unit":"px","top":"40","right":"0","bottom":"0","left":"0","isLinked":False}}),
    grid(stat_cards, 4, 2, 1, extra={"margin": {"unit":"px","top":"80","right":"0","bottom":"0","left":"0","isLinked":False}}),
    text("<p>Bratislava a Senica · od roku 2015 · Slovensko, Česko, Chorvátsko · Google Partner · marketing aj vývoj v jednom tíme</p>",
         color=MFG_D, size=14, extra={"_margin": {"unit":"px","top":"24","right":"0","bottom":"0","left":"0","isLinked":False}}),
    logo_carousel,
], bg=DARK, pad=box(64, 32, 0, 32), pad_m=box(48, 20, 0, 20), boxed=True, inner=False, extra={
    "html_tag": "section", "_title": "Hero",
    "background_background": "video",
    "background_video_link": asset("hero/home-hero-seamless.mp4"),
    "background_video_fallback": {"url": asset("hero/home-hero-poster.jpg"), "id": "", "source": "library"},
    "background_play_on_mobile": "yes", "background_play_once": "",
    "background_overlay_background": "gradient", "background_overlay_color": "rgba(23,23,23,0.94)", "background_overlay_color_stop": px(0, "%"),
    "background_overlay_color_b": "rgba(23,23,23,0.3)", "background_overlay_color_b_stop": px(100, "%"),
    "background_overlay_gradient_type": "linear", "background_overlay_gradient_angle": px(90, "deg"),
    "background_overlay_opacity": px(1),
})
content.append(hero)

# 2 REFERENCES -------------------------------------------------------
refs = [
 ("Deutsche Telekom","Web a integrácia","Komplexné online riešenie prepája vizuálne príťažlivý web s HR CRM systémom Datacruit – od štruktúry a dizajnu cez WordPress až po API integráciu.",None,None,"wf/reference_telekom_wide.webp","webova-platforma-s-integraciou-hr-systemu-pre-dtse"),
 ("Finanzpartner","Webstránka","Webová aplikácia ePodpis pre Finanzpartner zjednodušuje a digitalizuje celý proces uzatvárania zmlúv vo finančnom sprostredkovaní.",None,None,"refs/ref-4406858c99-wide.webp","webova-aplikacia-epodpis-pre-finanzpartner"),
 ("SLNCO","Získavanie dopytov","Prémiová fotovoltika si zaslúži prémiový marketing. Pre SLNCO sme vybudovali lead generation, ktorý hovorí jazykom regiónu. Doslova.","160+","leadov mesačne","refs/ref-slnco-wide-16x9.webp","generovanie-leadov-pre-slnco-sk"),
 ("Syngenta","Sociálne siete","Social media marketing pre popredného svetového producenta prípravkov na ochranu rastlín a osív. Syngenta potrebovala posilniť svoju online komunikáciu na českom a slovenskom trhu. Cieľom bolo zvýšiť povedomie o značke, zlepšiť interakciu so zákazníkmi a efektívne propagovať dôležité kampane prostredníctvom Facebook reklám a optimalizovaného obsahu.","6,5 mil.+","impresií ročne","refs/ref-c9ab6fbb03-wide.webp","sprava-socials-pre-svetoveho-producenta-pripravkov-na-ochranu-rastlin"),
 ("Schweppes","Kampaň a web","Sezónna TMA kampaň prepája nákup produktov Schweppes s letnou súťažou, hudobným zážitkom a gastro prevádzkami.",None,None,"wf/reference_schweppes_wide.webp","namiesali-sme-zazitok-pre-schweppes-behind-the-tma-campaign"),
]
def ref_card(r):
    client, cat, summ, stat, statl, img, slug = r
    body = [text(f"<p>{cat}</p>", color=MFG_D, size=12),
            heading(client, tag="h3", size=30, size_m=24, weight="600", lh=1.2, color=FG_D),
            text(f"<p>{summ}</p>", color=MFG_D, size=14)]
    if stat:
        body.append(container([heading(stat, tag="p", size=30, size_m=30, weight="600", lh=1, color=FG_D),
                               text(f"<p>{statl}</p>", color=MFG_D, size=14)], gap=12, bg=MUTED_D, pad=box(20)))
    body.append(button("Pozrieť referenciu", f"/referencia/{slug}/", style="outline", tone="dark"))
    return container([image(asset(img), f"Referencia {client}", width=100),
                      container(body, gap=16, pad=box(32), pad_m=box(24))], bg=DARK, extra={"border_border": "solid", "border_width": box(1), "border_color": BORDER_D})
content.append(section([
    section_header("Referencie", "Výsledky, ktoré vieme ukázať aj s menom klienta",
                   "Každé číslo na tomto webe pochádza z kampane, ktorú sme sami nastavili a riadime. Žiadne priemery za celú agentúru.",
                   button("Všetky prípadové štúdie", "/referencie", style="link", tone="dark"), tone="dark"),
    grid([ref_card(r) for r in refs[:2]], 2, 2, 1),
    grid([ref_card(r) for r in refs[2:]], 3, 2, 1, extra={"margin": {"unit":"px","top":"12","right":"0","bottom":"0","left":"0","isLinked":False}}),
], "dark", title="Referencie"))

# 3 WHY --------------------------------------------------------------
reasons = [("fas fa-chart-line","Výsledky v objednávkach, nie v klikoch","Kampane riadime podľa ROAS, PNO a počtu dopytov. V reporte vidíte, čo vám priniesla každá investovaná suma."),
 ("fas fa-film","Video, ktoré si ľudia pozrú","Reels a video reklamy natáčame a strihame sami. Celkový dosah 12 videí: 1 136 834."),
 ("fas fa-handshake","Korporátna skúsenosť, priamy kontakt","Robili sme pre Deutsche Telekom aj Syngentu, no s vaším projektom hovoríte priamo so zakladateľom Jánom Májekom."),
 ("fas fa-layer-group","Marketing aj vývoj v jednom tíme","Reklamu, web aj meranie robí ten istý tím, takže reklama, web a dáta fungujú ako jeden systém.")]
who_owner = container([
    eyebrow("Majitelia a konatelia firiem"),
    heading("Marketing vám berie čas aj peniaze a nevidíte, čo prináša.", tag="p", size=24, size_m=22, weight="600", lh=1.35, color=FG_D),
    text("<p>Jeden tím namiesto piatich dodávateľov: stratégia, kanály, produkcia, reklamy a nastavené procesy. Jeden mesačný report v eurách.</p>", color=MFG_D, size=16),
    container([button("Bezplatný marketingový audit", "#audit"),
               button("Ako funguje kompletný marketing na kľúč", "/riesenia/kompletny-marketing-na-kluc", style="link", tone="dark")],
              direction="row", gap=24, align="center", wrap=True, extra={"flex_direction_mobile": "row", "margin": {"unit":"px","top":"16","right":"0","bottom":"0","left":"0","isLinked":False}}),
], gap=16, bg=DARK, pad=box(40), pad_m=box(28))
who_cmo = container([
    eyebrow("Marketingoví riaditelia"),
    heading("Máte stratégiu, chýbajú ruky, produkcia a čísla pre vedenie.", tag="p", size=24, size_m=22, weight="600", lh=1.35, color=FG_L),
    text("<p>Výkonnostný tím pre PPC, video a web, ktorý pracuje podľa vašej stratégie. Reporty, ktoré obhájite pred vedením.</p>", color=MFG_L, size=16),
    container([button("Dohodnúť hovor so špecialistom", "/pre-marketingovych-riaditelov", style="link", tone="light")],
              extra={"margin": {"unit":"px","top":"16","right":"0","bottom":"0","left":"0","isLinked":False}}),
], gap=16, bg=WHITE, pad=box(40), pad_m=box(28))
content.append(section([
    section_header("Prečo UPVISION", "Prečo si nás vyberajú veľké značky aj rodinné firmy",
                   "Ako online marketingová agentúra za vás prevezmeme celý marketing: stratégiu, výber kanálov, procesy medzi marketingom a obchodom, produkciu aj reklamy. Vy sledujete jedno číslo: koľko objednávok a dopytov marketing priniesol.", tone="light"),
    grid([container([icon_box(i, t, d, "light")], bg=WHITE, pad=box(28)) for i, t, d in reasons], 4, 2, 1),
    heading("S kým spolupracujeme", tag="h3", size=30, size_m=24, weight="600", lh=1.25,
            extra={"_margin": {"unit":"px","top":"80","right":"0","bottom":"32","left":"0","isLinked":False}}),
    grid([who_owner, who_cmo], 2, 2, 1),
], "light", title="Prečo UPVISION"))

# 4 SERVICES ---------------------------------------------------------
groups = [("Získajte zákazníkov", [("fas fa-bullseye","PPC reklama","Google Ads · Meta Ads · ChatGPT Ads","ppc-reklama"),
                                   ("fas fa-search","SEO a AI vyhľadávanie","SEO audit · Technické a obsahové SEO · Linkbuilding · GEO","seo"),
                                   ("fas fa-bullhorn","Sociálne siete a video","Správa sietí · Video reklamy a Reels · Foto a video · Copywriting","socialne-siete")]),
          ("Vybudujte základ", [("fas fa-globe","Weby a e-shopy","Tvorba webov · E-shopy · UX/UI · Vstupné stránky · Integrácie a API","weby-a-eshopy"),
                                ("fas fa-palette","Branding a kreatíva","Stratégia značky · Logo a identita · Grafický dizajn · Kampane","branding")]),
          ("Rastite efektívnejšie", [("fas fa-robot","AI a automatizácia","Analýza procesov · AI asistenti · Automatizácia · AI školenia","ai-riesenia"),
                                     ("fas fa-chart-bar","Analytika a meranie","GA4 a konverzie · Server-side tracking · Reporting","analytika")])]
svc_rows = []
for gname, areas in groups:
    cards = [container([icon_box(i, n, s, "light", link=f"/sluzby/{slug}/", icon_size=28, extra={"icon_space": px(28)})],
                       bg="#FAFAFA", pad=box(28), extra={"min_height": px(230)}) for i, n, s, slug in areas]
    svc_rows.append(container([
        container([heading(gname, tag="h3", size=20, size_m=20, weight="500", lh=1.35)], extra={"width": px(220, "px"), "width_mobile": px(100, "%"), "_flex_size": "none", "_flex_size_mobile": "none", "padding": box(28, 0, 0, 0)}),
        container([grid(cards, len(areas), len(areas), 1)], extra={"_flex_size": "grow"}),
    ], direction="row", gap=32, gap_m=20, extra={"margin": {"unit":"px","top":"0","right":"0","bottom":"48","left":"0","isLinked":False}}))
content.append(section([
    section_header("Služby", "Čo pre vás urobí naša online marketingová agentúra",
                   "Začíname tým, čo potrebujete dosiahnuť. Služby potom skladáme tak, aby sa navzájom posilňovali.",
                   button("Všetky služby", "/sluzby", style="link", tone="light"), tone="light"),
    *svc_rows,
], "white", title="Služby"))

# 5 SOLUTIONS (nested tabs) ------------------------------------------
sols = [
 ("viac-predajov-z-eshopu","Viac predajov z e-shopu","Produktové kampane riadime podľa marží a návratnosti a napojíme ich na rýchly e-shop, ktorý návštevu premení na nákup.",["Google Shopping","Meta Ads","Rýchly e-shop","Objednávka"],"1 166 %","priemerný mesačný ROAS pre Annemarie Börlind","eshop"),
 ("viac-dopytov","Viac dopytov od zákazníkov","Kampane na Googli a sociálnych sieťach privedú ľudí na vstupnú stránku, ktorá z návštevy spraví dopyt. Každý dopyt zmeriame.",["Google Ads","Meta Ads","Vstupná stránka","Dopyt"],"190+","dopytov mesačne pre Markízy","dopyty"),
 ("prva-strana-na-googli","Prvá strana na Googli","Spojíme SEO, obsah a Google Ads, aby vás zákazníci našli platene aj organicky, a pripravíme web aj na odporúčania AI asistentov.",["SEO audit","Obsah","Linkbuilding","Top pozície"],"SEO","a správa korporátneho webu pre Syngentu","google"),
 ("silna-znacka","Silná a známa značka","Stratégia značky, identita a video kampane, vďaka ktorým si vás ľudia zapamätajú ešte predtým, než budú nakupovať.",["Stratégia","Identita","Video a Reels","Povedomie"],"1 136 834","celkový dosah 12 videí","znacka"),
 ("novy-web-alebo-eshop","Nový web alebo e-shop","Navrhneme a postavíme rýchly web alebo e-shop napojený na vaše systémy, pripravený na reklamu, SEO aj meranie od prvého dňa.",["UX/UI","Vývoj","Integrácie","Spustenie"],"53 295","reakcií kandidátov cez job portál LUGERA","web"),
 ("firma-s-ai","Firma s AI","Zmapujeme procesy, nasadíme AI asistentov a automatizácie a naučíme váš tím s nimi pracovať.",["Analýza procesov","AI asistenti","Automatizácia","Úspora času"],"AI","na bezplatnom audite ukážeme, kde AI ušetrí čas","ai"),
 ("kompletny-marketing-na-kluc","Kompletný marketing na kľúč","Prevezmeme stratégiu, výber kanálov, procesy medzi marketingom a obchodom, produkciu aj reklamy. Vy dostanete jeden report mesačne.",["Stratégia","Kanály","Procesy","Produkcia a reklama"],"1 dodávateľ",None,None),
]
tab_items, tab_panes = [], []
for slug, short, lead, chain, stat, statl, photo in sols:
    tid = uid()
    tab_items.append({"tab_title": short, "_id": tid})
    icons = ["fas fa-bullseye", "fas fa-layer-group", "fas fa-bolt", "fas fa-check"]
    chain_list = el("widget", {"icon_list": [{"text": c, "selected_icon": {"value": icons[i], "library": "fa-solid"}, "_id": uid()} for i, c in enumerate(chain)],
                               "view": "traditional", "icon_color": RED, "text_color": FG_D, "icon_size": px(18), "text_indent": px(12), "space_between": px(18),
                               **typo("icon_", 14, "500", 1.4)}, widget="icon-list")
    if statl:
        label = text(f"<p>{statl}</p>", color=MFG_D, size=14)
    else:
        label = text('<p>„Zaujali nás ich skúsenosti z mnohých oblastí a široký rozsah služieb.“<br>Barbora Kalčoková, Head of Marketing, Gepard Finance<br><small>Overená recenzia na Clutch</small></p>', color=MFG_D, size=14)
    pane_extra = {"min_height": px(520), "_title": short}
    if photo:
        pane_extra.update({"background_background": "classic", "background_color": DARK,
                           "background_image": {"url": asset(f"solutions/solution-photo-{photo}.webp"), "id": "", "source": "library"},
                           "background_position": "center center", "background_size": "cover",
                           "background_overlay_background": "gradient", "background_overlay_color": "rgba(23,23,23,0.9)",
                           "background_overlay_color_b": "rgba(23,23,23,0.45)", "background_overlay_gradient_angle": px(90, "deg"),
                           "background_overlay_opacity": px(1)})
    else:
        pane_extra.update({"background_background": "classic", "background_color": DARK})
    tab_panes.append(container([
        container([heading(short, tag="h3", size=36, size_m=30, weight="600", lh=1.2, color=FG_D),
                   text(f"<p>{lead}</p>", color=MFG_D, size=16),
                   chain_list], gap=24, pad=box(48), pad_m=box(24)),
        container([heading(stat, tag="p", size=60, size_m=44, weight="600", lh=1, color=FG_D), label,
                   button("Celé riešenie", f"/riesenia/{slug}/", style="outline", tone="dark")],
                  gap=12, bg="rgba(38,38,38,0.75)", pad=box(32, 48), pad_m=box(24), extra={"margin": {"unit":"px","top":"auto","right":"0","bottom":"0","left":"0","isLinked":False}}),
    ], justify="space-between", extra=pane_extra))
tabs = el("widget", {
    "tabs": tab_items, "tabs_direction": "inline-start", "tabs_direction_mobile": "block-start", "tabs_justify_vertical": "start",
    "tabs_width": px(40, "%"), "title_alignment": "start", "tabs_title_space_between": px(0), "tabs_title_spacing": px(0),
    "title_typography_typography": "custom", "title_typography_font_family": FONT, "title_typography_font_size": px(18), "title_typography_font_weight": "500",
    "tabs_title_background_color_background": "classic", "tabs_title_background_color_color": LIGHT,
    "tabs_title_background_color_hover_background": "classic", "tabs_title_background_color_hover_color": MUTED_L,
    "tabs_title_background_color_active_background": "classic", "tabs_title_background_color_active_color": "#EBEBEB",
    "title_text_color": FG_L, "title_text_color_hover": FG_L, "title_text_color_active": FG_L,
    "tabs_title_border_radius": box(0), "padding": box(26, 24),
    "box_background_color_background": "classic", "box_background_color_color": DARK, "box_border_radius": box(0), "box_padding": box(0),
}, elements=tab_panes, widget="nested-tabs")
content.append(section([
    container([eyebrow("Riešenia"),
               heading('S čím vám pomôžeme? Vy poviete cieľ, <strong style="color:#EC1B35">my postavíme cestu.</strong>'),
               text("<p>Žiadne univerzálne balíčky. Každé riešenie skladáme podľa toho, čo má vašej firme priniesť.</p>", size=16,
                    extra={"_margin": {"unit":"px","top":"20","right":"0","bottom":"0","left":"0","isLinked":False}})],
              extra={"width": px(70, "%"), "width_mobile": px(100, "%"), "margin": {"unit":"px","top":"0","right":"0","bottom":"48","left":"0","isLinked":False}}),
    tabs,
    button("Všetky riešenia", "/riesenia", style="link", tone="light", extra={"_margin": {"unit":"px","top":"16","right":"0","bottom":"0","left":"0","isLinked":False}}),
], "white", title="Riešenia"))

# 6 INDUSTRIES -------------------------------------------------------
inds = [("fotovoltika","fas fa-sun","Fotovoltika","Kampane cielené na ľudí, ktorí naozaj plánujú inštaláciu, a meranie, ktoré ukáže, čo prináša zákazky."),
 ("pergoly","fas fa-tree","Zimné záhrady a pergoly","Kampane pripravíme vopred a rozpočet presúvame podľa sezóny, aby ste boli vidieť práve vtedy, keď ľudia vyberajú."),
 ("eshopy","fas fa-shopping-cart","E-shopy","Produktové kampane riadime podľa marží a návratnosti a e-shop upravíme tak, aby lepšie predával."),
 ("salony","fas fa-magic","Salóny a kliniky","Lokálne kampane na Googli a Instagrame a profil, vďaka ktorému si vás ľudia z okolia vyberú."),
 ("b2b","fas fa-industry","Výrobné a B2B firmy","Oslovíme ľudí, ktorí o nákupe rozhodujú, a postupne v nich budujeme dôveru až po dopyt."),
 ("nabor","fas fa-user-plus","Nábor zamestnancov","Kariérny web a náborové kampane na sociálnych sieťach, ktoré oslovia aj ľudí, čo prácu aktívne nehľadajú.")]
from urllib.parse import quote
ind_cards = []
for f, ic, name, desc in inds:
    ind_cards.append(container([
        icon_box(ic, name, desc, "dark", stacked=True, icon_size=20, desc_size=14, extra={"description_color": "rgba(250,250,250,0.85)"}),
        text('<p><strong>Chcem návrh pre toto odvetvie →</strong></p>', color=FG_D, size=14),
    ], justify="space-between", pad=box(28), extra={
        "html_tag": "a", "link": {"url": f"/kontakt?odvetvie={quote(name)}", "is_external": "", "nofollow": ""},
        "min_height": px(320), "background_background": "classic", "background_color": DARK,
        "background_image": {"url": asset(f"industries/industry-{f}.webp"), "id": "", "source": "library"},
        "background_position": "center center", "background_size": "cover",
        "background_overlay_background": "gradient", "background_overlay_color": "rgba(23,23,23,0.78)",
        "background_overlay_color_b": "rgba(23,23,23,0.12)", "background_overlay_gradient_angle": px(0, "deg"),
        "background_overlay_opacity": px(1)}))
content.append(section([
    container([
        container([eyebrow("Odvetvia"), heading("Vaše odvetvie poznáme zvnútra"),
                   text("<p>V týchto oblastiach máme najviac skúseností a výsledkov. Kliknite na svoje odvetvie a pripravíme vám návrh na mieru.</p>", size=18),
                   button("Bezplatný marketingový audit", "#audit"),
                   text('<p>Vaše odvetvie tu nie je? <a href="/kontakt" style="color:#161616;text-decoration:underline">Napíšte nám aj tak.</a></p>', size=14)],
                  gap=20, extra={"width": px(340, "px"), "width_mobile": px(100, "%"), "_flex_size": "none", "_flex_size_mobile": "none"}),
        container([grid(ind_cards, 3, 2, 1)], extra={"_flex_size": "grow"}),
    ], direction="row", gap=48),
], "surface", title="Odvetvia"))

# 7 TESTIMONIALS -----------------------------------------------------
quotes = [("PPC kampaň bola veľmi úspešná. Počet dopytov stúpol o 400 %. Kvalita dopytov je tiež veľmi dobrá.","Barbora Kalčoková","Head of Marketing, Gepard Finance"),
          ("Dopyt nám stúpol o 50 %. Spolupráca bola rýchla a transparentná.","Matej Kratochvíl","CEO, Fashion Sound"),
          ("Vždy splnili, čo sľúbili, a vďaka tomu sme si vybudovali úprimný pracovný vzťah.","Peter Drinka","riaditeľ, Maslen")]
qcards = [container([
    text(f"<p>„{q}“</p>", color=FG_D, size=18, weight="500", lh=1.6),
    container([heading(n, tag="p", size=16, size_m=16, weight="600", lh=1.3, color=FG_D),
               text(f"<p>{r}</p>", color=MFG_D, size=14),
               text("<p>Overená recenzia na Clutch</p>", color=MFG_D, size=12)], gap=4),
], justify="space-between", gap=24, bg="rgba(38,38,38,0.75)", pad=box(32), pad_m=box(24)) for q, n, r in quotes]
content.append(section([
    grid(qcards, 3, 2, 1),
    container([text("<p>Clutch 4,8 / 5 z 8 overených recenzií</p>", color=MFG_D, size=14),
               button("Všetky recenzie na Clutch", CLUTCH, style="link", tone="dark", extra={"link": {"url": CLUTCH, "is_external": "on", "nofollow": ""}})],
              direction="row", gap=16, align="center", wrap=True, extra={"flex_direction_mobile": "row", "margin": {"unit":"px","top":"32","right":"0","bottom":"0","left":"0","isLinked":False}}),
], "soft", title="Recenzie"))

# 8 PROCESS ----------------------------------------------------------
steps = [("Do 24 hodín sa ozveme","a dohodneme krátky hovor."),("Pozrieme sa na vaše čísla","Účty, web a meranie."),
         ("Navrhneme riešenie a cenu","Ponuku pošleme až keď je jasné, čo vám prinesie."),("Spustíme a meriame","Výsledky vám pravidelne reportujeme v eurách.")]
step_cards = [container([
    heading(f"{i+1:02d}", tag="p", size=16, size_m=16, weight="600", lh=1, color=WHITE if i == 0 else FG_L,
            extra={"_element_width": "auto", "_background_background": "classic", "_background_color": RED if i == 0 else WHITE,
                   "_padding": box(16), "_border_border": "solid", "_border_width": box(1), "_border_color": RED if i == 0 else BORDER_L}),
    heading(t, tag="h3", size=18, size_m=18, weight="600", lh=1.35, extra={"_margin": {"unit":"px","top":"20","right":"0","bottom":"0","left":"0","isLinked":False}}),
    text(f"<p>{d}</p>", size=14),
], gap=12, extra={"border_border": "solid", "border_width": {"unit":"px","top":"2","right":"0","bottom":"0","left":"0","isLinked":False},
                  "border_color": RED if i == 0 else BORDER_L, "padding": box(28, 0, 0, 0)}) for i, (t, d) in enumerate(steps)]
content.append(section([
    section_header("Ako spolupracujeme", "Od prvého telefonátu k spusteným kampaniam", tone="light"),
    grid(step_cards, 4, 2, 1, gap=24),
], "light", title="Ako spolupracujeme"))

# 9 VIDEOS -----------------------------------------------------------
vids = [("OKMONT","214 624","333 293","wf/2197531189f6f451c9fff2c0542d15e3.jpg","reklama-okmont-vyska"),
        ("Annemarie Börlind","102 400","306 402","wf/8cf9cbf9338cd1ee9943236fd5756a34.jpg","reklama-annemarie-borlind-makeup"),
        ("Akupiercing","187 122","409 873","wf/a1b7ae87b54e2b3135ef5b39cb99fffe.jpg","reklama-akupiercing"),
        ("ZIZA","51 879","93 456","wf/0faad2027fe040bbfd035c44a45f6054.jpg","reklama-ziza"),
        ("Proktovena","112 689","232 986","wf/612e9b984c8ea37b33d97aca81e5c152.jpg","reklama-proktovena-1")]
vcards = [container([
    el("widget", {"video_type": "hosted", "insert_url": "yes", "external_url": {"url": asset(f"videos/{v}.mp4"), "is_external": "", "nofollow": ""},
                  "aspect_ratio": "916", "controls": "yes", "show_image_overlay": "yes",
                  "image_overlay": {"url": asset(cover), "id": "", "alt": f"Video reklama {c}", "source": "library"},
                  "image_overlay_size": "full", "lightbox": "", "play_icon_color": WHITE,
                  "_background_background": "classic", "_background_color": "#0E0E0E"}, widget="video"),
    container([heading(c, tag="h3", size=18, size_m=16, weight="600", lh=1.3, color=FG_D),
               text(f'<p><span style="color:#A4A4A4;font-size:12px">Dosah</span><br><span style="color:#FAFAFA;font-size:20px;font-weight:500">{r}</span></p>', color=MFG_D, size=14),
               text(f'<p><span style="color:#A4A4A4;font-size:12px">Impresie</span><br><span style="color:#FAFAFA;font-size:20px;font-weight:500">{im}</span></p>', color=MFG_D, size=14)],
              gap=8, bg=MUTED_D, pad=box(20)),
]) for c, r, im, cover, v in vids]
content.append(section([
    section_header("Video reklamy a Reels", 'Videá, ktoré si ľudia naozaj pozrú. Celkový dosah 12 videí: <span class="upv-nowrap" style="color:#EC1B35;font-weight:700">1 136 834</span>',
                   action=button("Všetky video reklamy", "/reklamy", style="link", tone="dark"), tone="dark"),
    grid(vcards, 5, 3, 2),
], "deep", title="Video reklamy"))

# 10 TIPS ------------------------------------------------------------
posts = el("widget", {"_skin": "classic", "classic_columns": "1", "classic_posts_per_page": 1, "classic_thumbnail": "top",
                      "classic_image_size": "large", "classic_masonry": "", "classic_show_excerpt": "yes", "classic_excerpt_length": 30,
                      "classic_meta_data": ["date"], "classic_read_more_text": "Čítať článok", "posts_post_type": "post",
                      "classic_title_color": FG_L, "_background_background": "classic", "_background_color": WHITE, "_padding": box(0)}, widget="posts")
faq_card = container([
    icon_box("fas fa-question-circle", "Koľko stojí PPC reklama a za ako dlho prinesie výsledky?",
             "Odpovede na časté otázky o PPC reklame, Googli, sociálnych sieťach, remarketingu a meraní výsledkov.", "light",
             title_size=18, stacked=True, icon_size=20, link="/tipy/caste-otazky"),
], bg=WHITE, pad=box(28))
content.append(section([
    section_header("Tipy", "Tipy na online marketing z našej praxe", action=button("Všetky tipy", "/tipy", style="link", tone="light"), tone="light"),
    container([container([posts], extra={"width": px(58, "%"), "width_mobile": px(100, "%")}),
               container([faq_card], extra={"_flex_size": "grow"})], direction="row", gap=12),
], "surface", title="Tipy"))

# 11 AUDIT + FORM ----------------------------------------------------
audit_pts = [("Stratégia:","komu predávate, s akým odkazom a ako sa odlišujete"),
             ("Kanály a rozpočet:","Google Ads, Meta, SEO, video. Ktoré zarábajú a ktoré len míňajú"),
             ("Meranie:","či GA4 a reklamné účty správne zapíšu objednávky a dopyty"),
             ("Proces od dopytu k obchodu:","kam dopyty padajú a ako rýchlo sa obchod ozve"),
             ("Web:","či z návštevy spraví objednávku alebo dopyt")]
pts = [container([heading(f"{i+1:02d}", tag="span", size=14, size_m=14, weight="600", lh=1.6, color=RED, extra={"_element_width": "auto"}),
                  text(f'<p><strong style="color:#FAFAFA">{l}</strong> {t}</p>', color=MFG_D, size=16)],
                 direction="row", gap=16, bg="rgba(38,38,38,0.5)", pad=box(16), extra={"flex_direction_mobile": "row", "flex_wrap": "nowrap"})
       for i, (l, t) in enumerate(audit_pts)]
def ff(fid, ftype, label, required=False, width="100", **kw):
    d = {"_id": uid(), "custom_id": fid, "field_type": ftype, "field_label": label, "placeholder": kw.pop("placeholder", ""),
         "required": "true" if required else "", "width": width}
    d.update(kw); return d
form = el("widget", {
    "form_name": "Bezplatný audit",
    "form_fields": [ff("name","text","Meno",True,"50"), ff("email","email","E-mail",True,"50"),
                    ff("phone","tel","Telefón",False,"50"), ff("web","text","Adresa webu",False,"50",placeholder="www.vasafirma.sk"),
                    ff("message","textarea","Čo vás na marketingu dnes najviac trápi? (nepovinné)",False,"100",rows=4),
                    ff("consent","acceptance","",True,"100",acceptance_text='<a href="/informacna-povinnost-gdpr" target="_blank">Súhlasím so spracovaním osobných údajov na účely odpovede na dopyt.</a>'),
                    ff("fax","honeypot","",False,"100")],
    "input_size": "md", "show_labels": "yes", "mark_required": "",
    "button_text": "Chcem bezplatný audit", "button_size": "md", "button_align": "start",
    "submit_actions": ["email"], "email_to": "jan.majek@upvision.sk",
    "email_subject": "Nový dopyt: bezplatný audit (upvision.sk)", "email_content": "[all-fields]",
    "email_from_name": "UPVISION web", "email_reply_to": "[field id=\"email\"]",
    "success_message": "Správa odoslaná. Ďakujeme!", "error_message": "Správu sa nepodarilo odoslať. Skúste to znova alebo nám zavolajte.",
    "required_field_message": "Toto pole je povinné.", "invalid_message": "Skontrolujte, prosím, zadané údaje.",
    "column_gap": px(16), "row_gap": px(20), "label_spacing": px(8), "label_color": MFG_D,
    **typo("label_", 14, "500", 1.4), "field_text_color": FG_L, "field_background_color": WHITE, "field_border_color": BORDER_L,
    "field_border_radius": box(0), **typo("field_", 15, "400", 1.4),
    "button_background_color": RED, "button_text_color": WHITE, "button_background_hover_color": RED_H, "button_border_radius": box(0),
    **typo("button_", 14, "600", 1.25), "button_text_padding": box(14, 22),
    "html_color": MFG_D,
}, widget="form")
content.append(section([
    container([
        container([eyebrow("Zadarmo"), heading("Bezplatný marketingový audit vašej firmy", color=FG_D),
                   text("<p>Prejdeme váš marketing od stratégie po poslednú reklamu a ukážeme vám, kde strácate peniaze a dopyty. Na stretnutí dostanete zoznam konkrétnych krokov zoradených podľa dopadu. Audit robí senior špecialista spolu so zakladateľom, nie automat.</p>", color=MFG_D, size=18),
                   container(pts, gap=12, extra={"margin": {"unit":"px","top":"20","right":"0","bottom":"0","left":"0","isLinked":False}}),
                   text("<p>Termín stretnutia dohodneme pri prvom telefonáte, osobne v Senici alebo online.</p>", color=MFG_D, size=14)],
                  gap=20, width=47, width_m=100),
        container([heading("Chcem bezplatný audit", tag="h3", size=30, size_m=24, weight="600", lh=1.25, color=FG_D,
                           extra={"_margin": {"unit":"px","top":"0","right":"0","bottom":"12","left":"0","isLinked":False}}),
                   form,
                   text("<p>Ozveme sa do 24 hodín. Do účtov nič nemeníme bez vášho súhlasu.</p>", color=MFG_D, size=14)],
                  gap=20, bg="rgba(38,38,38,0.5)", pad=box(40), pad_m=box(24), width=53, width_m=100, extra={"align_self": "flex-start"}),
    ], direction="row", gap=64, gap_m=48),
], "dark", anchor="audit", title="Bezplatný audit"))

# 12 MAP placeholder -------------------------------------------------
content.append(container([
    icon_box("fas fa-map-marker-alt", "Hurbanova 40/2941, 905 01 Senica", "Kancelária UPVISION v Senici", "light", title_size=18, icon_size=30,
             link="https://maps.google.com/?q=Hurbanova+40,+905+01+Senica", extra={"text_align": "center", "position": "top"}),
    button("Otvoriť v Google Mapách", "https://maps.google.com/?q=Hurbanova+40,+905+01+Senica", style="outline", tone="light",
           extra={"link": {"url": "https://maps.google.com/?q=Hurbanova+40,+905+01+Senica", "is_external": "on", "nofollow": ""}, "align": "center"}),
], gap=16, bg="#FAFAFA", pad=box(64, 20), align="center", justify="center", inner=False, extra={"min_height": px(320), "_title": "Mapa / adresa"}))

tpl = {"version": "0.4", "title": "UPVISION – Homepage (SK)", "type": "page",
       "page_settings": {"hide_title": "yes", "background_background": "classic", "background_color": LIGHT, "template": "elementor_header_footer"},
       "content": content}
out = sys.argv[1]
json.dump(tpl, open(out, "w"), ensure_ascii=False, indent=1)
print("ok", os.path.getsize(out))

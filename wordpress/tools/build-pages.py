"""Builds UPVISION subpages as Elementor (free) template JSONs, 1:1 with the Lovable routes.
Usage: python3 -I build-pages.py OUTDIR [slug ...]"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from upvlib import *

PAGES={}
def page(slug,title):
    def deco(fn): PAGES[slug]=(title,fn); return fn
    return deco

@page("pre-marketingovych-riaditelov","Pre marketingových riaditeľov")
def marketing_directors():
    pains=["Mám plán kampaní, ale nemám kto ho spraviť.","Vedenie chce čísla, ja mám impresie a kliky.",
           "Produkcia videa trvá týždne a cez tri dodávateľov.","Agentúra má na nás junior account manažéra."]
    rows=[("Výkon v PPC","Správa Google Ads a Meta Ads podľa vašich KPI","+440 % nákupov pre X-BIONIC","ppc-reklamy-pre-x-bionic"),
          ("Rýchlu produkciu","Foto, video a Reels vlastným tímom","Celkový dosah 12 videí: 1 136 834",None),
          ("Spoľahlivý web a integrácie","Weby a API prepojenia na CRM a HR systémy","Kariérny web s API na Datacruit pre DTSE","webova-platforma-s-integraciou-hr-systemu-pre-dtse"),
          ("Čísla pre vedenie","Meranie v GA4 a dashboard v Looker Studio s ROAS, PNO a tržbami","Dashboard pre X-BIONIC","ppc-reklamy-pre-x-bionic"),
          ("Obsah a sociálne siete","Obsahový plán, správa a reklama","6,5 mil.+ impresií ročne pre Syngentu","sprava-socials-pre-svetoveho-producenta-pripravkov-na-ochranu-rastlin")]
    coop=["Prevezmeme brief a KPI, nie stratégiu. Rozhodnutia zostávajú u vás.","Jeden senior kontakt a priama linka na zakladateľa Jána Májeka.",
          "Reporty vo vašom formáte, pripravené tak, aby ste ich mohli poslať vedeniu.","Účty a dáta sú vaše od prvého dňa.",
          "Pracujeme podľa vašich brand manuálov a schvaľovacích procesov."]
    cols=["Čo potrebujete","Čo robíme","Dôkaz"]
    def row(need,work,proof,ref):
        pr=(f'<a class="upv-dproof" href="/referencia/{ref}/">{proof}{icon("ArrowUpRight")}</a>' if ref else f'<p class="upv-dproof">{proof}</p>')
        return (f'<li class="upv-drow"><div><p class="upv-dlbl">{cols[0]}</p><h3>{need}</h3></div>'
                f'<div><p class="upv-dlbl">{cols[1]}</p><p class="upv-dwork">{work}</p></div><div><p class="upv-dlbl">{cols[2]}</p>{pr}</div></li>')
    table=('<div class="upv-dhead" aria-hidden="true">'+"".join(f"<p>{c}</p>" for c in cols)+'</div><ul class="upv-dlist">'+"".join(row(*r) for r in rows)+'</ul>')
    return [
        page_hero([("Pre marketingových riaditeľov",None)],["Stratégiu máte."],"My dodáme výkon.",
                  "Outsourcing marketingu pre marketingových riaditeľov, ktorým chýbajú ruky, produkcia alebo čísla pre vedenie. PPC, video a weby robíme podľa vašej stratégie a vašich brand manuálov. Vy dostanete výsledky, ktoré obhájite pred predstavenstvom.",
                  actions=[B("Dohodnúť hovor so špecialistom","#hovor",lg=True),T("<p>Ozveme sa do 24 hodín.</p>",color=MFG_D,size=14,extra={"_element_width":"initial","_element_custom_width":px(100,"%")})]),
        logo_marquee(),
        section([sheader("Poznáte to?"),grid([T(f'<blockquote class="upv-quote">„{p}“</blockquote>',color=FG_L,size=20) for p in pains],4,2,1)],"white",title="Poznáte to?",cls="upv-page"),
        refs_section(cta="Všetky referencie"),
        section([sheader("Čo dostanete"),T(table,size=16,extra={"_title":"Tabuľka: čo dostanete"})],"surface",title="Čo dostanete",cls="upv-page"),
        section([sheader("Ako spolupracujeme s marketingovým tímom",tone="dark"),checklist(coop)],"dark",title="Spolupráca",cls="upv-page"),
        contact_section("Potrebujete posilu pre váš marketingový tím?","Napíšte, čo práve riešite. Do 24 hodín sa ozveme a na 30-minútovom hovore navrhneme, ako vám pomôžeme. Ak chcete, začneme bezplatným auditom PPC alebo merania.",
                        anchor="hovor",submit="Dohodnúť hovor so špecialistom"),
    ]

DATA=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..")
@page("informacna-povinnost-gdpr","Zásady ochrany osobných údajov")
def gdpr():
    return legal_page("GDPR",["Zásady ochrany osobných údajov"],json.load(open(os.path.join(DATA,"src/content/legal/gdpr.json"))))

@page("cookies","Cookies")
def cookies():
    btn=B("Nastavenia cookies","#nastavenia-cookies",style="outline",tone="light",icon=False,cls="upv-cookie-settings",extra={"_margin":mt(40)})
    wrap=con([btn],extra={"max_width":px(896),"margin":{"unit":"px","top":"0","right":"auto","bottom":"0","left":"auto","isLinked":False},"width":px(896,"px"),"width_tablet":px(100,"%"),"width_mobile":px(100,"%")})
    return legal_page("Cookies",["Cookies"],json.load(open(os.path.join(DATA,"wordpress/data/cookies.json"))),
                      lead="Čo ukladáme vo vašom prehliadači, čo meriame a ako to zmeníte.",after=[wrap])

@page("kontakt","Kontakt")
def kontakt():
    C=CONTACT
    avatar=T(f'<div class="upv-avatar"><div class="upv-avatar-img"><img src="{asset("wf/jan-majek-portrait.png")}" alt="Ján Májek"></div><div><h2>Ján Májek</h2><p>zakladateľ</p><p>Radšej telefonujete? Zavolajte mi priamo. Ak nedvíham, ozvem sa späť do 24 hodín.</p></div></div>')
    rows=T('<div class="upv-crows">'+contact_row("Phone","Zavolajte nám",C["phone"],C["phoneHref"])+contact_row("Mail","Napíšte e-mail",C["email"],"mailto:"+C["email"])
           +contact_row("MapPin","Kancelária","upvision.s.r.o., Hurbanova 40/2941, 905 01 Senica",C["maps"],wrap=True)+'</div>')
    bill=T('<div class="upv-bill"><h3>Fakturačné údaje</h3><address><p>upvision.s.r.o.</p><p>Šajdíkove Humence 844</p><p>906 07 Šajdíkove Humence</p></address>'
           '<dl><div><dt>IČO</dt><dd>48067989</dd></div><div><dt>DIČ</dt><dd>2120042111</dd></div><div><dt>IČ DPH</dt><dd>SK2120042111</dd></div></dl></div>',cls="upv-bill-w",extra={"_margin":mt(8)})
    left=con([avatar,rows,bill],g=40,w=None,cls="upv-contact-l upv-kontakt-l",extra={"_flex_size":"grow"})
    right=con([el("widget",{"html":lead_form("contact","Chcem bezplatný audit",note="Ozveme sa do 24 hodín v pracovný deň."),"_title":"Formulár kontakt (odosielanie doplníme)"},w="html")],
              bg="#FAFAFA",pad=box(40),pad_m=box(24),w=55,w_t=100,w_m=100,cls="upv-form-light",extra={"_flex_size":"none","align_self":"flex-start"})
    office=con([H("Kde nás nájdete?",color=FG_L),T("<p>Sme v Senici a stretneme sa kdekoľvek na Slovensku aj online. Pracujeme pre klientov zo Slovenska, Česka a Chorvátska.</p>",size=18,extra={"_margin":mt(20),"_max_width":px(576)}),
                T('<address class="upv-addr"><p>UPVISION – marketingová agentúra</p><p>Hurbanova 40/2941</p><p>905 01 Senica</p></address>')],w=None,extra={"_flex_size":"grow"})
    nav=con([B("Navigovať",C["maps"],style="outline",tone="light",ext=True,extra={"selected_icon":{"value":"fas fa-external-link-alt","library":"fa-solid"}})],w=None,extra={"_flex_size":"none"})
    cards=grid([icon_card('<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M11 20H2"/><path d="M11 4.562v16.157a1 1 0 0 0 1.242.97L19 20V5.562a2 2 0 0 0-1.515-1.94l-4-1A2 2 0 0 0 11 4.561z"/><path d="M11 4H8a2 2 0 0 0-2 2v14"/><path d="M14 12h.01"/><path d="M22 20h-3"/></svg>',"Ako sa k nám dostanete?","Využite prvý vchod do budovy zo strany kruhového objazdu. Naša kancelária sa nachádza na 3. poschodí. Na dverách nájdete označenie UPVISION, podľa ktorého nás jednoducho spoznáte."),
                 icon_card('<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M9 17V7h4a3 3 0 0 1 0 6H9"/></svg>',"Parkovanie a dostupnosť","Priamo pri budove máme k dispozícii vyhradené parkovacie miesta. Zaparkovať môžete aj v bezprostrednej blízkosti budovy alebo na parkoviskách pri predajniach Tesco a Kaufland v súlade s ich parkovacími podmienkami."),
                 icon_card('<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 2v4"/><path d="M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/><path d="M8 14h.01"/><path d="M12 14h.01"/><path d="M16 14h.01"/><path d="M8 18h.01"/><path d="M12 18h.01"/><path d="M16 18h.01"/></svg>',"Dohodnite si stretnutie","Hoci naša marketingová agentúra sídli v Senici, spolupracujeme s klientmi z celého Slovenska aj zahraničia. Stretnutie si s nami môžete dohodnúť osobne v našej kancelárii alebo online.")],3,1,1,extra={"margin":mt(48)})
    steps=[("Ozveme sa vám","Do 24 hodín vám zavoláme a prejdeme, čo potrebujete."),("Nezáväzné stretnutie","Osobne v našej kancelárii v Senici alebo online prejdeme vaše ciele a možnosti."),("Návrh riešenia","Pripravíme konkrétny návrh a cenovú ponuku. Bez záväzkov.")]
    last=section([H("Čo bude nasledovať?",color=FG_L,extra={"_margin":mb(40)}),process_steps(steps)],"white",title="Čo bude nasledovať?",cls="upv-page")
    last["settings"].update({"border_border":"solid","border_width":{"unit":"px","top":"1","right":"0","bottom":"0","left":"0","isLinked":False},"border_color":BORDER_L})
    return [
        page_hero([("Kontakt",None)],["Dohodnime si bezplatný audit"],"vášho marketingu","Napíšte nám, čo má marketing vašej firme priniesť. Do 24 hodín sa ozveme a dohodneme stretnutie osobne v Senici alebo online. Prvé stretnutie je zadarmo a bez záväzkov.",compact=True),
        section([con([left,right],d="row",d_t="column",g=64,g_t=48,g_m=48)],"white",title="Kontakt a formulár",cls="upv-page"),
        section([con([office,nav],d="row",d_t="column",g=64,g_t=32,g_m=32,justify="space-between",align="flex-end",extra={"flex_align_items_tablet":"flex-start","flex_align_items_mobile":"flex-start","margin":mb(40)}),
                 map_box(),cards],"surface",title="Kde nás nájdete",cls="upv-page"),
        last,
    ]

TEAM=[("Ján Májek","Zakladateľ a majiteľ, stratégia a obchod","jan-majek-portrait.png"),("Natália","Výkonná riaditeľka","1c090b31ad92bfae29644de1b862715b.webp"),
      ("Sophia","Sociálne siete a redakcia","82ec59e8549f6c9f3e7e42019ca94c46.webp"),("Alenka","Sociálne siete a reklamy","1629eb0f523d7a608d216c0d213488a6.webp"),
      ("Michal","Grafický dizajnér","a105f457222a2f58de6106b7d41d36b0.webp"),("Marek","Foto a video","53c388914a5784ea83cb341ed4738f83.webp"),
      ("Matúš","Programátor","5adf9396fb33862f68eff15f38ef0678.webp"),("Martin","Programátor","86ede6435fa3c2de1e343ad53d64adc7.webp")]
@page("o-nas","O nás")
def o_nas():
    principles=[("Začíname cieľom, nie službou.","Najprv pomenujeme, čo má marketing priniesť."),("Meriame v eurách.","Objednávky, dopyty a tržby, nie impresie."),
                ("Účty a dáta sú vaše.","Reklamné účty, GA4 aj web zostávajú na vašej firme."),("Jeden tím na všetko.","Marketing aj vývoj robí jeden tím, takže reklama, web a dáta fungujú ako jeden systém.")]
    team="".join(f'<figure><div class="upv-ti"><img src="{asset("wf/"+f)}" alt="{n}" loading="lazy"></div><figcaption><p class="upv-tn">{n}</p><p class="upv-tr">{r}</p></figcaption></figure>' for n,r,f in TEAM)
    quote=con([T("<p>„Staráme sa o projekty klientov s rovnakou vášňou ako o vlastnú firmu. Nech ide o jednorazovú kampaň alebo dlhodobú spoluprácu, každý projekt má jasné a merateľné ciele.“</p>",color=FG_L,size=24,m=20,weight="500",lh=1.375),
               T("<p>Ján Májek, zakladateľ UPVISION</p>",size=14,extra={"_margin":mt(16)})],bg=WHITE,pad=box(32),pad_m=box(24),w=50,w_t=100,w_m=100,extra={"html_tag":"figure"})
    kar=section([con([con([eyebrow("Kariéra",extra={"_margin":mb(8)}),H("Chcete robiť marketing, ktorý má výsledky?",color=FG_L),T("<p>Hľadáme ľudí, ktorí sa nevzdávajú pri prvom probléme a radi sa učia nové veci.</p>",extra={"_margin":mt(12)})],w=None,extra={"_flex_size":"grow"}),
                      con([B("Napíšte nám","/kontakt")],w=None,extra={"_flex_size":"none"})],d="row",d_t="column",g=32,align="center",justify="space-between",extra={"flex_align_items_tablet":"flex-start","flex_align_items_mobile":"flex-start"})],
                "surface",anchor="kariera",title="Kariéra",cls="upv-page")
    return [
        page_hero([("O nás",None)],["Veľké značky, malý tím,"],"priamy kontakt",
                  "UPVISION je online marketingová a IT agentúra z Bratislavy a Senice, ktorá funguje od roku 2015. Firmám na Slovensku, v Česku a Chorvátsku spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e-shopy, robíme SEO a nasadzujeme AI riešenia. Marketing aj vývoj robí jeden tím, takže reklama, web a dáta fungujú ako jeden systém.",
                  actions=[B("Bezplatný marketingový audit","/kontakt",lg=True),B("Spoznajte náš tím","#tim",style="outline",tone="dark",lg=True,icon=False)],
                  aside=[trust_badges()],children=[stats_row([("2015","na trhu od roku"),("SK · CZ · HR","klienti v troch krajinách"),("1 166 %","priemerný mesačný ROAS pre Annemarie Börlind"),("4,8","hodnotenie na Clutch")])]),
        section([sheader("Ľudia, ktorí stoja za výsledkami","Tím","Marketingoví špecialisti, PPC špecialisti, grafik, kameraman a programátori pod jednou strechou. Každý projekt má tím zostavený podľa toho, čo potrebuje, a jedného človeka, ktorý zaň zodpovedá.",tone="dark"),
                 T(f'<div class="upv-team">{team}</div>',extra={"_title":"Tím (fotky)"})],"dark",anchor="tim",title="Tím",cls="upv-page"),
        section([con([eyebrow("Náš príbeh"),H("Za každým projektom stojí zakladateľ",color=FG_L)],cls="upv-sh",extra={"margin":mb(24)}),
                 con([con([T("<p>Ján Májek založil UPVISION v roku 2015 a dodnes osobne vedie stratégiu pre klientov. Online marketingu sa venujeme od roku 2015 a máme za sebou projekty pre X-BIONIC, Schweppes a Deutsche Telekom Services Europe Slovakia. Keď s nami začnete spolupracovať, máte na neho priamy kontakt.</p>",size=18)],w=50,w_t=100,w_m=100),quote],d="row",d_t="column",g=56,g_t=32,g_m=32)],
                "light",title="Náš príbeh",cls="upv-page"),
        section([sheader("Ako pracujeme"),grid([T(f'<div class="upv-card50"><h3>{t}</h3><p>{d}</p></div>') for t,d in principles],4,2,1)],"white",title="Ako pracujeme",cls="upv-page"),
        kar,
        cta_band("Spoznajme sa osobne","Kancelária Hurbanova 40, Senica, alebo online. Prvé stretnutie je bezplatný audit vášho marketingu."),
    ]

@page("tipy","Tipy")
def tipy():
    faq=T(f'<a class="upv-faqlink" href="/tipy/caste-otazky"><span><b>Časté otázky</b><span>PPC reklama, Google, sociálne siete, remarketing a meranie výsledkov</span></span>{icon("ArrowUpRight")}</a>')
    faqsec=con([faq],bg=LIGHT,boxed=True,pad=box(80,32),pad_m=box(64,20),cls="upv-page upv-tone-light",extra={"html_tag":"section","_title":"Časté otázky"}); faqsec["isInner"]=False
    return [
        page_hero([("Tipy",None)],["Tipy na online marketing"],"z našej praxe","Praktické rady a novinky z online marketingu: PPC reklama, SEO, sociálne siete aj weby. Pomôžu vám rozhodovať sa rýchlejšie a investovať rozumnejšie."),
        section([SC("[upv_tips]","Články (automaticky z Články)")],"light",title="Články",cls="upv-page"),
        newsletter_banner(),
        faqsec,
    ]

@page("referencie","Referencie")
def referencie():
    facts=["1 166 % ROAS (Annemarie Börlind)","1 340+ dopytov pre SLNCO","+440 % nákupov pre X-BIONIC","Clutch 4,8 / 5"]
    fl="".join(f'<li>{"<span aria-hidden=\"true\">·</span>" if i else ""}<span>{f}</span></li>' for i,f in enumerate(facts))
    return [
        page_hero([("Referencie",None)],["Príbehy klientov."],"Každý s výsledkom.","Referencie marketingovej agentúry by mali ukázať výsledok, nie len logo. Preto pri každom projekte uvádzame, čo presne sme robili a čo to klientovi prinieslo.",
                  children=[T(f'<ul class="upv-facts">{fl}</ul>')]),
        logo_marquee(),
        section([SC("[upv_references]","Referencie (automaticky z Referencie)")],"light",title="Referencie",cls="upv-page"),
        quote_block(["leads","demand","promises","design","tasks","communication"]),
        cta_band("Chcete byť ďalší príbeh s číslami?","Na bezplatnom audite vám ukážeme, aký výsledok je reálny pre vašu firmu a rozpočet. Ozveme sa do 24 hodín."),
    ]

# ---------- Služby ----------
def find_area(slug):
    for g in CONTENT["serviceGroups"]:
        for a in g["areas"]:
            if a["slug"]==slug: return a,None
            for it in a["items"]:
                if it["slug"]==slug: return a,it
    raise KeyError(slug)
def quote_card_dark(q,large=False):
    cap=[H(q["name"],tag="p",size=16,m=16,weight="600",lh=1.375,color=FG_D),T(f"<p>{q['role']}</p>",color=MFG_D,size=14,extra={"_margin":mt(4)})] if q.get("name") else [T(f"<p>{q['role']}</p>",color=FG_D,size=14,weight="600")]
    return con([T(f"<p>„{q['quote']}“</p>",color=FG_D,size=24 if large else 18,m=20 if large else 18,weight="500",lh=1.375 if large else 1.625),
                con(cap+[T("<p>Overená recenzia na Clutch</p>",color=MFG_D,size=12,extra={"_margin":mt(8)})],extra={"margin":mt(24)})],
               bg=GLASS,pad=box(40) if large else box(32),pad_m=box(24),extra={"flex_justify_content":"space-between","html_tag":"figure"})
def quote_single(q):
    cap=[H(q["name"],tag="p",size=16,m=16,weight="600",lh=1.375,color=FG_D),T(f"<p>{q['role']}</p>",color=MFG_D,size=14,extra={"_margin":mt(4)})]
    return section([con([T(f"<p>„{q['quote']}“</p>",color=FG_D,size=36,m=24,weight="500",lh=1.25),con(cap+[T("<p>Overená recenzia na Clutch</p>",color=MFG_D,size=12,extra={"_margin":mt(8)})],extra={"margin":mt(32)})],extra={"html_tag":"figure"})],
                   "soft",title="Recenzia",cls="upv-page")
def service_tiles(area):
    lis=""
    for it in area["items"]:
        href=svc_href(it["slug"])
        body=f'<h3><span>{it["name"]}</span>{" <span class=\"upv-new\">Nové</span>" if it.get("isNew") else ""}</h3>'
        if it.get("desc"): body+=f'<p>{it["desc"]}</p>'
        if it.get("tags"): body+=f'<p class="upv-ai-tags">{it["tags"]}</p>'
        if "#" in href: lis+=f'<li id="{it["slug"]}" class="upv-ai upv-tile">{body}</li>'
        else: lis+=f'<li class="upv-ai upv-tile"><a href="{href}">{body}<span class="upv-tile-cta">Viac o službe {icon("ArrowRight")}</span></a></li>'
    return T(f'<ul class="upv-ais">{lis}</ul>',extra={"_title":"Služby v oblasti"})

@page("sluzby","Služby")
def sluzby():
    q=CONTENT["clutchReviews"]["range"]
    return [
        page_hero([("Služby",None)],["Marketingové služby,"],"ktoré do seba zapadajú",
                  "Naše marketingové služby nepredávame ako balíčky. Najprv pomenujeme, čo má marketing vašej firme priniesť, potom vyberieme kanály a zostavíme tím. Stratégiu, produkciu, reklamu aj meranie máte pod jednou strechou.",
                  actions=audit_actions()),
        section([sheader("7 oblastí v 3 skupinách","Všetky služby"),services_ecosystem(detailed=True)],"white",title="Všetky služby",cls="upv-page"),
        section([con([con([H("Jeden tím namiesto piatich dodávateľov",color=FG_D),
                           T("<p>Keď reklamu robí jedna agentúra, web druhá a meranie nikto, výsledky sa strácajú medzi nimi. U nás kampaň, vstupnú stránku, video aj meranie robí jeden tím s jedným cieľom.</p>",color=MFG_D,size=18,extra={"_margin":mt(20),"_max_width":px(576)})],w=50,w_t=100,w_m=100),
                      con([quote_card_dark(q,True)],w=50,w_t=100,w_m=100)],d="row",d_t="column",g=64,g_t=48,g_m=48,align="center",extra={"flex_align_items_tablet":"stretch"})],
                "soft",title="Jeden tím",cls="upv-page"),
        cta_band("Neviete, ktorú službu potrebujete?","To je v poriadku. Na bezplatnom audite zistíme, kde vás marketing dnes brzdí, a navrhneme kombináciu, ktorá dáva zmysel pre váš rozpočet."),
    ]

def area_page(slug):
    a,_=find_area(slug); pg=CONTENT["areaPages"][slug]
    proofs=section([sheader("Ako to vyzerá u klientov",action=B("Všetky prípadové štúdie","/referencie",style="outline",tone="light")),proof_cards(pg["proofs"])],"white",title="Ako to vyzerá u klientov",cls="upv-page")
    proofs["settings"].update({"border_border":"solid","border_width":box(1,0,0,0),"border_color":BORDER_L})
    return [
        page_hero([("Služby","/sluzby/"),(a["name"],None)],[pg["title"]],None,pg["lead"],actions=audit_actions(),eyebrow_text=a["name"],
                  aside=[trust_badges()],children=[hero_proof(pg["proof"])]),
        section([sheader("Čo v tejto oblasti robíme",a["name"],a["summary"]),area_items(a,pg["sections"])],"light",title="Čo robíme",cls="upv-page"),
        proofs,
        section([sheader("Ako spolupracujeme",tone="dark"),process_steps([(t,None) for t in pg["steps"]],tone="dark")],"dark",title="Ako spolupracujeme",cls="upv-page"),
        ecosystem_section(slug),
        faq_section(pg["faqTitle"],pg["faq"]),
        cta_band("Začnime bezplatným auditom","Ozveme sa do 24 hodín."),
    ]
for _s in CONTENT["areaPages"]:
    _a,_=find_area(_s)
    page(f"sluzby-{_s}",_a["name"])((lambda s: lambda: area_page(s))(_s))

def service_page(slug):
    a,item=find_area(slug); pg=CONTENT["servicePages"][slug]
    crumbs=[("Služby","/sluzby/"),(a["name"],None)]+([(item["name"],None)] if item else [])
    out=[page_hero(crumbs,pg["lines"],pg["highlight"],pg["lead"],actions=audit_actions(pg["cta"],pg["ctaNote"]),eyebrow_text=a["name"] if item else "Služby",
                   children=[stats_row([(s["v"],s["l"]) for s in pg["stats"]])])]
    if pg.get("practice"):
        pr=pg["practice"]
        out.append(section([sheader(pr["title"]),T(f'<div class="upv-practice"><p>{pr["text"]}</p><a href="/referencia/{pr["ref"]}/">Celá referencia →</a></div>',extra={"_title":"Z praxe"})],"white",title="V praxi",cls="upv-page"))
    if not item:
        out.append(section([sheader("Čo v tejto oblasti robíme",a["name"],a["summary"]),service_tiles(a)],"light",title="Čo robíme",cls="upv-page"))
    if pg.get("quote"): out.append(quote_single(pg["quote"]))
    out+=[ecosystem_section(a["slug"]),cta_band(pg["closing"]["title"],cta=pg["closing"]["cta"])]
    return out
for _s in CONTENT["servicePages"]:
    _a,_it=find_area(_s)
    page(f"sluzby-{_s}",(_it or _a)["name"])((lambda s: lambda: service_page(s))(_s))

# ---------- Riešenia ----------
@page("riesenia","Riešenia")
def riesenia():
    return [
        page_hero([("Riešenia",None)],["Vy poviete cieľ,"],"my postavíme cestu",
                  "Online marketingová stratégia u nás začína otázkou, čo má marketing vašej firme priniesť. Podľa toho vyberieme kanály, nastavíme procesy a zostavíme tím. Žiadne univerzálne balíčky.",
                  actions=audit_actions(note=None)),
        solutions_explorer("Podľa cieľa","Čo chcete dosiahnuť?","Vyberte cieľ a ukážeme vám, ako ho spojíme so službami.",show_all=False),
        section([sheader("Vaše odvetvie poznáme zvnútra","Podľa odvetvia"),industries_grid(compact=True)],"surface",title="Podľa odvetvia",cls="upv-page"),
        cta_band("Váš cieľ tu nie je?","Napíšte nám, čo má marketing priniesť. Do 24 hodín sa ozveme a na bezplatnom audite navrhneme cestu."),
    ]

def solution_page(slug):
    pg=CONTENT["solutionPages"][slug]; s=next(x for x in CONTENT["solutions"] if x["slug"]==slug)
    it=pg["intro"]; title=it["title"]+(f' <span style="color:#EC1B35">{it["accent"]}</span>' if it.get("accent") else "")
    bens="".join(f'<div class="upv-ben"><span class="upv-ic44">{icon(b["icon"]["displayName"])}</span><h3>{b["t"]}</h3><p>{b["d"]}</p></div>' for b in pg["benefits"])
    steps="".join(f'<li><div class="upv-fbar b{i}" style="--bar:{100-i*12}%"><h3>{x["t"]}</h3><span aria-hidden="true">{i+1:02d}</span></div><div class="upv-fdesc"><p>{x["d"]}</p><p>{x["tag"]}</p></div></li>' for i,x in enumerate(pg["steps"]))
    out=[page_hero([("Riešenia","/riesenia/"),(s["short"],None)],[" ".join(pg["lines"])],pg["highlight"],pg["lead"],actions=[B(pg["cta"],"/kontakt",lg=True)],eyebrow_text=pg["eyebrow"]),
         section([sheader(title,"Čo pre vás urobíme?",it.get("lead")),T(f'<div class="upv-bens">{bens}</div>',extra={"_title":"Čo získate"})],"surface",title="Čo pre vás urobíme",cls="upv-page"),
         section([sheader(pg["how"]["title"],"Ako to riešime",pg["how"].get("lead"),tone="dark"),T(f'<ol class="upv-funnel">{steps}</ol>',extra={"_title":"Kroky"})],"dark",title="Ako to riešime",cls="upv-page")]
    if pg.get("refsTitle") and (pg.get("refs") or pg.get("extraRef")):
        sc=f'[upv_ref_cards slugs="{",".join(pg.get("refs") or [])}"'
        if pg.get("extraRef"):
            c=pg["extraRef"]["card"]
            sc+=f' extra_url="{pg["extraRef"]["to"]}/" extra_img="{BASE}{c["image"]}" extra_client="{c["client"]}" extra_cat="{c["category"]}" extra_tag="{c["tag"]}" extra_stat="{c["stat"]}" extra_label="{c["statLabel"]}"'
        out.append(section([sheader(pg["refsTitle"],"Z praxe",action=B("Všetky referencie","/referencie",style="outline",tone="light")),SC(sc+"]","Referencie")],"light",title="Z praxe",cls="upv-page"))
    out.append(related_cards(pg["servicesTitle"],pg["services"]))
    if pg.get("newsletter"): out.append(newsletter_banner())
    out+=[faq_section(pg["faqTitle"],pg["faq"]),cta_band(pg["closing"]["title"],pg["closing"].get("lead"))]
    return out
for _s in CONTENT["solutionPages"]:
    _x=next(x for x in CONTENT["solutions"] if x["slug"]==_s)
    page(f"riesenia-{_s}",_x["short"])((lambda s: lambda: solution_page(s))(_s))

if __name__=="__main__":
    out=sys.argv[1]; want=sys.argv[2:] or list(PAGES)
    os.makedirs(out,exist_ok=True)
    for slug in want:
        title,fn=PAGES[slug]
        p=os.path.join(out,f"page-{slug}.json")
        json.dump(page_doc(f"UPVISION – {title}",fn()),open(p,"w"),ensure_ascii=False,separators=(",",":"))
        print(slug,os.path.getsize(p))

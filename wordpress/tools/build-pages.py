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
          ("Rýchlu produkciu","Foto, video a Reels vlastným tímom","Celkový dosah 9 videí: 826 425",None),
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

@page("spolupraca-pre-korporacie","Spolupráca pre korporácie")
def corporations():
    aud=["Slovenské a české pobočky medzinárodných skupín, ktoré reportujú centrále.",
         "Veľké firmy bez vlastného marketingového oddelenia alebo s malým tímom.",
         "Firmy, ktoré chcú namiesto piatich dodávateľov jeden tím a jednu zodpovednosť.",
         "Vedenie, ktoré potrebuje vedieť, kam ide rozpočet a čo prináša."]
    take=[("Stratégia a plánovanie","Ciele, cieľové skupiny, posolstvo a ročný plán kampaní naviazaný na obchodné ciele.",None),
          ("Rozpočet marketingu","Rozdelíme rozpočet medzi kanály a priebežne ho presúvame tam, kde prináša výsledky.",None),
          ("Marketingový mix a kanály","Google Ads, Meta Ads, SEO, sociálne siete, video aj offline. Vyberieme kanály, ktoré sa vám oplatia.","ppc-reklama"),
          ("Kreatíva, texty a grafika","Kampaňové koncepty, texty, vizuály, bannery a prezentácie podľa brand manuálu skupiny.","graficky-dizajn"),
          ("Video produkcia","Scenár, natáčanie, strih a Reels vlastným tímom, bez ďalších dodávateľov.","foto-a-video"),
          ("Nastavenie a správa reklám","Kampane vo vyhľadávaní, na sociálnych sieťach aj vo videu, s denným dohľadom nad rozpočtom.","ppc-reklama"),
          ("Vyhodnocovanie a reporting","Meranie v GA4, dashboardy a mesačné reporty s tržbami, dopytmi a nákladmi.","reporting"),
          ("AI automatizácia procesov","Automatizujeme opakovanú prácu v marketingu aj v obchode a nasadzujeme AI asistentov.","ai-riesenia"),
          ("IT podpora","Weby, e-shopy, integrácie na CRM a interné systémy a ich bezpečná správa.","weby-a-eshopy"),
          ("Komunikácia s centrálou v angličtine","Reporty, prezentácie aj pravidelné hovory s centrálou vedieme v angličtine.",None)]
    tk=""
    for i,(t,d,a) in enumerate(take):
        body=f'<span class="upv-tk-top"><span class="upv-tk-n" aria-hidden="true">{i+1:02d}</span>{icon("ArrowUpRight") if a else ""}</span><h3>{t}</h3><p>{d}</p>'
        tk+=f'<li><a class="upv-tk" href="{svc_href(a)}">{body}</a></li>' if a else f'<li><div class="upv-tk">{body}</div></li>'
    steps=[("Audit a stretnutie","Prejdeme súčasný marketing, rozpočty, dáta a požiadavky centrály."),
           ("Plán a rozpočet","Navrhneme stratégiu, marketingový mix a rozdelenie rozpočtu na rok aj po mesiacoch."),
           ("Nasadenie","Pripravíme kreatívu, spustíme kampane a nastavíme meranie a reporting."),
           ("Vyhodnotenie každý mesiac","Report, odporúčania a úpravy plánu. Pre centrálu v angličtine.")]
    hq=["Jeden senior kontakt pre vás aj pre centrálu.",
        "Reporty a prezentácie v angličtine, vo formáte, ktorý centrála používa.",
        "Pracujeme podľa brand manuálov a schvaľovacích procesov skupiny.",
        "Reklamné účty, dáta a podklady patria vám od prvého dňa.",
        "Marketing aj IT robí jeden tím, takže reklama, web a dáta fungujú ako jeden systém."]
    return [
        page_hero([("Spolupráca pre korporácie",None)],["Celý marketing pod jednou strechou."],"Od stratégie po report pre centrálu.",
                  "Pre veľké firmy a pobočky medzinárodných skupín prevezmeme kompletný marketing: stratégiu, rozpočet, kreatívu, video, reklamy, vyhodnocovanie, AI automatizáciu aj IT podporu. S centrálou komunikujeme v angličtine.",
                  actions=[B("Dohodnúť stretnutie","#stretnutie",lg=True),T("<p>Ozveme sa do 24 hodín.</p>",color=MFG_D,size=14,extra={"_element_width":"initial","_element_custom_width":px(100,"%")})]),
        logo_marquee(),
        refs_section(cta="Všetky referencie",items=(lambda R:[R[0],R[1],R[5],R[4],R[3],R[2]])(refs+[("LUGERA","Webstránka a HR systém","Pre medzinárodnú personálnu agentúru LUGERA v Chorvátsku sme vytvorili webstránku, ktorá prepojila HR systém s moderným job portálom a automatizovala nábor.","53 295","reakcií od kandidátov","refs/ref-7eb0e48d39-wide.webp","tvorba-webstranky-pre-lugera-chorvatsko-efektivny-job-portal")])),
        section([sheader("Pre koho je táto spolupráca","Pre koho to je"),T('<ul class="upv-aud">'+"".join(f"<li>{x}</li>" for x in aud)+'</ul>',extra={"_title":"Pre koho"})],"white",title="Pre koho to je",cls="upv-page"),
        section([sheader("Čo všetko prevezmeme","Kompletný marketingový balík"),T(f'<ul class="upv-tks">{tk}</ul>',extra={"_title":"Čo prevezmeme"})],"surface",title="Čo prevezmeme",cls="upv-page"),
        section([sheader("Ako začneme",tone="dark"),process_steps(steps,tone="dark")],"dark",title="Ako začneme",cls="upv-page"),
        section([sheader("Ako spolupracujeme s vami aj s centrálou"),checklist(hq,tone="light",size=18)],"white",title="Spolupráca s centrálou",cls="upv-page"),
        contact_section("Hľadáte partnera na celý marketing?","Napíšte nám, akú firmu zastupujete a čo potrebujete. Do 24 hodín sa ozveme a dohodneme si stretnutie s vaším tímom.",
                        anchor="stretnutie",submit="Dohodnúť stretnutie"),
    ]

WEB_ILLU='''<svg class="upv-illu" viewBox="0 0 520 440" width="100%" role="img" aria-label="Ilustrácia: vlastný web postavený na školení" xmlns="http://www.w3.org/2000/svg" style="display:block;max-width:520px;height:auto">
<defs><linearGradient id="ug" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2A2A2A"/><stop offset="1" stop-color="#1B1B1B"/></linearGradient>
<linearGradient id="ur" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#EC1B35"/><stop offset="1" stop-color="#B3122A"/></linearGradient></defs>
<rect x="20" y="30" width="460" height="360" fill="url(#ug)" stroke="rgba(255,255,255,.12)"/>
<rect x="20" y="30" width="460" height="34" fill="#161616"/>
<circle cx="40" cy="47" r="5" fill="#EC1B35"/><circle cx="56" cy="47" r="5" fill="#5B5B5B"/><circle cx="72" cy="47" r="5" fill="#5B5B5B"/>
<rect x="100" y="38" width="250" height="18" rx="9" fill="#262626"/><text x="116" y="51" font-family="Poppins,Arial,sans-serif" font-size="11" fill="#A4A4A4">vasafirma.sk</text>
<rect x="44" y="84" width="54" height="14" fill="#EC1B35"/><rect x="300" y="88" width="34" height="6" fill="#5B5B5B"/><rect x="342" y="88" width="34" height="6" fill="#5B5B5B"/><rect x="384" y="88" width="34" height="6" fill="#5B5B5B"/><rect x="426" y="84" width="34" height="14" fill="#EC1B35"/>
<rect x="44" y="124" width="200" height="16" fill="#FAFAFA"/><rect x="44" y="148" width="150" height="16" fill="#FAFAFA"/><rect x="44" y="176" width="190" height="6" fill="#5B5B5B"/><rect x="44" y="188" width="160" height="6" fill="#5B5B5B"/>
<rect x="44" y="210" width="86" height="26" fill="url(#ur)"/><rect x="138" y="210" width="70" height="26" fill="none" stroke="#5B5B5B"/>
<rect x="268" y="118" width="192" height="122" fill="#2F2F2F"/><path d="M268 240 L322 182 L356 214 L392 170 L460 240 Z" fill="#3A3A3A"/><circle cx="420" cy="146" r="12" fill="#EC1B35" opacity=".85"/>
<g fill="#242424" stroke="rgba(255,255,255,.08)"><rect x="44" y="262" width="130" height="104"/><rect x="185" y="262" width="130" height="104"/><rect x="326" y="262" width="134" height="104"/></g>
<g fill="#EC1B35"><rect x="58" y="278" width="20" height="20"/><rect x="199" y="278" width="20" height="20"/><rect x="340" y="278" width="20" height="20"/></g>
<g fill="#5B5B5B"><rect x="58" y="312" width="96" height="7"/><rect x="58" y="326" width="76" height="5"/><rect x="199" y="312" width="96" height="7"/><rect x="199" y="326" width="76" height="5"/><rect x="340" y="312" width="96" height="7"/><rect x="340" y="326" width="76" height="5"/></g>
<g font-family="Poppins,Arial,sans-serif" font-weight="600">
<g transform="translate(372 8)"><rect width="128" height="40" fill="#FAFAFA"/><circle cx="20" cy="20" r="9" fill="none" stroke="#161616" stroke-width="2"/><text x="14" y="25" font-size="13" font-weight="700" fill="#161616">W</text><text x="38" y="25" font-size="13" fill="#161616">WordPress</text></g>
<g transform="translate(0 214)"><rect width="104" height="40" fill="#EC1B35"/><path d="M18 12 l3 6 6 3 -6 3 -3 6 -3 -6 -6 -3 6 -3z" fill="#FFF"/><text x="36" y="25" font-size="13" fill="#FFF">AI obsah</text></g>
<g transform="translate(360 372)"><rect width="150" height="44" fill="#FAFAFA"/><text x="14" y="18" font-size="10" fill="#5B5B5B">SEO a GEO</text><text x="14" y="35" font-size="15" font-weight="700" fill="#161616">Google aj AI</text><path d="M122 26 l6 6 12 -14" fill="none" stroke="#EC1B35" stroke-width="3"/></g>
</g>
<path d="M300 196 l0 30 8 -8 6 13 6 -3 -6 -12 11 0z" fill="#FAFAFA" stroke="#161616" stroke-width="1.5"/>
</svg>'''
U='https://upvisionnew.upvision.site/wp-content/uploads/2026/12/'
STICKY='''<div class="upv-sticky" hidden style="position:fixed;left:0;right:0;bottom:0;z-index:60;background:#171717;border-top:1px solid rgba(255,255,255,.12);color:#FAFAFA;transform:translateY(100%);transition:transform .3s ease">
<div style="max-width:1280px;margin:0 auto;padding:12px 32px;display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap">
<p style="margin:0;font-size:15px;line-height:1.4"><strong style="font-weight:600">Školenie: vlastný web</strong><span class="upv-sticky-d" style="color:#A4A4A4"> · 21. 1. 2027, 9:00 · Senica · 690 € bez DPH</span></p>
<a href="#prihlaska" style="background:#EC1B35;color:#fff;padding:12px 22px;font-weight:600;font-size:15px;text-decoration:none;white-space:nowrap">Prihlásiť sa &rarr;</a></div></div>
<style>@media (max-width:640px){.upv-sticky>div{padding:10px 16px!important}.upv-sticky-d{display:none}}.upv-sticky.on{transform:none!important}body.upv-sticky-on .upvf-top-btn{bottom:84px!important}@media (prefers-reduced-motion:reduce){.upv-sticky{transition:none!important}}</style>
'''
def training_form():
    """Training sign-up: personal + billing details; extra fields go to the form endpoint as data-x."""
    x=lambda n,l,req=False,ac="",span=False,ph="",typ="text",val="": (f'<label{" class=\"upv-span\"" if span else ""}><span class="upv-lbl">{l}{"" if req else " (nepovinné)"}</span>'
        f'<input data-x name="{n}" type="{typ}"{" required" if req else ""}{f" autocomplete=\"{ac}\"" if ac else ""}{f" placeholder=\"{ph}\"" if ph else ""}{f" value=\"{val}\"" if val else ""}></label>')
    f=['<form class="upv-form" method="post" novalidate data-thx-t="Ďakujeme, prihláška je odoslaná" data-thx-d="Do 24 hodín vám ju potvrdíme e-mailom. Ak máte otázku, zavolajte na">',
       '<input type="hidden" name="formType" value="training"><input type="hidden" data-x name="training" value="Prídete bez webu, odídete s vlastným (21. 1. 2027, Senica)">',
       '<input type="text" name="fax" class="upv-hp" tabindex="-1" autocomplete="off" aria-hidden="true" aria-label="Toto pole nevypĺňajte">',
       '<p class="upv-span upv-lbl" style="margin:0;font-weight:600">Účastník</p>',
       '<label><span class="upv-lbl">Meno a priezvisko</span><input required name="name" autocomplete="name" type="text"></label>',
       '<label><span class="upv-lbl">E-mail</span><input required type="email" name="email" autocomplete="email"></label>',
       '<label><span class="upv-lbl">Telefón</span><input type="tel" name="phone" autocomplete="tel"></label>',
       x("seats","Počet účastníkov",True,val="1"),
       '<p class="upv-span upv-lbl" style="margin:16px 0 0;font-weight:600">Fakturačné údaje</p>',
       x("company","Názov firmy",True,"organization",True),
       x("ico","IČO",True), x("dic","DIČ"), x("icdph","IČ DPH",ph="SK…"),
       x("address","Fakturačná adresa",True,"street-address",True,"Ulica a číslo, PSČ, mesto"),
       '<label class="upv-span"><span class="upv-lbl">Poznámka (nepovinné)</span><textarea name="message" rows="3"></textarea></label>',
       '<label class="upv-consent upv-span"><input type="checkbox" required name="privacyConsent"><span><a href="/informacna-povinnost-gdpr" target="_blank">Súhlasím so spracovaním osobných údajov na účely prihlášky na školenie.</a></span></label>',
       '<div class="upv-span" style="display:flex;flex-wrap:wrap;align-items:center;gap:16px"><button type="submit">Prihlásiť sa na školenie</button><p class="upv-msg" role="status" style="margin:0"></p></div>',
       '<p class="upv-span upv-note">Prihlášku potvrdíme do 24 hodín.</p></form>']
    return "".join(f)

@page("skolenie-tvorba-webu","Školenie: Prídete bez webu, odídete s vlastným")
def training():
    result=[("Hotový web","Postavený na WordPresse a pripravený pre Google aj AI vyhľadávače."),("Zručnosť ho riadiť","Texty, stránky aj nastavenia zmeníte kedykoľvek sami."),
            ("Ochranu proti spamu","Formuláre a prihlásenie zabezpečené pred botmi."),("Nezávislosť","Web, ktorý je váš. Bez prenájmu a bez čakania na agentúru.")]
    prog=[("Štruktúra webu","Poskladáte stránky tak, aby sa v nich návštevník vyznal na prvý pohľad."),("Grafický dizajn","Navrhnete vzhľad: farby, písma a rozloženie pre mobil aj počítač."),
          ("Inštalácia WordPressu","Rozbehnete WordPress od nuly, vrátane hostingu a základov."),("Napojenie a programovanie","Dizajn oživíte: šablóny, stránky, menu aj formuláre."),
          ("SEO","Nastavíte web tak, aby ho Google ľahko našiel a pochopil."),("GEO","Pripravíte web na AI vyhľadávače (ChatGPT, Gemini), aby odporúčali aj vás."),
          ("Ochrana proti spamu","Zabezpečíte formuláre a prihlásenie pred spamom a botmi."),("Správa webu cez WordPress a AI","Naučíte sa web riadiť a tvoriť obsah s Claude a AI, rýchlo a bez agentúry.")]
    tk="".join(f'<li><div class="upv-tk"><span class="upv-tk-top"><span class="upv-tk-n" aria-hidden="true">{i+1:02d}</span></span><h3>{t}</h3><p>{d}</p></div></li>' for i,(t,d) in enumerate(prog))
    tk+='<li><div class="upv-tk" style="background:#171717;color:#FAFAFA"><span class="upv-tk-top"><span class="upv-tk-n" aria-hidden="true" style="color:#EC1B35">BONUS</span></span><h3 style="color:#FAFAFA">Profi content na sociálne siete</h3><p style="color:#A4A4A4">Grafiky a príspevky, ktoré vyzerajú ako od profíkov. S rovnakými nástrojmi, aké používame my.</p></div></li>'
    bring=["Notebook","Claude (platená verzia)","Lovable (platená verzia)","GitHub účet","Websupport: hosting a doména"]
    faqs=[{"q":"Musím vedieť programovať?","a":["Nie. Kódovať nemusíte a IT vzdelanie nepotrebujete. Ideme krok za krokom."]},
          {"q":"Čo si mám priniesť?","a":["Notebook a prístupy k nástrojom: Claude a Lovable (platené verzie), GitHub účet a hosting s doménou, napríklad na Websupporte."]},
          {"q":"Ako sa prihlásim?","a":["Vyplňte prihlášku nižšie aj s fakturačnými údajmi. Prihlášku vám potvrdíme e-mailom do 24 hodín."]},
          {"q":"Kde a kedy školenie prebieha?","a":["21. januára 2027 (štvrtok) od 9:00 naživo v Senici, u nás v agentúre UPVISION na Hurbanovej 40."]}]
    lector=T('<figure style="margin:0;width:360px;max-width:calc(100vw - 40px)"><img src="'+asset("wf/jan-majek-portrait.png")+'" width="360" height="450" loading="lazy" alt="Ján Májek" style="display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;object-position:center top;background:#262626;filter:grayscale(.35) contrast(1.06) brightness(.97)"><figcaption style="margin-top:16px"><span style="display:block;font-size:22px;font-weight:600;color:#FAFAFA">Ján Májek</span><span style="display:block;font-size:14px;color:#A4A4A4;margin-top:4px">Konateľ agentúry UPVISION</span></figcaption></figure>')
    price=T('<div><p class="upv-lbl" style="margin:0 0 8px">Cena</p><p style="font-size:48px;font-weight:700;line-height:1.1;color:#161616;margin:0">690 €</p><p>bez DPH na účastníka, vrátane bonusu</p>'
            '<p class="upv-lbl" style="margin:24px 0 8px">Termín a miesto</p><h3>21. januára 2027, 9:00</h3><p>Senica, u nás v agentúre UPVISION</p><p style="margin-top:28px"><a class="upv-train-cta" href="#prihlaska" style="display:inline-flex;align-items:center;gap:10px;background:#EC1B35;color:#fff;padding:16px 28px;font-weight:600;text-decoration:none">Rezervovať miesto &rarr;</a></p></div>')
    price=con([price],bg=WHITE,pad=box(32),pad_m=box(24),w=None,extra={"_flex_size":"grow","border_border":"solid","border_width":box(1),"border_color":BORDER_L})
    prep=con([H("Čo budete potrebovať",tag="h3",size=24,color=FG_L,extra={"_margin":mb(20)}),checklist(bring,tone="light",size=17)],bg=WHITE,pad=box(32),pad_m=box(24),w=None,extra={"_flex_size":"grow","border_border":"solid","border_width":box(1),"border_color":BORDER_L})
    form_l=con([eyebrow("Prihláška"),H("Odíďte s vlastným webom.",color=FG_L),T("<p>Pár údajov o vás a vašej firme. Zvyšok vybavíme my. Prihlášku potvrdíme do 24 hodín.</p>",size=18,extra={"_margin":mt(20),"_max_width":px(448)}),
                T('<div class="upv-crows">'+contact_row("Phone","Otázky ku školeniu",CONTACT["phone"],CONTACT["phoneHref"])+contact_row("Mail","Napíšte e-mail",CONTACT["email"],"mailto:"+CONTACT["email"])+'</div>',cls="upv-crows-w",extra={"_margin":mt(40)})],
               w=None,cls="upv-contact-l",extra={"_flex_size":"grow"})
    form_r=con([el("widget",{"html":training_form(),"_title":"Prihláška na školenie"},w="html")],bg="#FAFAFA",pad=box(40),pad_m=box(24),w=55,w_t=100,w_m=100,cls="upv-form-light",extra={"_flex_size":"none","align_self":"flex-start"})
    form=con([con([form_l,form_r],d="row",d_t="column",g=64,g_t=48,g_m=48)],bg=WHITE,pad=box(112,32),pad_m=box(80,20),boxed=True,cls="upv-page upv-tone-white",extra={"html_tag":"section","_title":"Prihláška","_element_id":"prihlaska"}); form["isInner"]=False
    build=section([sheader("Čo budeme stavať","Ukážka","Žiadny kód. Žiadne IT. Len vy, notebook a dobrý plán. Web, ktorý vznikne, bude váš. AI vám pri tom ušetrí hodiny práce s obsahom aj správou.",tone="dark"),
                   T('<img src="'+U+'skolenie-postup.webp" width="1040" height="349" loading="lazy" alt="Postup: nápad, štruktúra a dizajn, živý web. Žiadny kód." style="display:block;width:100%;max-width:1040px;height:auto">'),
                   con([B("Chcem vlastný web","#prihlaska",lg=True)],d="row",extra={"margin":mt(40)})],
                  "dark",title="Ukážka webu",cls="upv-page")
    sticky=con([T(STICKY,extra={"_title":"Lišta s prihláškou (sticky)"})],pad=box(0),pad_m=box(0),extra={"_title":"Lišta s prihláškou"}); sticky["isInner"]=False
    return [
        page_hero([("Školenie: tvorba webu",None)],["Prídete bez webu,"],"odídete s vlastným.",
                  "Profi web si postavíte sami, krok za krokom. Bez programovania a bez IT vzdelania. Od štruktúry a dizajnu až po SEO a ochranu proti spamu, s pomocou AI.",
                  actions=[B("Prihlásiť sa na školenie","#prihlaska",lg=True),B("Pozrieť program","#program",style="outline",tone="dark",lg=True,icon=False)],
                  eyebrow_text="Školenie",aside=[T('<div class="upv-train-cover" style="width:520px;max-width:calc(100vw - 40px)"><img src="'+U+'skolenie-ilustracia-web.webp" width="520" height="352" fetchpriority="high" alt="Ukážka webu, ktorý si postavíte: počítač aj mobil, pripravený pre SEO a AI vyhľadávače" style="display:block;width:100%;height:auto"></div>',extra={"_title":"Ilustrácia webu"})],aside_w=520,big=True,children=[stats_row([("21. 1. 2027","štvrtok"),("9:00","začiatok"),("Senica","u nás v agentúre"),("690 €","na účastníka, bez DPH")],count=False)]),
        section([sheader("Pre ľudí, ktorí chcú web vo vlastných rukách","Komu to sedí","Pre podnikateľov, živnostníkov a marketérov, ktorí nechcú čakať na agentúru ani platiť faktúru za každú zmenu. Skúsenosti s programovaním nepotrebujete, ideme krok za krokom."),checklist(["Podnikatelia a živnostníci, ktorí chcú web meniť sami.","Marketéri, ktorí nechcú čakať na agentúru.","Bez skúseností s programovaním, ideme krok za krokom."],tone="light",size=18)],"white",title="Komu to sedí",cls="upv-page"),
        section([sheader("Čo vám po školení zostane","Výsledok"),grid([T(f'<div class="upv-card50"><h3>{t}</h3><p>{d}</p></div>') for t,d in result],4,2,1)],"surface",title="Výsledok",cls="upv-page"),
        build,
        section([sheader("Z čoho sa školenie skladá","Program"),T(f'<ul class="upv-tks">{tk}</ul>',extra={"_title":"Program"})],"white",anchor="program",title="Program",cls="upv-page"),
        section([sheader("Kto školenie vedie","Lektor",tone="dark"),con([con([lector],w=None,extra={"_flex_size":"none"}),
                 checklist(["Weby a marketing pre firmy robíme od roku 2015.","Ukážem vám presný postup, akým staviame weby pre klientov.","Naživo, v Senici u nás v agentúre."])],d="row",d_t="column",g=56,g_t=32,g_m=32)],"dark",title="Lektor",cls="upv-page upv-train-lector"),
        refs_section(cta="Všetky referencie"),
        section([sheader("Cena a termín","Kedy a za koľko"),con([price,prep],d="row",d_t="column",g=24)],"surface",title="Cena a termín",cls="upv-page"),
        section([sheader("Časté otázky","Otázky"),T(faq_list(faqs),extra={"_title":"Otázky (accordion)"}),faq_schema(faqs)],"light",title="Časté otázky",cls="upv-page"),
        form,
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
              bg="#FAFAFA",pad=box(40),pad_m=box(24),w=px(634,"px"),w_t=100,w_m=100,cls="upv-form-light",extra={"_flex_size":"none"})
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
      ("Matúš","Programátor","5adf9396fb33862f68eff15f38ef0678.webp")]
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
        quote_block(["leads","demand","promises","design","communication"]),
        cta_band("Chcete byť ďalší príbeh s číslami?","Na bezplatnom audite vám ukážeme, aký výsledok je reálny pre vašu firmu a rozpočet. Ozveme sa do 24 hodín."),
    ]

@page("kariera","Kariéra")
def kariera():
    return [
        page_hero([("Kariéra",None)],["Unlockni nový kariérny"],"level","Máš hype pre marketing? Ak túžiš rásť na hustých projektoch a pracovať s najmodernejšími nástrojmi, nenechaj si ujsť svoj dream job."),
        section([sheader("Aktuálne máme focus na","Otvorené pozície"),SC("[upv_jobs]","Pracovné ponuky (automaticky z Kariéra)")],"light",title="Otvorené pozície",cls="upv-page"),
        section([sheader("Nenašli ste svoju pozíciu? Pošlite nám Vaše CV.","Napíšte nám"),SC("[upv_job_form]","Formulár")],"surface",title="Pošlite CV",cls="upv-page"),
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
        section([sheader("7 oblastí v 3 skupinách","Všetky služby",action=B("Cenník služieb","/cennik/",style="outline",tone="light")),services_ecosystem(detailed=True)],"white",title="Všetky služby",cls="upv-page"),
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

# ---------- PPC / Google Ads / Video ----------
def dark_cards(items,cols="upv-dcards-2"):
    return T(f'<div class="upv-dcards {cols}">'+"".join(items)+'</div>',extra={"_title":"Karty"})
def tips_teaser(title):
    return section([sheader(title,"Tipy",action=B("Všetky tipy","/tipy",style="outline",tone="light")),SC("[upv_tips_teaser]","Tipy (najnovší článok)")],"surface",title="Tipy",cls="upv-page")
def ppc_calc():
    def rng(name,label,mn,mx,st,val):
        return (f'<label><span class="upv-calc-l"><span>{label}</span><span class="upv-calc-v" data-o="{name}"></span></span>'
                f'<input type="range" name="{name}" min="{mn}" max="{mx}" step="{st}" value="{val}" aria-label="{label}"></label>')
    return ('<div class="upv-calc"><div class="upv-calc-in">'+rng("budget","Mesačný rozpočet na reklamu",300,20000,100,1500)+rng("roas","Cieľová návratnosť (ROAS)",1,20,0.5,6)+rng("aov","Priemerná hodnota objednávky",10,500,5,60)+
            '</div><div class="upv-calc-out"><div><p class="upv-calc-k">Odhad mesačných tržieb z reklamy</p><p class="upv-calc-rev" data-o="rev" aria-live="polite">9 000 €</p>'
            '<p class="upv-calc-k upv-calc-k2">Približne objednávok mesačne</p><p class="upv-calc-ord" data-o="orders">150</p></div>'
            '<p class="upv-calc-n">Orientačný výpočet. Reálnu návratnosť určíme až po audite vašich účtov a webu.</p></div></div>')

@page("sluzby-ppc-reklama","PPC reklama")
def ppc():
    a,_=find_area("ppc-reklama")
    tags={"google-ads":"Vyhľadávanie · Shopping · Performance Max · YouTube","meta-ads":"Kampane na predaj · Získavanie dopytov · Remarketing · Reels","chatgpt-ads":"Nový reklamný kanál"}
    descs={"google-ads":"Buďte na prvých miestach, keď vás zákazníci hľadajú.","meta-ads":"Oslovte správnych ľudí na Facebooku a Instagrame a získajte predaje aj nové dopyty.","chatgpt-ads":"Reklama pri rozhovoroch v ChatGPT, keď sa ľudia rozhodujú, čo si vybrať."}
    a=dict(a,items=[dict(i,desc=descs.get(i["slug"],i.get("desc","")),tags=tags.get(i["slug"],"")) for i in a["items"]])
    pains=[("Reklama míňa peniaze, ale nepredáva","Kampane nastavíme podľa marží a cieľovej návratnosti, nie podľa počtu kliknutí."),
           ("Neviem, ktorý kanál mi zarába","Nastavíme presné meranie konverzií, takže uvidíte výsledok každého kanála."),
           ("Agentúra mi posiela len impresie a kliky","Reportujeme objednávky, dopyty a tržby. Čísla, ktorým rozumie aj vedenie."),
           ("Reklamu riešim sám po večeroch","Prevezmeme ju celú a vy dostanete jeden report mesačne.")]
    refs=section([sheader("Výsledky PPC reklamy pre našich klientov","Referencie z PPC",action=B("Všetky PPC referencie","/referencie",style="outline",tone="light")),
                  SC('[upv_ref_cards slugs="ppc-reklamy-pre-x-bionic,ppc-kampane-pre-eshop-s-prirodnou-kozmetikou,generovanie-leadov-pre-markizy-sk" cols="3"]',"Referencie z PPC")],"white",title="Referencie z PPC",cls="upv-page")
    refs["settings"].update({"border_border":"solid","border_width":box(1,0,0,0),"border_color":BORDER_L})
    ch=sheader("Koľko stojí PPC reklama a čo vám prinesie?","Kalkulačka"); ch["settings"]["margin"]=mb(40); ch["settings"]["margin_mobile"]=mb(40)
    price=con([T('<p class="upv-eb-m">Cena</p>',size=15,weight="600"),H("Správa PPC kampaní",tag="p",size=24,m=24,weight="600",lh=1.333,extra={"_margin":mt(12)}),
               T("<p>Cenu pripravíme na mieru po bezplatnom audite.</p>",extra={"_margin":mt(8)}),
               con([checklist(["Úvodný audit účtov zdarma","Nastavenie presného merania konverzií","Pravidelný report s tržbami","Jeden špecialista pre váš účet","Účty a dáta zostávajú vaše"],tone="light",size=14)],extra={"margin":mt(32),"_flex_size":"grow"}),
               B("Bezplatný marketingový audit","/kontakt",extra={"align":"justify","_margin":mt(32)})],
              bg="rgba(245,245,245,0.5)",pad=box(32),pad_m=box(32),w=px(380,"px"),w_t=100,w_m=100,extra={"_flex_size":"none"})
    calc=con([con([T(ppc_calc(),extra={"_title":"PPC kalkulačka"})],w=None,extra={"_flex_size":"grow"}),price],d="row",d_t="column",g=24,align="stretch")
    return [
        page_hero([("Služby","/sluzby/"),("PPC reklama",None)],["PPC reklama,"],"ktorá sa vám vráti",
                  "PPC reklamu na Googli, Facebooku a Instagrame riadime podľa marže, ROAS a počtu dopytov. Každý mesiac uvidíte, koľko objednávok priniesla každá investovaná suma. Spravujeme aj reklamu v ChatGPT.",
                  actions=[B("Bezplatný audit PPC kampaní","/kontakt",lg=True),T("<p>Ozveme sa do 24 hodín · Google Partner · 4,8 na Clutch</p>",color=MFG_D,size=14,extra={"_element_width":"auto"})],
                  eyebrow_text="PPC reklama",aside=[trust_badges()],
                  children=[stats_row([("1 166 %","priemerný mesačný ROAS (Annemarie Börlind)"),("+440 %","nákupov z PPC (X-BIONIC)"),("190+","dopytov mesačne (Markízy)")])]),
        section([sheader("PPC reklama na Googli, sociálnych sieťach aj v AI","Čo pre vás spravujeme","Kanály plánujeme spolu, aby sa navzájom posilňovali a rozpočet išiel tam, kde prináša najviac."),service_tiles(a)],"light",title="Čo spravujeme",cls="upv-page"),
        solutions_explorer("Riešenia","Čo chcete dosiahnuť?","PPC reklama je väčšinou jedna časť riešenia. Vyberte svoj cieľ a ukážeme vám, ako ho spojíme s ďalšími službami."),
        section([sheader("Riešenia podľa odvetvia","Odvetvia"),industries_grid(compact=True)],"surface",title="Odvetvia",cls="upv-page"),
        section([sheader("Platíte za reklamu, ale nevidíte výsledky","Poznáte to?","S týmito situáciami k nám klienti prichádzajú najčastejšie. Všetky sa dajú vyriešiť.",tone="dark"),
                 dark_cards([f'<div class="upv-dcard"><p class="upv-dcard-q">„{q}“</p><p class="upv-dcard-a"><span></span>{x}</p></div>' for q,x in pains])],"dark",title="Poznáte to?",cls="upv-page"),
        section([sheader("Ako prebieha správa PPC kampaní","Ako spolupracujeme"),process_steps([("Audit a ciele","Prejdeme vaše účty, web a konkurenciu. Pomenujeme ciele a KPI."),("Stratégia a meranie","Navrhneme kanály, rozpočty a nastavíme presné meranie konverzií."),
                 ("Spustenie kampaní","Pripravíme reklamy, publiká a kreatívy a kampane spustíme."),("Optimalizácia a reporting","Kampane priebežne ladíme a pravidelne vám reportujeme výsledky.")])],"light",title="Ako spolupracujeme",cls="upv-page"),
        refs,
        section([ch,calc],"light",title="Kalkulačka",cls="upv-page"),
        section([sheader("Reklama najlepšie funguje v tíme","Celý ekosystém"),services_ecosystem("ppc-reklama")],"white",title="Celý ekosystém",cls="upv-page"),
        tips_teaser("Tipy a návody k PPC reklame"),
        faq_section("Časté otázky o PPC reklame",CONTENT["faq"]["ppcFaq"]),
        contact_section("Pozrieme sa na vaše kampane zadarmo","Pošlite adresu webu a do 24 hodín sa ozveme s termínom auditu.",variant="short"),
    ]

@page("sluzby-google-ads","Google Ads")
def google_ads():
    types=[("Vyhľadávanie","Textové reklamy pri výsledkoch Googlu presne vtedy, keď niekto hľadá vašu službu alebo produkt."),("Nákupy (Shopping)","Produkty s cenou a fotkou priamo vo výsledkoch. Nevyhnutnosť pre každý e-shop."),
           ("Performance Max","Jedna kampaň naprieč Googlom, YouTube, Gmailom aj mapami, riadená podľa vašich cieľov."),("YouTube","Video reklamy, ktoré budujú povedomie a pripomínajú značku ľuďom, ktorí sa už zaujímali."),
           ("Remarketing","Oslovíme ľudí, ktorí boli na webe, ale nenakúpili. Najlacnejšie predaje sú od tých, čo vás už poznajú."),("Lokálne kampane","Reklama v mapách a pri hľadaní „v okolí“ pre firmy, ktoré obsluhujú konkrétny región.")]
    inc=[("Search","Audit účtu zdarma","Pred začatím vám ukážeme, kde dnes unikajú peniaze."),("Target","Presné meranie konverzií","Nastavíme, aby ste videli objednávky a dopyty, nielen kliknutia."),
         ("BarChart3","Kampane podľa marží","Rozpočet ide tam, kde sa vracia najviac."),("Gauge","Priebežná optimalizácia","Kampane ladíme pravidelne, nie raz za štvrťrok."),
         ("FileText","Zrozumiteľný report","Pravidelne vidíte tržby, dopyty a ďalšie kroky."),("UserRound","Jeden špecialista","Človek, ktorý pozná vašu firmu a odpovedá na otázky.")]
    checks=["Štruktúra kampaní a kľúčové slová, na ktoré platíte zbytočne","Meranie konverzií v Google Ads a GA4","Nastavenie Performance Max a Shopping kampaní","Odhad, koľko rozpočtu dnes odchádza bez výsledku"]
    tgrid='<div class="upv-types">'+"".join(f'<div><span class="upv-types-n">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(types))+'</div>'
    audit=con([con([H("Čo skontrolujeme v bezplatnom audite Google Ads"),con([B("Bezplatný audit Google Ads a merania","/kontakt")],d="row",d_m="row",extra={"margin":mt(32)})],w=None,extra={"_flex_size":"grow","width":px(47.6,"%"),"width_tablet":px(100,"%"),"width_mobile":px(100,"%")}),
               con([checklist(checks,tone="light",size=18)],bg=WHITE,pad=box(40),pad_m=box(24),w=None,extra={"_flex_size":"grow","width":px(52.4,"%"),"width_tablet":px(100,"%"),"width_mobile":px(100,"%")})],
              d="row",d_t="column",g=64,g_t=40,g_m=40,align="center",extra={"flex_align_items_tablet":"stretch"})
    practice=T('<div class="upv-gpr"><div><p class="upv-gpr-eb">Z praxe</p><p class="upv-gpr-v">1 166 %</p><p class="upv-gpr-l">priemerná mesačná návratnosť reklamy</p></div>'
               '<p class="upv-gpr-t">E-shop Annemarie Börlind s prírodnou kozmetikou dosahuje vďaka vyladeným PPC kampaniam dlhodobo vysokú návratnosť reklamy.</p>'
               '<a href="/referencia/ppc-kampane-pre-eshop-s-prirodnou-kozmetikou/">Celá referencia →</a></div>',extra={"_title":"Z praxe"})
    return [
        page_hero([("Služby","/sluzby/"),("PPC reklama","/sluzby/ppc-reklama/"),("Google Ads",None)],["Google Ads: buďte prví,"],"keď vás zákazníci hľadajú",
                  "Ako certifikovaný Google Partner spravujeme Google Ads kampane vo vyhľadávaní, Shoppingu, Performance Max aj na YouTube. Rozpočet posielame tam, kde prináša objednávky, nie tam, kde prináša kliky.",
                  actions=audit_actions("Bezplatný audit Google Ads a merania"),eyebrow_text="PPC reklama · Google Ads",aside=[trust_badges()],
                  children=[stats_row([("+31 %","konverzií pre chirurgické centrum Proktovena"),("21 500+",'<a href="/referencia/ppc-kampane-pre-eshop-s-prirodnou-kozmetikou/">objednávok pre Annemarie Börlind</a>'),("30+","kontaktov mesačne pre OKMONT")])]),
        section([sheader("Typy kampaní v Google Ads, ktoré spravujeme","Čo spravujeme","Nespúšťame všetko naraz. Vyberieme kombináciu, ktorá sa najrýchlejšie vráti práve vašej firme."),T(tgrid,extra={"_title":"Typy kampaní"})],"light",title="Typy kampaní",cls="upv-page"),
        section([sheader("Čo zahŕňa správa Google Ads","Čo dostanete",tone="dark"),
                 dark_cards([f'<div class="upv-dcard upv-dcard-i">{icon(i)}<h3>{t}</h3><p>{d}</p></div>' for i,t,d in inc],"upv-dcards-3")],"dark",title="Čo dostanete",cls="upv-page"),
        section([audit],"light",title="Audit",cls="upv-page"),
        section([practice],"white",title="Z praxe",cls="upv-page"),
        faq_section("Časté otázky o Google reklame",CONTENT["faq"]["googleAdsFaq"]),
        related_cards("Google Ads funguje najlepšie v kombinácii",[{"slug":"meta-ads","name":"Meta Ads","desc":"Oslovte ľudí, ktorí vás ešte nehľadajú."},{"slug":"seo","name":"SEO a AI vyhľadávanie","desc":"Pozície na Googli aj bez platenia za kliknutie."},{"slug":"weby-a-eshopy","name":"Weby a e-shopy","desc":"Web, ktorý z návštevy spraví objednávku."}]),
        cta_band("Platíte za Google Ads a neviete, čo vám prinášajú?","Do 24 hodín sa ozveme a dohodneme audit.",cta="Chcem audit Google Ads"),
    ]

CHATGPT_FAQ=[
 {"q":"Je reklama v ChatGPT dostupná na Slovensku?","a":["Áno. OpenAI spustilo reklamy v ChatGPT v európskych krajinách v auguste 2026 a Slovensko patrí medzi krajiny, kde si firma môže založiť reklamný účet v nástroji Ads Manager. Podmienkou je, aby firma, ktorá inzeruje a platí, mala sídlo v podporovanej krajine."]},
 {"q":"Kde presne sa reklama zobrazí?","a":["Pri rozhovore s ChatGPT, keď téma súvisí s vašou ponukou. Reklama je označená ako sponzorovaná a oddelená od odpovede. Vidia ju používatelia plánov Free a Go, platené plány Plus, Pro a Enterprise sú bez reklám."]},
 {"q":"Ovplyvní reklama to, čo ChatGPT o mojej firme povie?","a":["Nie. OpenAI uvádza, že reklamy nemajú vplyv na odpovede ChatGPT. Či vás ChatGPT spomenie v samotnej odpovedi, závisí od obsahu a dôveryhodnosti vášho webu. Tomu sa venujeme v službe SEO a AI vyhľadávanie."]},
 {"q":"Vidí inzerent rozhovory používateľov?","a":["Nie. OpenAI rozhovory inzerentom nesprístupňuje a údaje používateľov nepredáva. K dispozícii máte súhrnné výsledky kampaní: zobrazenia, kliky a konverzie."]},
 {"q":"Koľko stojí reklama v ChatGPT?","a":["Platí sa za zobrazenia (CPM) alebo za kliky (CPC) a rozpočet si určujete sami. Je to nový kanál, preto odporúčame začať testom s vyhradeným rozpočtom. Jeho výšku navrhneme po bezplatnom audite."]},
 {"q":"Nahradí ChatGPT Ads reklamu na Googli?","a":["Nie. Je to ďalší kanál popri Google Ads a Meta Ads. Vyhodnocujeme ho v jednom reporte s ostatnými kanálmi, aby ste videli, kde sa rozpočet vracia najviac."]},
]
@page("sluzby-chatgpt-ads","ChatGPT Ads")
def chatgpt_ads():
    how=[("Zobrazuje sa pri rozhovore","Reklama sa objaví pri odpovedi ChatGPT vtedy, keď téma rozhovoru súvisí s vašou ponukou."),
         ("Je jasne označená","Reklama je označená ako sponzorovaná a oddelená od odpovede. Na samotnú odpoveď ChatGPT nemá vplyv."),
         ("Vidia ju bezplatné plány","Reklamy sa zobrazujú používateľom plánov Free a Go. Platené plány Plus, Pro a Enterprise sú bez reklám."),
         ("Cieli podľa zámeru","ChatGPT vyberá reklamu podľa toho, čo človek v rozhovore rieši, nie podľa kľúčových slov. Doplniť sa dá cielenie na krajinu a vlastné publiká."),
         ("Platíte za zobrazenia alebo kliky","Kampane sa nakupujú v modeli CPM alebo CPC a dajú sa optimalizovať na konverzie."),
         ("Výsledky sa dajú merať","OpenAI Pixel a Conversions API zaznamenajú nákupy, dopyty aj registrácie z reklamy.")]
    inc=[("ClipboardCheck","Založenie a overenie účtu","Reklamný účet v OpenAI Ads Manageri založíme na vašu firmu, takže účet aj dáta zostávajú vaše."),("Target","Meranie konverzií","Nasadíme OpenAI Pixel a Conversions API, aby ste videli objednávky a dopyty, nielen kliknutia."),
         ("FileText","Reklamy vo viacerých variantoch","Pripravíme titulky, texty a obrázky vo viacerých verziách, každú s iným argumentom."),("MousePointerClick","Cieľové stránky","Reklamu pošleme na stránku, ktorá odpovedá na to, čo človek práve rieši, nie na všeobecnú homepage."),
         ("Gauge","Priebežná optimalizácia","Sledujeme, ktoré reklamy a témy prinášajú výsledok, a rozpočet presúvame k nim."),("BarChart3","Jeden report so všetkými kanálmi","ChatGPT Ads vyhodnocujeme spolu s Google Ads a Meta Ads, aby ste ich vedeli porovnať.")]
    checks=["Je to nový kanál, preto odporúčame začať testom s vyhradeným rozpočtom a jasným vyhodnotením.","Reklamy sa nezobrazujú pri citlivých témach, ako sú zdravie, duševné zdravie alebo politika.","Reklamy nevidia používatelia mladší ako 18 rokov ani používatelia platených plánov.",
            "Reklamou si nekupujete miesto v odpovedi ChatGPT. Odporúčania v odpovediach riešime v službe SEO a AI vyhľadávanie."]
    tgrid='<div class="upv-types">'+"".join(f'<div><span class="upv-types-n">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(how))+'</div>'
    know=con([con([H("Čo treba vedieť, kým do ChatGPT Ads investujete"),con([B("Bezplatný marketingový audit","/kontakt")],d="row",d_m="row",extra={"margin":mt(32)})],w=None,extra={"_flex_size":"grow","width":px(47.6,"%"),"width_tablet":px(100,"%"),"width_mobile":px(100,"%")}),
              con([checklist(checks,tone="light",size=18)],bg=WHITE,pad=box(40),pad_m=box(24),w=None,extra={"_flex_size":"grow","width":px(52.4,"%"),"width_tablet":px(100,"%"),"width_mobile":px(100,"%")})],
             d="row",d_t="column",g=64,g_t=40,g_m=40,align="center",extra={"flex_align_items_tablet":"stretch"})
    return [
        page_hero([("Služby","/sluzby/"),("PPC reklama","/sluzby/ppc-reklama/"),("ChatGPT Ads",None)],["ChatGPT Ads: reklama tam,"],"kde sa ľudia rozhodujú",
                  "ChatGPT Ads je nový reklamný kanál od OpenAI. Reklama sa zobrazuje pri rozhovore s ChatGPT vo chvíli, keď človek rieši, čo si vybrať alebo kúpiť. Na Slovensku je dostupná od augusta 2026. Kampane nastavíme, zmeriame a vyhodnotíme rovnako dôsledne ako Google Ads a Meta Ads.",
                  actions=audit_actions("Bezplatný marketingový audit"),eyebrow_text="PPC reklama · ChatGPT Ads",aside=[trust_badges()]),
        section([sheader("Ako funguje reklama v ChatGPT","Ako to funguje","Stručne to, čo o novom kanáli potrebuje vedieť majiteľ firmy."),T(tgrid,extra={"_title":"Ako to funguje"})],"light",title="Ako to funguje",cls="upv-page"),
        section([sheader("Čo zahŕňa správa ChatGPT Ads","Čo dostanete",tone="dark"),
                 dark_cards([f'<div class="upv-dcard upv-dcard-i">{icon(i)}<h3>{t}</h3><p>{d}</p></div>' for i,t,d in inc],"upv-dcards-3")],"dark",title="Čo dostanete",cls="upv-page"),
        section([know],"light",title="Čo treba vedieť",cls="upv-page"),
        faq_section("Časté otázky o reklame v ChatGPT",CHATGPT_FAQ),
        related_cards("ChatGPT Ads funguje najlepšie v kombinácii",[{"slug":"google-ads","name":"Google Ads","desc":"Buďte prví, keď vás zákazníci hľadajú na Googli."},{"slug":"meta-ads","name":"Meta Ads","desc":"Oslovte ľudí, ktorí vás ešte nehľadajú."},{"slug":"seo","name":"SEO a AI vyhľadávanie","desc":"Aby vás ChatGPT a Gemini odporúčali aj bez reklamy."}]),
        cta_band("Chcete vyskúšať reklamu v ChatGPT?","Do 24 hodín sa ozveme a prejdeme, či dáva pre vašu firmu zmysel.",cta="Bezplatný marketingový audit"),
    ]

REELS="reklama-okmont-vyska,reklama-solo-spirits,reklama-akupiercing,reklama-okmont-morava,reklama-henima"
MORE="reklama-ns-pro,reklama-ziza,reklama-annemarie-borlind-telove-maslo,reklama-markizy"
@page("sluzby-video-reklamy","Video reklamy")
def video_reklamy():
    reasons=[("Natáčame tam, kde sa deje váš biznis.","Pre Markízy sú to zábery priamo z montáže."),("Video vzniká pre reklamu, nie pre archív.","Formát, dĺžku a prvé sekundy prispôsobíme Reels a Stories."),("Meriame dosah aj dopyty.","Každé video má v reporte svoj výsledok.")]
    return [
        page_hero([("Služby","/sluzby/"),("Video reklamy",None)],["Video reklamy,"],"ktoré si ľudia naozaj pozrú",
                  "Video reklamy a Reels robíme od začiatku do konca: nápad, scenár, natáčanie, strih a reklamná kampaň. Jeden tím, takže video vzniká rovno pre reklamu a meriame, čo prinieslo.",
                  actions=audit_actions("Chcem návrh videa pre moju firmu"),eyebrow_text="Video reklamy a Reels",
                  children=[stats_row([("826 425","celkový dosah 9 videí"),("214 624","ľudí jedno video pre OKMONT"),("409 873","impresií jedného Reels pre Akupiercing")])]),
        section([sheader("Reels, ktoré zaujali","Reels",action=B("Všetky video reklamy","/reklamy",style="outline",tone="dark"),tone="dark"),SC(f'[upv_videos slugs="{REELS}"]',"Reels"),
                 H("Ďalšie kampane",tag="h3",size=24,m=24,weight="600",lh=1.333,color=FG_D,extra={"_margin":{"unit":"px","top":"80","right":"0","bottom":"32","left":"0","isLinked":False}}),
                 SC(f'[upv_videos slugs="{MORE}"]',"Ďalšie kampane")],"deep",title="Reels",cls="upv-page"),
        section([sheader("Prečo video od nás funguje v reklame"),T('<div class="upv-reasons">'+"".join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t,d in reasons)+'</div>',extra={"_title":"Prečo"})],"white",title="Prečo video",cls="upv-page"),
        section([sheader("Ako vzniká video reklama","Ako to robíme"),process_steps([("Nápad","Vymyslíme koncept a scenár, ktorý zaujme v prvých sekundách."),("Natáčanie","Natočíme video u vás alebo v štúdiu, s vlastnou technikou."),
                 ("Strih a titulky","Strihneme vo formáte pre Reels, TikTok aj reklamy, s titulkami."),("Reklama","Video spustíme ako reklamu a sledujeme dosah aj výsledky.")])],"light",title="Ako to robíme",cls="upv-page"),
        faq_section("Časté otázky o video reklame",CONTENT["faq"]["videoFaq"]),
        cta_band("Máte produkt, ktorý treba ukázať?","Navrhneme prvé video a plán kampane.",cta="Chcem návrh videa"),
    ]

@page("reklamy","Video reklamy a Reels")
def reklamy():
    return [
        page_hero([("Video reklamy a Reels",None)],["Video reklamy a Reels,"],"ktoré si ľudia pozrú",
                  "Celkový dosah 9 videí, ktoré sme natočili a spustili ako reklamu: 826 425. Pri každom vidíte skutočný dosah a počet impresií z reklamného účtu."),
        section([SC(f'[upv_videos slugs="{REELS},{MORE}" layout="grid" dense="1"]',"Video kampane")],"deep",title="Video kampane",cls="upv-page"),
        cta_band("Chcete video, ktoré predáva?","Napíšte nám, čo chcete predať. Do 24 hodín sa ozveme a navrhneme scenár, natáčanie aj kampaň.",
                 aside='<a href="/sluzby/video-reklamy/" class="upv-cta-link">Video reklamy a Reels</a>'),
    ]

@page("riesenia-kompletny-marketing-na-kluc","Kompletný marketing na kľúč")
def turnkey():
    t=CONTENT["turnkey"]
    aud='<ul class="upv-aud">'+"".join(f'<li>{x}</li>' for x in t["audience"]["items"])+'</ul>'
    tk=""
    for i,x in enumerate(t["takeover"]):
        body=f'<span class="upv-tk-top"><span class="upv-tk-n" aria-hidden="true">{i+1:02d}</span>{icon("ArrowUpRight") if x.get("area") else ""}</span><h3>{x["t"]}</h3><p>{x["d"]}</p>'
        tk+=f'<li><a class="upv-tk" href="/sluzby/{x["area"]}/">{body}</a></li>' if x.get("area") else f'<li><div class="upv-tk">{body}</div></li>'
    rv=t["review"]
    quote=(f'<figure class="upv-qcard"><blockquote>„{rv["quote"]}“</blockquote><figcaption><p class="upv-qn" translate="no">{rv["name"]}</p><p class="upv-qr">{rv["role"]}</p><p class="upv-qv">Overená recenzia na Clutch</p></figcaption></figure>')
    return [
        page_hero([("Riešenia","/riesenia/"),(t["title"],None)],[t["title"]],None,t["lead"],actions=audit_actions(note="Ozveme sa do 24 hodín. Bez záväzkov.")),
        section([sheader(t["audience"]["title"],"Pre koho to je"),T(aud,extra={"_title":"Pre koho"})],"white",title="Pre koho to je",cls="upv-page"),
        section([sheader("Čo prevezmeme"),T(f'<ul class="upv-tks">{tk}</ul>',extra={"_title":"Čo prevezmeme"})],"surface",title="Čo prevezmeme",cls="upv-page"),
        section([sheader("Prvých 90 dní",tone="dark"),process_steps([(x["title"],x["text"]) for x in t["steps"]],tone="dark")],"dark",title="Prvých 90 dní",cls="upv-page"),
        section([sheader("Čo dostanete každý mesiac"),checklist(t["monthly"],tone="light",size=18)],"white",title="Každý mesiac",cls="upv-page"),
        section([sheader("Ako to vyzerá u klientov",tone="dark"),proof_cards(t["proofs"]),T(quote,extra={"_title":"Recenzia","_margin":mt(12)})],"soft",title="Ako to vyzerá u klientov",cls="upv-page"),
        faq_section("Časté otázky o marketingu na kľúč",t["faq"]),
        cta_band(t["closing"]["title"],t["closing"]["lead"]),
    ]

@page("tipy-caste-otazky","Časté otázky")
def caste_otazky():
    f=CONTENT["faq"]; tops=f["faqTopics"]; allq=f["faqAll"]
    nav='<nav aria-label="Témy" class="upv-ftn"><p>Témy</p><ul>'+"".join(f'<li><a href="#{x["k"]}">{x["l"]}<span>{sum(1 for q in allq if q["topic"]==x["k"])}</span></a></li>' for x in tops)+'</ul></nav>'
    secs="".join(f'<section id="{x["k"]}" class="upv-fts"><h2>{x["l"]}</h2>{faq_list([q for q in allq if q["topic"]==x["k"]],open_=-1)}</section>' for x in tops)
    body=T(f'<div class="upv-ft">{nav}<div class="upv-ft-main">{secs}</div></div>',extra={"_title":"Otázky podľa tém"})
    C=CONTACT
    dark=con([con([H("Nenašli ste odpoveď?",color=FG_D),T("<p>Zavolajte nám alebo napíšte. Odpovieme vám do 24 hodín.</p>",color=MFG_D,extra={"_margin":mt(8)})],w=None),
              con([T(f'<p><a href="{C["phoneHref"]}" class="upv-ft-ph">{C["phone"]}</a></p>',color=FG_D,size=20,weight="600",extra={"_element_width":"auto"}),B("Napíšte nám","/kontakt")],d="row",d_m="row",wrap=True,g=16,align="center",w=None)],
             d="row",d_t="column",g=24,justify="space-between",align="center",extra={"flex_align_items_tablet":"flex-start","flex_align_items_mobile":"flex-start"})
    return [
        page_hero([("Tipy","/tipy/"),("Časté otázky",None)],["Časté otázky"],"o online marketingu","Prehľadne a zrozumiteľne o PPC reklame, Googli, sociálnych sieťach, remarketingu aj meraní výsledkov. Ak tu odpoveď nenájdete, radi vám ju povieme osobne."),
        section([body,faq_schema(allq)],"light",title="Otázky",cls="upv-page"),
        section([dark],"dark",title="Nenašli ste odpoveď?",cls="upv-page"),
    ]

# ---------- Cenník ----------
PRICE_HIDDEN={"SEO audit a stratégia","GEO audit a úvodná optimalizácia"}
PRICE_SK={"crumb":"Cenník","h1":"Cenník služieb","hl":"online marketingu","lead":"Orientačné ceny našich služieb bez DPH. Pri každej službe vidíte cenu „od“ a spôsob platby. Presnú ponuku vám pripravíme po bezplatnom marketingovom audite.",
    "nav_aria":"Oblasti služieb","nav":"Oblasti","caption":"ceny bez DPH","col1":"Služba","col2":"Cena bez DPH","from":"od","ask":"Cena po konzultácii",
    "mesačne":"mesačne","jednorazovo":"jednorazovo","za kus":"za kus","za deň":"za deň","za školenie":"za školenie",
    "faq_title":"Časté otázky o cenách","faq_eb":"Ceny","cta_t":"Chcete presnú cenu pre vašu firmu?","cta_l":"Povedzte nám, čo chcete dosiahnuť. Do 24 hodín sa ozveme a pripravíme ponuku na mieru.",
    "catalog":"Cenník služieb UPVISION","w_title":"Cenník podľa oblastí"}
def eur(n): return f"{n:,}".replace(","," ")+" €"
def price_slug(name):
    import unicodedata, re as _r
    return _r.sub(r"[^a-z0-9]+","-",unicodedata.normalize("NFKD",name).encode("ascii","ignore").decode().lower()).strip("-")
def price_table(g,U,tr):
    rows=""
    for it in g["items"]:
        hidden=it["name"] in PRICE_HIDDEN
        price=f'<span class="upv-pr-ask">{U["ask"]}</span>' if hidden else f'<span class="upv-pr-from">{U["from"]}</span> <strong>{eur(it["price"])}</strong><span class="upv-pr-unit">{U[it["pay"]]}</span>'
        n=tr(it["note"]) if it["note"] else ""
        note="" if hidden or not n else f'<span class="upv-pr-note">{n[0].upper()+n[1:]}</span>'
        rows+=f'<tr><th scope="row"><span class="upv-pr-name">{tr(it["name"])}</span><span class="upv-pr-desc">{tr(it["desc"])}</span>{note}</th><td>{price}</td></tr>'
    return (f'<table class="upv-price"><caption class="upv-sr">{tr(g["name"])}: {U["caption"]}</caption><thead><tr><th scope="col">{U["col1"]}</th><th scope="col">{U["col2"]}</th></tr></thead><tbody>{rows}</tbody></table>')
def price_schema(groups,U,tr,url):
    cat=[]
    for g in groups:
        offers=[{"@type":"Offer","itemOffered":{"@type":"Service","name":tr(it["name"]),"description":tr(it["desc"])},
                 "priceSpecification":{"@type":"UnitPriceSpecification","minPrice":it["price"],"priceCurrency":"EUR","valueAddedTaxIncluded":False,"unitText":U[it["pay"]]}}
                for it in g["items"] if it["name"] not in PRICE_HIDDEN]
        cat.append({"@type":"OfferCatalog","name":tr(g["name"]),"itemListElement":offers})
    data={"@context":"https://schema.org","@type":"OfferCatalog","name":U["catalog"],"url":url,
          "provider":{"@id":"https://www.upvision.sk/#organization"},"itemListElement":cat}
    js=json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("</","<\\/")
    return el("widget",{"html":f'<script type="application/ld+json">{js}</script>',"_title":"Štruktúrované dáta cenníka (pre Google a AI)"},w="html")
PRICE_FAQ=[
    {"q":"Koľko stojí správa Google Ads a Meta Ads?","a":["Správa Google Ads stojí od 290 € mesačne a správa Meta Ads (Facebook a Instagram) od 249 € mesačne bez DPH, prípadne 10–15 % z mesačného rozpočtu na reklamu, podľa toho, čo je vyššie.","Jednorazové nastavenie účtu, merania konverzií a prvých kampaní stojí od 290 € pri Google Ads a od 249 € pri Meta Ads. Rozpočet na reklamu platíte priamo Googlu alebo Mete."]},
    {"q":"Koľko stojí správa sociálnych sietí?","a":["Správa sociálnych sietí stojí od 390 € mesačne bez DPH. V cene je stratégia, plánovanie a tvorba približne 8 až 12 príspevkov mesačne na dvoch sieťach.","Krátke video alebo Reels do 30 sekúnd vrátane strihu stojí od 119 € za kus, deň foto a video produkcie od 490 €."]},
    {"q":"Koľko stojí tvorba webu alebo e-shopu?","a":["Prezentačný web do 5 podstránok stojí od 1 190 € bez DPH, e-shop od 2 790 € podľa platformy a počtu produktov a landing page pre kampaň od 490 €.","Základná správa a údržba webu stojí od 49 € mesačne."]},
    {"q":"Koľko stojí SEO?","a":["Priebežné obsahové SEO stojí od 390 € mesačne bez DPH, čo sú približne 2 až 4 články mesačne. Linkbuilding stojí od 249 € mesačne a technické SEO od 390 € jednorazovo.","Cenu SEO auditu a GEO auditu určíme po krátkej konzultácii podľa veľkosti webu."]},
    {"q":"Prečo sú ceny uvedené ako „od“?","a":["Cena „od“ je najnižšia cena služby v základnom rozsahu. Konečná cena závisí od veľkosti webu, počtu kampaní, sietí alebo produktov.","Presnú ponuku pripravíme po bezplatnom marketingovom audite. Ozveme sa do 24 hodín."]},
    {"q":"Sú ceny s DPH?","a":["Všetky ceny v cenníku sú uvedené bez DPH. Rozpočet na reklamu, ceny PR článkov, tlač a náklady na server v nich nie sú zahrnuté."]},
]
def price_strings(groups):
    S=[]
    for g in groups:
        for x in [g["name"],g["lead"]]+[y for it in g["items"] for y in (it["name"],it["desc"],it["note"]) if y]:
            if x not in S: S.append(x)
    return S
def cennik(L=None,url="https://www.upvision.sk/cennik/"):
    """L = data/cennik-i18n/<lang>.json: the same page with the price list's own texts in that language (shared UI stays Slovak for tools/i18n.py)."""
    groups=json.load(open(os.path.join(HERE,"..","data","cennik.json")))
    U=dict(PRICE_SK); faq=PRICE_FAQ; tr=lambda s:s
    if L:
        U.update(L["U"]); m=dict(zip(price_strings(groups),L["S"]))
        tr=lambda s:(s if m.get(s,"=")=="=" else m[s])
        faq=[{"q":q,"a":a} for q,a in L["FAQ"]]
    nav=f'<nav aria-label="{U["nav_aria"]}" class="upv-ftn"><p>{U["nav"]}</p><ul>'+"".join(f'<li><a href="#{price_slug(g["name"])}">{tr(g["name"])}<span>{len(g["items"])}</span></a></li>' for g in groups)+'</ul></nav>'
    secs="".join(f'<section id="{price_slug(g["name"])}" class="upv-fts"><h2>{tr(g["name"])}</h2><p class="upv-pr-lead">{tr(g["lead"])}</p>{price_table(g,U,tr)}</section>' for g in groups)
    body=T(f'<div class="upv-ft">{nav}<div class="upv-ft-main">{secs}</div></div>',extra={"_title":"Cenník podľa oblastí"})
    return [
        page_hero([(U["crumb"],None)],[U["h1"]],U["hl"],U["lead"],actions=audit_actions()),
        section([body,price_schema(groups,U,tr,url)],"light",title="Cenník",cls="upv-page"),
        faq_section(U["faq_title"],faq,eb=U["faq_eb"]),
        cta_band(U["cta_t"],U["cta_l"]),
    ]
page("cennik","Cenník")(lambda: cennik())

CITY_SVC=[("PPC reklama","Google Ads, Meta Ads aj reklama v ChatGPT. Kampane riadime podľa objednávok a dopytov, nie podľa klikov.","ppc-reklama"),
          ("SEO a AI vyhľadávanie","Technické a obsahové SEO, lokálne SEO a optimalizácia pre odpovede ChatGPT, Gemini a Perplexity.","seo"),
          ("Sociálne siete","Stratégia, obsah a správa Facebooku, Instagramu a LinkedInu vrátane reklamy.","socialne-siete"),
          ("Weby a e-shopy","Rýchle weby a e-shopy na mieru, pripravené na reklamu a meranie.","weby-a-eshopy"),
          ("Video reklamy a Reels","Scenár, natáčanie a strih vlastným tímom. Celkový dosah 9 videí: 826 425.","video-reklamy"),
          ("AI riešenia","AI asistenti a automatizácia opakovanej práce v marketingu aj v obchode.","ai-riesenia"),
          ("Analytika a meranie","GA4, Google Tag Manager a reporty, z ktorých vidíte, ktorá reklama zarába.","analytika"),
          ("Branding a kreatíva","Logo, vizuálna identita a kampaňová kreatíva podľa vašej značky.","branding")]
CITY_STEPS=[("Bezplatný audit","Prejdeme váš web, reklamné účty a meranie a ukážeme, kde strácate zákazníkov."),
            ("Stratégia a rozpočet","Navrhneme kanály, rozpočet a ciele, ktoré vieme odmerať."),
            ("Spustenie","Pripravíme kreatívu, nastavíme kampane a meranie konverzií."),
            ("Vyhodnotenie každý mesiac","Report s tržbami, dopytmi a nákladmi a plán na ďalší mesiac.")]
def city_schema(name,url,city,area,place=None):
    data={"@context":"https://schema.org","@type":"Service","name":name,"serviceType":"Online marketing","url":url,
          "provider":{"@id":"https://www.upvision.sk/#organization"},
          "areaServed":[{"@type":"City","name":city}]+[{"@type":"AdministrativeArea","name":a} for a in area]}
    if place: data["availableChannel"]={"@type":"ServiceChannel","serviceLocation":{"@type":"Place","name":place[0],"address":{"@type":"PostalAddress","streetAddress":place[1],"postalCode":place[2],"addressLocality":place[3],"addressCountry":"SK"}}}
    js=json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("</","<\\/")
    return el("widget",{"html":f'<script type="application/ld+json">{js}</script>',"_title":"Štruktúrované dáta služby v meste (pre Google a AI)"},w="html")
CITY_ALL=[("bratislava","Bratislava"),("senica","Senica"),("trnava","Trnava"),("nitra","Nitra"),("topolcany","Topoľčany")]
def city_links(current=None,label="Marketingová agentúra UPVISION aj pre ďalšie mestá",top=32):
    """Cross-links between the city pages (the footer lists only Bratislava and Senica); also used on Kontakt as „Kde pôsobíme“."""
    ls=", ".join(f'<a style="color:#161616;font-weight:500;text-decoration:underline;text-underline-offset:3px" href="/marketingova-agentura-{k}/">{n}</a>' for k,n in CITY_ALL if n!=current)
    return f'<p class="upv-cities" style="margin:{top}px 0 0;font-size:16px;line-height:1.6;color:#5B5B5B">{label}: {ls}.</p>'
def city_page(c):
    tk=""
    for i,(t,d,a) in enumerate(CITY_SVC):
        tk+=(f'<li><a class="upv-tk" href="{svc_href(a)}"><span class="upv-tk-top"><span class="upv-tk-n" aria-hidden="true">{i+1:02d}</span>{icon("ArrowUpRight")}</span>'
             f'<h3>{t}</h3><p>{d}</p></a></li>')
    secs=[
        page_hero([(c["crumb"],None)],c["h1"],c["hl"],c["lead"],actions=audit_actions()),
        logo_marquee(),
        section([sheader(c["svc_title"],"Služby",c["svc_lead"],action=B("Cenník služieb","/cennik/",style="outline",tone="light")),
                 T(f'<style>.upv-tks.upv-tks-4 li:last-child{{grid-column:auto}}@media(min-width:1024px){{.upv-tks.upv-tks-4{{grid-template-columns:repeat(4,minmax(0,1fr))}}}}</style><ul class="upv-tks upv-tks-4">{tk}</ul>',extra={"_title":"Služby"}),city_schema(c["schema_name"],c["url"],c["city"],c["area"],c.get("place"))],"surface",title="Služby",cls="upv-page"),
        refs_section(cta="Všetky referencie",items=[refs[i] for i in c["refs_order"]] if c.get("refs_order") else None),
        section([sheader(c["why_title"],tone="dark"),checklist(c["why"]),con([trust_badges()],extra={"margin":mt(48),"_max_width":px(768)})],"dark",title="Prečo UPVISION",cls="upv-page"),
        section([sheader(c["local_title"],c["local_eb"]),T('<ul class="upv-aud">'+"".join(f"<li>{x}</li>" for x in c["local"])+'</ul>'+city_links(c["city"]),extra={"_title":"Miestny trh"})],"white",title="Miestny trh",cls="upv-page"),
    ]
    if c.get("office"):
        C=CONTACT
        O=c["office"]
        office=con([H(O["title"],color=FG_L),T(f'<p>{O["text"]}</p>',size=18,extra={"_margin":mt(20),"_max_width":px(576)}),
                    T('<address class="upv-addr">'+"".join(f"<p>{x}</p>" for x in O["addr"])+'</address>')],w=None,extra={"_flex_size":"grow"})
        nav=con([B("Navigovať",O["maps"],style="outline",tone="light",ext=True,extra={"selected_icon":{"value":"fas fa-external-link-alt","library":"fa-solid"}})],w=None,extra={"_flex_size":"none"})
        secs.append(section([con([office,nav],d="row",d_t="column",g=64,g_t=32,g_m=32,justify="space-between",align="flex-end",extra={"flex_align_items_tablet":"flex-start","flex_align_items_mobile":"flex-start","margin":mb(40) if O.get("map") else mb(0)})]+([map_box()] if O.get("map") else []),"surface",title="Kde nás nájdete",cls="upv-page"))
    secs+=[
        section([sheader("Ako začneme"),process_steps(CITY_STEPS)],"white",title="Ako začneme",cls="upv-page"),
        faq_section(c["faq_title"],c["faq"]),
        contact_section(c["cta_t"],c["cta_l"],anchor="audit",submit="Chcem bezplatný audit"),
    ]
    return secs
WHY=["Na trhu sme od roku 2015 a sme certifikovaný Google Partner.","Marketing aj vývoj robí jeden tím, takže reklama, web a dáta fungujú ako jeden systém.",
     "Výsledky ukazujeme s menom klienta: Deutsche Telekom, Syngenta, Schweppes, SLNCO a ďalší.","Priama linka na zakladateľa Jána Májeka a jeden stály kontakt.",
     "Reklamné účty, dáta a podklady patria vám od prvého dňa.",'Ceny máme zverejnené v <a href="/cennik/">cenníku služieb</a>, presnú ponuku dostanete po bezplatnom audite.']
@page("marketingova-agentura-bratislava","Marketingová agentúra Bratislava")
def city_bratislava():
    return city_page({"crumb":"Marketingová agentúra Bratislava","h1":["Marketingová agentúra"],"hl":"pre firmy v Bratislave.","city":"Bratislava","area":["Bratislavský kraj"],
        "url":"https://www.upvision.sk/marketingova-agentura-bratislava/","schema_name":"Online marketingová agentúra pre firmy v Bratislave",
        "lead":"UPVISION je online marketingová a IT agentúra z Bratislavy a Senice, ktorá funguje od roku 2015. Firmám v Bratislave spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e-shopy, robíme SEO a nasadzujeme AI riešenia. Stretneme sa v Nivy Tower, u vás vo firme alebo online.",
        "place":("UPVISION Bratislava","Nivy Tower, Mlynské nivy 5","821 09","Bratislava"),
        "office":{"title":"Kde nás v Bratislave nájdete?","text":"V Bratislave sa s klientmi stretávame v Nivy Tower pri autobusovej stanici Nivy. Stretnutie si dohodnite vopred telefonicky alebo e-mailom.",
                  "addr":["UPVISION – marketingová agentúra","Nivy Tower, Mlynské nivy 5","821 09 Bratislava"],"maps":"https://maps.google.com/?q=Nivy+Tower,+Mlynsk%C3%A9+nivy+5,+821+09+Bratislava"},
        "svc_title":"Online marketing pre bratislavské firmy","svc_lead":"Celý marketing od jedného tímu. Vyberiete si jednu službu alebo nám zveríte všetko.",
        "why_title":"Prečo si firmy z Bratislavy vyberajú UPVISION","why":WHY,
        "local_eb":"Bratislavský trh","local_title":"V Bratislave je najsilnejšia konkurencia na Slovensku",
        "local":["V Bratislave sídli najviac firiem na Slovensku, preto je tu drahšia reklama aj ťažší boj o prvé miesta vo vyhľadávaní. Kampane preto staviame na presnom cielení a meraní, nie na veľkom rozpočte.",
                 "Pri lokálnych službách cielime reklamu na mestské časti a okolie, od Starého Mesta po Petržalku, a staráme sa o váš firemný profil na Googli a v Mapách.",
                 "Firmám, ktoré z Bratislavy predávajú na celom Slovensku alebo v zahraničí, pripravíme kampane aj v češtine, angličtine, nemčine a ukrajinčine.",
                 "Pobočkám medzinárodných skupín pripravujeme reporty pre centrálu v angličtine."],
        "faq_title":"Otázky firiem z Bratislavy",
        "faq":[{"q":"Máte kanceláriu v Bratislave?","a":["Áno. V Bratislave nás nájdete v Nivy Tower na adrese Mlynské nivy 5, 821 09 Bratislava. Stretnutie si dohodnite vopred.","Druhú kanceláriu máme v Senici na Hurbanovej 40. Stretnúť sa môžeme aj u vás vo firme alebo online."]},
               {"q":"Koľko stojí marketingová agentúra v Bratislave?","a":["Ceny máme rovnaké pre celé Slovensko. Správa Google Ads stojí od 290 € mesačne, správa sociálnych sietí od 390 € mesačne a prezentačný web od 1 190 €, všetko bez DPH.",'Všetky ceny nájdete v <a href="/cennik/">cenníku služieb</a>. Presnú ponuku pripravíme po bezplatnom audite.']},
               {"q":"S akými firmami pracujete?","a":["Pracujeme pre malé a stredné firmy aj pre pobočky medzinárodných skupín. Medzi našich klientov patria Deutsche Telekom, Syngenta, Schweppes, Finanzpartner alebo SLNCO.",'Výsledky si pozrite v <a href="/referencie/">prípadových štúdiách</a>.']},
               {"q":"Robíte aj lokálne SEO pre Bratislavu?","a":["Áno. Optimalizujeme web na vyhľadávania s názvom mesta a mestských častí, spravujeme firemný profil na Googli a pomáhame získavať recenzie.","Súčasťou je aj optimalizácia pre AI vyhľadávanie, aby vašu firmu odporúčali ChatGPT, Gemini a Perplexity."]},
               {"q":"Ako rýchlo vieme začať?","a":["Do 24 hodín sa ozveme a dohodneme si bezplatný audit. Prvé kampane zvyčajne spúšťame do dvoch až troch týždňov od schválenia ponuky."]}],
        "cta_t":"Hľadáte marketingovú agentúru v Bratislave?","cta_l":"Napíšte nám, čo má marketing vašej firme priniesť. Do 24 hodín sa ozveme a dohodneme stretnutie v Nivy Tower, u vás vo firme alebo online. Prvé stretnutie je bezplatný audit."})
@page("marketingova-agentura-senica","Marketingová agentúra Senica")
def city_senica():
    return city_page({"crumb":"Marketingová agentúra Senica","h1":["Marketingová agentúra"],"hl":"v Senici.","city":"Senica","area":["Záhorie","Trnavský kraj"],
        "url":"https://www.upvision.sk/marketingova-agentura-senica/","schema_name":"Online marketingová agentúra v Senici",
        "lead":"UPVISION je online marketingová a IT agentúra s kanceláriou v Senici na Hurbanovej 40. Od roku 2015 pomáhame firmám zo Senice a Záhoria získavať zákazníkov cez Google Ads a Meta Ads, sociálne siete, weby a e-shopy, SEO a AI riešenia.",
        "svc_title":"Online marketing pre firmy zo Senice a Záhoria","svc_lead":"Celý marketing od jedného tímu, ktorý máte na dosah. Vyberiete si jednu službu alebo nám zveríte všetko.",
        "why_title":"Prečo si firmy zo Senice vyberajú UPVISION","why":["Sme v Senici, takže sa stretneme osobne, kedykoľvek to potrebujete."]+WHY,
        "local_eb":"Senica a Záhorie","local_title":"Miestna firma, zákazníci z celého Slovenska",
        "local":["Firmám zo Senice, Skalice, Holíča, Myjavy a Malaciek pomáhame získať zákazníkov z regiónu aj z celého Slovenska.",
                 "Miestnym prevádzkam a službám cielime reklamu na Senicu a okolie a staráme sa o firemný profil na Googli a v Mapách.",
                 "Výrobným firmám a e-shopom zo Záhoria otvárame nové trhy v Česku, Rakúsku a Chorvátsku.",
                 'V Senici organizujeme aj <a href="/skolenie-tvorba-webu/">školenie tvorby webu</a> pre firmy a živnostníkov.'],
        "office":{"title":"Kde nás v Senici nájdete?","text":"Kancelária je na 3. poschodí, vchod zo strany kruhového objazdu. Parkovať môžete priamo pri budove. Stretnutie si dohodnite vopred telefonicky alebo e-mailom.",
                  "addr":["UPVISION – marketingová agentúra","Hurbanova 40/2941","905 01 Senica"],"maps":CONTACT["maps"],"map":True},
        "faq_title":"Otázky firiem zo Senice",
        "faq":[{"q":"Kde v Senici sídlite?","a":["Kanceláriu máme na adrese Hurbanova 40/2941, 905 01 Senica, na 3. poschodí. Vchod je zo strany kruhového objazdu a parkovať môžete priamo pri budove."]},
               {"q":"Koľko stojí marketingová agentúra v Senici?","a":["Správa Google Ads stojí od 290 € mesačne, správa sociálnych sietí od 390 € mesačne a prezentačný web od 1 190 €, všetko bez DPH.",'Všetky ceny nájdete v <a href="/cennik/">cenníku služieb</a>. Presnú ponuku pripravíme po bezplatnom audite.']},
               {"q":"Pracujete aj pre malé firmy a živnostníkov?","a":["Áno. Pracujeme pre živnostníkov, miestne prevádzky a e-shopy rovnako ako pre veľké značky. Rozsah prác nastavíme podľa vášho rozpočtu."]},
               {"q":"Pracujete len pre firmy zo Senice?","a":["Nie. Sídlime v Senici, ale pracujeme pre klientov z celého Slovenska, z Česka a z Chorvátska. Stretneme sa osobne alebo online."]},
               {"q":"Ako rýchlo vieme začať?","a":["Do 24 hodín sa ozveme a dohodneme si bezplatný audit. Prvé kampane zvyčajne spúšťame do dvoch až troch týždňov od schválenia ponuky."]}],
        "cta_t":"Hľadáte marketingovú agentúru v Senici?","cta_l":"Napíšte nám, čo má marketing vašej firme priniesť. Do 24 hodín sa ozveme a dohodneme stretnutie v našej kancelárii v Senici alebo online. Prvé stretnutie je bezplatný audit."})

NO_OFFICE=lambda loc,gen:{"q":f"Máte kanceláriu {loc}?","a":[f"Nie. Kancelárie máme v Bratislave v Nivy Tower a v Senici na Hurbanovej 40. S firmami {gen} pracujeme online a na dôležité stretnutia prídeme osobne.","Všetko podstatné riešime cez videohovory, zdieľané reporty a jeden stály kontakt, takže vzdialenosť pri spolupráci nepocítite."]}
PRICE_Q=lambda loc:{"q":f"Koľko stojí marketingová agentúra {loc}?","a":["Ceny máme rovnaké pre celé Slovensko. Správa Google Ads stojí od 290 € mesačne, správa sociálnych sietí od 390 € mesačne a prezentačný web od 1 190 €, všetko bez DPH.",'Všetky ceny nájdete v <a href="/cennik/">cenníku služieb</a>. Presnú ponuku pripravíme po bezplatnom audite.']}
START_Q={"q":"Ako rýchlo vieme začať?","a":["Do 24 hodín sa ozveme a dohodneme si bezplatný audit. Prvé kampane zvyčajne spúšťame do dvoch až troch týždňov od schválenia ponuky."]}
CITIES={
 "nitra":dict(name="Nitra",loc="v Nitre",gen="z Nitry",adj="nitrianske",area=["Nitriansky kraj"],refs_order=[3,2,0,1,4],
  lead="UPVISION je online marketingová a IT agentúra, ktorá funguje od roku 2015. Firmám v Nitre a v Nitrianskom kraji spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e-shopy, robíme SEO a nasadzujeme AI riešenia. Stretneme sa online, u vás alebo v našej kancelárii v Bratislave.",
  why0="Poľnohospodárstvo poznáme z praxe: pre Syngentu spravujeme sociálne siete s dosahom 6,5 mil.+ impresií ročne.",
  local_eb="Nitra a okolie",local_title="Mesto poľnohospodárstva, výstav a priemyslu",
  local=["Nitra je centrom slovenského poľnohospodárstva. Agro firmám, predajcom techniky a potravinárom pripravujeme obsah a kampane, ktoré hovoria jazykom pestovateľov, rovnako ako pre Syngentu.",
         "Vystavovateľom pomáhame vyťažiť z veľtrhov viac: kampaň pred výstavou, obsah počas nej a zber kontaktov po nej.",
         "Výrobným firmám a ich dodávateľom staviame weby a kampane na získavanie dopytov a zamestnancov.",
         "Miestnym službám cielime reklamu na Nitru, Zlaté Moravce, Šaľu a okolie."],
  faq=[{"q":"Máte skúsenosti s marketingom pre poľnohospodárstvo?","a":["Áno. Pre Syngentu, svetového producenta prípravkov na ochranu rastlín a osív, spravujeme sociálne siete na slovenskom a českom trhu a staráme sa aj o obsah webu."]},
       {"q":"Vieme sa stretnúť osobne?","a":["Áno. Z Nitry je to do našej kancelárie v Bratislave približne hodina cesty. Radi prídeme aj za vami alebo sa spojíme online."]}]),
 "trnava":dict(name="Trnava",loc="v Trnave",gen="z Trnavy",adj="trnavské",area=["Trnavský kraj"],refs_order=[2,1,0,3,4],
  lead="UPVISION je online marketingová a IT agentúra z Trnavského kraja s kanceláriami v Senici a v Bratislave. Od roku 2015 spravujeme firmám z Trnavy a okolia Google Ads a Meta Ads, sociálne siete, tvoríme weby a e-shopy, robíme SEO a nasadzujeme AI riešenia.",
  why0="Sme z Trnavského kraja. Kanceláriu máme v Senici aj v Bratislave, do Trnavy to máme z oboch blízko.",
  local_eb="Trnava a Trnavský kraj",local_title="Agentúra z vášho kraja",
  local=["Naša kancelária v Senici je v Trnavskom kraji, takže za klientmi z Trnavy, Piešťan, Hlohovca či Galanty prídeme osobne bez dlhého plánovania.",
         "Trnava leží medzi Bratislavou a Nitrou a konkurencia z oboch miest sa tu stretáva. Pomôžeme vám byť viditeľní v meste aj v celom kraji.",
         "Výrobným firmám a dodávateľom automobilového priemyslu staviame weby a B2B kampane na dopyty a nábor.",
         "Kúpeľom, hotelom a službám v Piešťanoch a okolí plánujeme kampane pre slovenských aj zahraničných hostí."],
  faq=[{"q":"Máte kanceláriu v Trnave?","a":["Priamo v Trnave nie. Kanceláriu máme v Senici v Trnavskom kraji a v Bratislave v Nivy Tower. Do Trnavy prídeme z oboch do hodiny."]},
       {"q":"Robíte aj kampane pre zahraničných zákazníkov?","a":["Áno. Náš web aj kampane pripravujeme v slovenčine, češtine, angličtine, nemčine a ukrajinčine a klientov máme aj v Česku a Chorvátsku."]}],no_office=False),
 "topolcany":dict(name="Topoľčany",loc="v Topoľčanoch",gen="z Topoľčian",adj="topoľčianske",area=["Nitriansky kraj","Ponitrie"],refs_order=[2,3,1,0,4],
  lead="UPVISION je online marketingová a IT agentúra, ktorá funguje od roku 2015. Firmám v Topoľčanoch a na Ponitrí spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e-shopy, robíme SEO a nasadzujeme AI riešenia. Stretneme sa online, u vás alebo v našej kancelárii v Bratislave či v Senici.",
  why0="Miestnej firme vieme priniesť zákazníkov z celého Slovenska: reklamu, web aj meranie robí jeden tím.",
  local_eb="Topoľčany a Ponitrie",local_title="Menšie mesto, zákazníci z celého Slovenska",
  local=["V okresnom meste je miestny trh rýchlo vyčerpaný. Výrobcom, predajcom a e-shopom z Topoľčian pomáhame predávať po celom Slovensku, aby rast nezávisel len od okolia.",
         "Nábytkárom, stolárom a výrobným firmám z regiónu staviame weby a kampane, ktoré prinášajú dopyty od koncových zákazníkov aj od odberateľov.",
         "Miestnym službám, ambulanciám a prevádzkam cielime reklamu na Topoľčany, Partizánske, Bánovce nad Bebravou a okolie a staráme sa o firemný profil na Googli.",
         "Firmám, ktoré hľadajú ľudí, pripravujeme náborové kampane a kariérne stránky."],
  faq=[{"q":"Oplatí sa online marketing aj firme z menšieho mesta?","a":["Áno. Reklamu cielime presne na okolie alebo naopak na celé Slovensko, takže platíte len za ľudí, ktorí môžu byť vašimi zákazníkmi. Začať sa dá jednou službou a menším rozpočtom."]},
       {"q":"Vieme sa stretnúť osobne?","a":["Áno. Radi prídeme za vami do Topoľčian, prípadne sa stretneme v našej kancelárii v Bratislave alebo v Senici. Bežnú spoluprácu vedieme online."]}]),

}
def _city(key):
    C=CITIES[key]; slug="marketingova-agentura-"+key
    faq=([NO_OFFICE(C["loc"],C["gen"])] if C.get("no_office",True) else [])+C["faq"]+[PRICE_Q(C["loc"]),{"q":"S akými firmami pracujete?","a":["Pracujeme pre malé a stredné firmy aj pre veľké značky. Medzi našich klientov patria Deutsche Telekom, Syngenta, Schweppes, Finanzpartner alebo SLNCO.",'Výsledky si pozrite v <a href="/referencie/">prípadových štúdiách</a>.']},START_Q]
    return city_page({"crumb":"Marketingová agentúra "+C["name"],"h1":["Marketingová agentúra"],"hl":f'pre firmy {C["loc"]}.',"city":C["name"],"area":C["area"],
        "url":f"https://www.upvision.sk/{slug}/","schema_name":f'Online marketingová agentúra pre firmy {C["loc"]}',"lead":C["lead"],"refs_order":C["refs_order"],
        "svc_title":f'Online marketing pre {C["adj"]} firmy',"svc_lead":"Celý marketing od jedného tímu. Vyberiete si jednu službu alebo nám zveríte všetko.",
        "why_title":f'Prečo si firmy {C["gen"]} vyberajú UPVISION',"why":[C["why0"]]+WHY,
        "local_eb":C["local_eb"],"local_title":C["local_title"],"local":C["local"],
        "faq_title":f'Otázky firiem {C["gen"]}',"faq":faq,
        "cta_t":f'Hľadáte marketingovú agentúru {C["loc"]}?',"cta_l":"Napíšte nám, čo má marketing vašej firme priniesť. Do 24 hodín sa ozveme a dohodneme stretnutie online alebo osobne. Prvé stretnutie je bezplatný audit."})
for _k in CITIES: page("marketingova-agentura-"+_k,"Marketingová agentúra "+CITIES[_k]["name"])((lambda k:(lambda:_city(k)))(_k))

# ---------- Industry pages (odvetvia) ----------
PRICE_NOTE='Všetky ceny nájdete v <a href="/cennik/">cenníku služieb</a>. Presnú ponuku pripravíme po bezplatnom audite.'
IND_START={"q":"Ako rýchlo vieme začať?","a":["Do 24 hodín sa ozveme a dohodneme si bezplatný audit. Prvé kampane zvyčajne spúšťame do dvoch až troch týždňov od schválenia ponuky."]}
IND_PAGES={
 "marketing-pre-fotovoltiku":dict(name="Fotovoltika",title="Marketing pre fotovoltiku",eyebrow="Odvetvie: fotovoltika a solárne riešenia",
  h1=["Marketing pre fotovoltiku,"],hl="ktorý prináša dopyty.",
  lead="Firmám, ktoré montujú fotovoltiku, batérie a tepelné čerpadlá, prinášame každý mesiac dopyty od ľudí, ktorí inštaláciu naozaj plánujú. Reklamu, vstupnú stránku aj meranie robí jeden tím.",
  stats=[("160+","kvalifikovaných dopytov mesačne pre SLNCO"),("1 340+","dopytov od začiatku spolupráce so SLNCO"),("SK + HU","dvojjazyčné kampane pre juh Slovenska")],
  intro=("Dopyty na fotovoltiku","nenecháme na náhodu.","Fotovoltika je veľký nákup a ľudia sa rozhodujú týždne. Preto ich oslovíme viackrát, odpovieme na ich otázky a zmeriame, z ktorej reklamy prišla zákazka."),
  bens=[("Target","Dopyty od ľudí, ktorí plánujú inštaláciu","Reklamu cielime na majiteľov rodinných domov a firiem vo vašom regióne, nie na celé Slovensko."),
        ("Coins","Cena za dopyt pod kontrolou","Každý týždeň presúvame rozpočet do kampaní, ktoré prinášajú kvalitných záujemcov."),
        ("FileChartColumn","Viete, čo prináša zákazky","Dopyty napojíme na váš e-mail alebo CRM a v reporte vidíte, koľko stál každý z nich.")],
  how=("Od prvej reklamy po obhliadku","Štyri kroky, na ktorých stoja aj kampane pre SLNCO."),
  steps=[("Oslovíme majiteľov domov a firiem","Reklama na Facebooku a Instagrame s formulárom, ktorý človek vyplní za pár sekúnd.","Meta Ads · Formuláre"),
         ("Zachytíme tých, čo už hľadajú","Keď niekto hľadá fotovoltiku vo vašom okolí, uvidí vás medzi prvými.","Google Ads · Vyhľadávanie"),
         ("Presvedčíme na vstupnej stránke","Referencie, kalkulácia návratnosti a odpovede na otázky o dotáciách a zárukách.","Vstupná stránka · Kalkulačka"),
         ("Zmeriame každý dopyt","Viete, odkiaľ dopyt prišiel, koľko stál a či z neho bola zákazka.","GA4 · CRM · Report")],
  refs_title="Výsledky z fotovoltiky a tienenia",refs=["generovanie-leadov-pre-slnco-sk","generovanie-leadov-pre-markizy-sk"],
  svc=[("meta-ads","Meta Ads","Kampane s formulármi na Facebooku a Instagrame."),("google-ads","Google Ads","Reklama pre ľudí, ktorí fotovoltiku práve hľadajú."),
       ("weby-a-eshopy","Weby a vstupné stránky","Stránka, ktorá premení návštevu na dopyt."),("video-reklamy","Video reklamy a Reels","Realizácie a skúsenosti zákazníkov vo videu."),("analytika","Analytika a meranie","Prehľad o cene a kvalite každého dopytu.")],
  faq_title="Otázky firiem z fotovoltiky",
  faq=[{"q":"Koľko dopytov na fotovoltiku vieme získať?","a":["Závisí to od regiónu, rozpočtu a ponuky. Pre SLNCO prinášame viac ako 160 kvalifikovaných dopytov mesačne a od začiatku spolupráce ich bolo viac ako 1 340.",'Celý postup nájdete v <a href="/referencia/generovanie-leadov-pre-slnco-sk/">prípadovej štúdii SLNCO</a>.']},
       {"q":"Koľko stojí marketing pre fotovoltickú firmu?","a":["Správa Meta Ads stojí od 249 € mesačne, správa Google Ads od 290 € mesačne a vstupná stránka od 490 €, všetko bez DPH. Rozpočet na samotnú reklamu platíte priamo Googlu a Mete.",PRICE_NOTE]},
       {"q":"Ako zabezpečíte, aby dopyty boli kvalitné?","a":["Do formulára pridáme otázky o type strechy, spotrebe a lokalite, takže obchodník vie, komu volá. Kampane potom optimalizujeme na dopyty, z ktorých boli obhliadky, nie na najlacnejší kontakt."]},
       {"q":"Čo keď sa zmenia dotácie alebo ceny energií?","a":["Dopyt po fotovoltike sa mení spolu s dotáciami a cenami energií. Kampane, texty aj vstupnú stránku preto upravíme do niekoľkých dní a rozpočet presunieme tam, kde je záujem."]},
       {"q":"Robíte kampane aj pre viac regiónov alebo jazykov?","a":["Áno. Pre SLNCO vedieme kampane v slovenčine aj v maďarčine pre juh Slovenska. Kampane pripravíme aj pre Česko a Rakúsko."]},IND_START],
  cta=("Chcete viac dopytov na fotovoltiku?","Napíšte nám, v ktorom regióne montujete a koľko zákaziek mesačne zvládnete. Do 24 hodín sa ozveme a pripravíme bezplatný audit vašej reklamy a webu."),
  seo=("Marketing pre fotovoltiku: dopyty každý mesiac | UPVISION","Marketing pre fotovoltické firmy: Meta Ads, Google Ads, vstupné stránky a meranie. Pre SLNCO prinášame 160+ dopytov mesačne. Bezplatný audit.","marketing pre fotovoltiku")),
 "marketing-pre-zimne-zahrady-a-pergoly":dict(name="Zimné záhrady a pergoly",title="Marketing pre zimné záhrady a pergoly",eyebrow="Odvetvie: zimné záhrady, pergoly a tienenie",
  h1=["Marketing pre zimné záhrady a pergoly,"],hl="ktorý plní kalendár obhliadok.",
  lead="Výrobcom a montážnym firmám zimných záhrad, pergol, zasklenia a tienenia prinášame dopyty počas celej sezóny. Kampane pripravíme vopred, aby ste boli vidieť práve vtedy, keď ľudia vyberajú.",
  stats=[("150+","kvalifikovaných dopytov mesačne pre OKMONT"),("190+","dopytov mesačne pre Markízy"),("30+","kontaktov mesačne z Google Ads pre OKMONT")],
  intro=("Sezóna sa nezačína na jar,","ale kampaňou pred ňou.","Zimnú záhradu alebo pergolu ľudia plánujú mesiace vopred. Rozpočet preto presúvame podľa sezóny a záujemcov držíme v kontakte, kým sa rozhodnú."),
  bens=[("Clock","Kampane pripravené pred sezónou","Kreatívu, texty a vstupné stránky máme hotové skôr, než sa začne hlavný dopyt."),
        ("Camera","Realizácie, ktoré predávajú","Fotky a videá hotových stavieb sú najsilnejší argument. Natočíme ich vlastným tímom."),
        ("MailCheck","Žiadny dopyt sa nestratí","Formuláre napojíme na e-mail alebo CRM, aby sa obchodník ozval ešte v ten deň.")],
  how=("Od inšpirácie po cenovú ponuku","Postup, ktorým získavame dopyty pre výrobcov zasklenia a tienenia."),
  steps=[("Ukážeme hotové realizácie","Reklama na Facebooku a Instagrame s fotkami a videami stavieb u zákazníkov.","Meta Ads · Video"),
         ("Zachytíme aktívne hľadanie","Keď niekto hľadá zimnú záhradu, pergolu alebo markízu, nájde vás na Googli.","Google Ads · Vyhľadávanie"),
         ("Pripomenieme sa","Ľuďom, ktorí si pozreli ponuku, sa reklamou pripomenieme, kým sa rozhodujú.","Remarketing"),
         ("Vyhodnotíme sezónu","Vidíte, koľko dopytov prišlo, koľko stáli a z ktorého produktu bolo najviac zákaziek.","GA4 · Report")],
  refs_title="Výsledky zo zasklenia a tienenia",refs=["online-reklama-na-socialnych-sietach","adwords-reklama","generovanie-leadov-pre-markizy-sk","webova-stranka-pre-firmu-ok-mont"],
  svc=[("meta-ads","Meta Ads","Realizácie pred očami ľudí, ktorí plánujú stavbu."),("google-ads","Google Ads","Reklama pre ľudí, ktorí práve vyberajú dodávateľa."),
       ("weby-a-eshopy","Weby a vstupné stránky","Web s portfóliom a formulárom na cenovú ponuku."),("video-reklamy","Video reklamy a Reels","Krátke videá z montáže a hotových stavieb."),("seo","SEO a AI vyhľadávanie","Prvé miesta na hľadania s názvom produktu a mesta.")],
  faq_title="Otázky výrobcov zimných záhrad a pergol",
  faq=[{"q":"Koľko dopytov vieme získať?","a":["Pre výrobcu zimných záhrad a hliníkových systémov OKMONT prinášajú kampane na Facebooku a Instagrame viac ako 150 kvalifikovaných dopytov mesačne a Google Ads ďalších viac ako 30 kontaktov mesačne.",'Pozrite si <a href="/referencia/online-reklama-na-socialnych-sietach/">prípadovú štúdiu OKMONT</a>.']},
       {"q":"Kedy začať s reklamou na pergoly a zimné záhrady?","a":["Najlepšie niekoľko týždňov pred sezónou, keď ľudia zbierajú inšpiráciu a ponuky. Mimo sezóny sa oplatí menší rozpočet na budovanie zoznamu záujemcov a na produkty, ktoré sa predávajú celý rok."]},
       {"q":"Koľko stojí marketing pre firmu so zimnými záhradami?","a":["Správa Meta Ads stojí od 249 € mesačne, správa Google Ads od 290 € mesačne a prezentačný web od 1 190 €, všetko bez DPH. Rozpočet na samotnú reklamu platíte priamo Googlu a Mete.",PRICE_NOTE]},
       {"q":"Pomôžete nám aj s fotkami a videami realizácií?","a":["Áno. Scenár, natáčanie aj strih robí náš vlastný tím. Krátke video stojí od 119 € za kus a deň foto a video produkcie od 490 €, bez DPH."]},
       {"q":"Vieme cieliť len na regióny, kde montujeme?","a":["Áno. Reklamu zobrazujeme len v okresoch a krajoch, kam chodíte montovať, takže neplatíte za dopyty, ktoré by ste odmietli."]},IND_START],
  cta=("Chcete plný kalendár obhliadok?","Napíšte nám, čo vyrábate a kde montujete. Do 24 hodín sa ozveme a pripravíme bezplatný audit vašej reklamy a webu."),
  seo=("Marketing pre zimné záhrady a pergoly | UPVISION","Marketing pre výrobcov zimných záhrad, pergol a tienenia. Pre OKMONT prinášame 150+ dopytov mesačne z Meta Ads. Bezplatný audit reklamy a webu.","marketing pre zimné záhrady a pergoly")),
 "marketing-pre-e-shopy":dict(name="E-shopy",title="Marketing pre e-shopy",eyebrow="Odvetvie: e-shopy a online predaj",
  h1=["Marketing pre e-shopy,"],hl="ktorý zvyšuje objednávky.",
  lead="E-shopom spravujeme Google Ads a Meta Ads, produktové kampane, SEO aj samotný e-shop. Kampane riadime podľa marží a návratnosti, nie podľa počtu klikov.",
  stats=[("440 %","nárast nákupov pre X-BIONIC"),("1 166 %","priemerná mesačná návratnosť reklamy e-shopu s prírodnou kozmetikou"),("21 500+","objednávok zákazníkov toho istého e-shopu")],
  intro=("Reklama, ktorá sa počíta","v objednávkach.","Návštevnosť sama nič nezarobí. Sledujeme tržby, maržu a podiel nákladov na obrate a podľa nich rozhodujeme, kam pôjde rozpočet."),
  bens=[("ShoppingCart","Produktové kampane podľa marží","Viac rozpočtu dostanú produkty, ktoré zarábajú, nie tie, ktoré majú len veľa klikov."),
        ("TrendingUp","E-shop, ktorý lepšie predáva","Upravíme kategórie, produktové stránky a košík, aby nakúpilo viac návštevníkov."),
        ("BarChart3","Čísla, ktorým rozumiete","Report s tržbami, návratnosťou reklamy a podielom nákladov na obrate každý mesiac.")],
  how=("Od prvého kliknutia po opakovaný nákup","Reklamu, e-shop aj meranie robí jeden tím, takže na seba nadväzujú."),
  steps=[("Privedieme kupujúcich","Produktové kampane na Googli pre ľudí, ktorí hľadajú konkrétny tovar.","Google Ads · Shopping · Performance Max"),
         ("Oslovíme nových zákazníkov","Reklama na Facebooku a Instagrame s vaším katalógom produktov.","Meta Ads · Katalóg"),
         ("Dotiahneme nákup","Ľuďom, ktorí odišli z košíka, tovar pripomenieme reklamou aj e-mailom.","Remarketing · E-mailing"),
         ("Zmeriame návratnosť","Viete, ktorá kampaň priniesla objednávky a koľko stála.","GA4 · Meranie konverzií")],
  refs_title="Výsledky e-shopov",refs=["ppc-reklamy-pre-x-bionic","ppc-kampane-pre-eshop-s-prirodnou-kozmetikou","ecommerce-strategia-pre-solo-spirits"],
  svc=[("google-ads","Google Ads","Shopping a Performance Max kampane zamerané na predaj."),("meta-ads","Meta Ads","Katalógové kampane na Facebooku a Instagrame."),
       ("weby-a-eshopy","Weby a e-shopy","Nový e-shop alebo úpravy toho súčasného."),("seo","SEO a AI vyhľadávanie","Kategórie a produkty na prvých miestach v Googli."),("analytika","Analytika a meranie","Presné dáta o tržbách aj pri obmedzení cookies.")],
  faq_title="Otázky majiteľov e-shopov",
  faq=[{"q":"Aké výsledky dosahujete pre e-shopy?","a":["Pre X-BIONIC sme zvýšili počet nákupov o 440 %. E-shop s prírodnou kozmetikou dosahuje priemernú mesačnú návratnosť reklamy 1 166 % a prijal viac ako 21 500 objednávok.",'Podrobnosti nájdete v <a href="/referencia/ppc-reklamy-pre-x-bionic/">prípadovej štúdii X-BIONIC</a>.']},
       {"q":"Koľko stojí marketing pre e-shop?","a":["Správa Google Ads stojí od 290 € mesačne a správa Meta Ads od 249 € mesačne, bez DPH. Rozpočet na samotnú reklamu platíte priamo Googlu a Mete. Tvorba e-shopu stojí od 2 790 € bez DPH.",PRICE_NOTE]},
       {"q":"S akými platformami pracujete?","a":["Kampane a meranie nastavíme na akejkoľvek bežnej platforme vrátane Shoptetu, Shopify a WooCommerce. Nové e-shopy staviame tak, aby boli od začiatku prepojené s reklamou a analytikou.",'Porovnanie platforiem nájdete v článku <a href="/kolko-stoji-e-shop/">Koľko stojí e-shop</a>.']},
       {"q":"Podľa čoho vyhodnocujete kampane?","a":["Podľa tržieb, návratnosti reklamy (ROAS) a podielu nákladov na obrate (PNO). Ak nám poskytnete marže, optimalizujeme kampane na zisk, nie iba na obrat."]},
       {"q":"Pomôžete aj s predajom v zahraničí?","a":["Áno. Kampane aj texty pripravujeme v češtine, angličtine, nemčine a ukrajinčine a klientov máme aj v Česku a Chorvátsku."]},IND_START],
  cta=("Chcete viac objednávok z e-shopu?","Napíšte nám adresu e-shopu a čo chcete zlepšiť. Do 24 hodín sa ozveme a pripravíme bezplatný audit kampaní, e-shopu a merania."),
  seo=("Marketing pre e-shopy: viac objednávok | UPVISION","Marketing pre e-shopy: Google Ads, Meta Ads, SEO a úpravy e-shopu podľa marží a návratnosti. X-BIONIC: +440 % nákupov. Bezplatný audit.","marketing pre e-shopy")),
 "marketing-pre-salony-a-kliniky":dict(name="Salóny a kliniky",title="Marketing pre salóny a kliniky",eyebrow="Odvetvie: salóny, kliniky a služby vo vašom meste",
  h1=["Marketing pre salóny a kliniky,"],hl="ktorý plní rezervácie.",
  lead="Kozmetickým salónom, ambulanciám, klinikám a miestnym službám prinášame nových klientov z okolia. Lokálne kampane na Googli a Instagrame, profil v Mapách a web s online rezerváciou robí jeden tím.",
  stats=[("+50 %","nových používateľov webu pre chirurgické centrum Proktovena"),("500k+","impresií mesačne pre Akupiercing"),("500+","spustených reklám pre kozmetický salón Henima")],
  intro=("Ľudia z okolia si vyberú toho,","koho nájdu a komu veria.","Pri službách rozhoduje vzdialenosť, recenzie a prvý dojem. Postaráme sa, aby vás ľudia z vášho mesta našli, videli výsledky vašej práce a objednali sa na pár kliknutí."),
  bens=[("MapPin","Reklama len vo vašom okolí","Cielime na mesto a mestské časti, odkiaľ k vám klienti naozaj chodia."),
        ("Instagram","Profil, ktorý presvedčí","Príspevky, Reels a ukážky premien, vďaka ktorým si vás ľudia vyberú."),
        ("ClipboardCheck","Rezervácia bez telefonovania","Web s online rezerváciou a meraním, z ktorej reklamy klient prišiel.")],
  how=("Od vyhľadania po rezerváciu","Postup, ktorý používame pre salóny aj zdravotnícke zariadenia."),
  steps=[("Budete vidieť v Googli a Mapách","Firemný profil na Googli, recenzie a reklama na hľadania s názvom mesta.","Google Ads · Lokálne SEO"),
         ("Oslovíme ľudí z okolia","Reklama na Instagrame a Facebooku pre ľudí vo vašom meste.","Meta Ads · Reels"),
         ("Uľahčíme objednanie","Stránka služby s cenou, ukážkami a tlačidlom na rezerváciu.","Web · Rezervačný systém"),
         ("Zmeriame rezervácie","Viete, koľko rezervácií a telefonátov priniesla každá kampaň.","GA4 · Meranie konverzií")],
  refs_title="Výsledky salónov a kliník",refs=["ppc-reklamy-pre-kozmeticky-salon","ppc-reklama-pre-chirurgicke-centrum","instagram-reklama-a-sprava-social-media","webova-stranka-pre-chirurgicke-centrum"],
  svc=[("google-ads","Google Ads","Reklama pre ľudí, ktorí hľadajú službu vo vašom meste."),("meta-ads","Meta Ads","Kampane na Instagrame a Facebooku pre vaše okolie."),
       ("socialne-siete","Sociálne siete","Pravidelný obsah, ktorý buduje dôveru."),("seo","SEO a AI vyhľadávanie","Lokálne SEO, firemný profil na Googli a recenzie."),("weby-a-eshopy","Weby a e-shopy","Web s online rezerváciou.")],
  faq_title="Otázky salónov a kliník",
  faq=[{"q":"Aké výsledky máte so salónmi a klinikami?","a":["Pre kozmetický salón Henima sme spustili viac ako 500 reklám zameraných na online rezervácie. Chirurgickému centru Proktovena pribudlo medziročne 50 % nových používateľov webu a Akupiercing oslovuje na Instagrame viac ako 500-tisíc zobrazení mesačne.",'Pozrite si <a href="/referencia/ppc-reklamy-pre-kozmeticky-salon/">prípadovú štúdiu salónu Henima</a>.']},
       {"q":"Koľko stojí marketing pre salón alebo kliniku?","a":["Správa Meta Ads stojí od 249 € mesačne, správa Google Ads od 290 € mesačne, správa sociálnych sietí od 390 € mesačne a priebežné lokálne SEO od 119 € mesačne, všetko bez DPH. Rozpočet na samotnú reklamu platíte priamo Googlu a Mete.",PRICE_NOTE]},
       {"q":"Staráte sa aj o firemný profil na Googli a recenzie?","a":["Áno. Profil založíme alebo upravíme, pravidelne ho aktualizujeme a pomôžeme vám získavať recenzie od spokojných klientov. Nastavenie lokálneho SEO stojí od 149 € bez DPH."]},
       {"q":"Viete robiť reklamu na zdravotné a estetické výkony?","a":["Áno. Google aj Meta majú pre zdravotné a estetické služby vlastné pravidlá, napríklad pri fotkách pred a po. Kampane pripravujeme tak, aby im vyhoveli a reklamy neboli zamietané."]},
       {"q":"Oplatí sa reklama aj malej prevádzke?","a":["Áno. Reklamu zobrazujeme len ľuďom vo vašom okolí, takže aj menší rozpočet stačí na pravidelný prísun nových klientov. Začať sa dá jednou službou."]},IND_START],
  cta=("Chcete viac rezervácií?","Napíšte nám, akú prevádzku máte a v ktorom meste. Do 24 hodín sa ozveme a pripravíme bezplatný audit vášho profilu, reklamy a webu."),
  seo=("Marketing pre salóny a kliniky: viac rezervácií | UPVISION","Marketing pre kozmetické salóny, kliniky a ambulancie: lokálne kampane na Googli a Instagrame, profil v Mapách a web s rezerváciou. Bezplatný audit.","marketing pre salóny a kliniky")),
 "marketing-pre-vyrobne-a-b2b-firmy":dict(name="Výrobné a B2B firmy",title="Marketing pre výrobné a B2B firmy",eyebrow="Odvetvie: výrobné a B2B firmy",
  h1=["B2B marketing pre výrobné firmy,"],hl="ktorý prináša dopyty.",
  lead="Výrobným firmám, veľkoobchodom a dodávateľom služieb pre firmy pomáhame osloviť ľudí, ktorí o nákupe rozhodujú. Web, obsah, sociálne siete a reklama pracujú spolu, kým z kontaktu nevznikne dopyt.",
  stats=[("764","B2B dopytov z kampaní pre ZIZA.sk"),("6,5 mil.+","impresií ročne na sociálnych sieťach Syngenty"),("5 jazykov","weby a kampane v slovenčine, češtine, angličtine, nemčine a ukrajinčine")],
  intro=("V B2B sa nerozhoduje za deň,","preto budujeme dôveru postupne.","Nákup vo firme schvaľuje viac ľudí a trvá týždne až mesiace. Oslovíme tých správnych, ukážeme im referencie a odborný obsah a zostaneme v kontakte až po dopyt."),
  bens=[("UsersRound","Oslovíme ľudí, ktorí rozhodujú","Cielime podľa odvetvia, veľkosti firmy a pozície, nie na širokú verejnosť."),
        ("Handshake","Obsah, ktorý buduje dôveru","Prípadové štúdie, odborné články a videá z výroby namiesto všeobecných sloganov."),
        ("Workflow","Dopyty priamo k obchodníkom","Formuláre napojíme na CRM, aby sa obchod ozval včas a žiadny kontakt sa nestratil.")],
  how=("Od prvého kontaktu po dopyt","Postup pre firmy s dlhším obchodným cyklom."),
  steps=[("Nájdeme rozhodujúcich ľudí","Reklama v Googli a na sociálnych sieťach cielená na firmy z vášho odvetvia.","Google Ads · Meta Ads"),
         ("Ukážeme, čo viete","Web a obsah, ktoré zrozumiteľne vysvetlia vaše produkty a ukážu referencie.","Web · Prípadové štúdie · SEO"),
         ("Zostaneme v kontakte","Remarketing a e-mailing pripomínajú vašu firmu počas celého rozhodovania.","Remarketing · E-mailing"),
         ("Odovzdáme dopyt obchodu","Dopyt príde do CRM s informáciou, z ktorej kampane prišiel.","CRM · Automatizácia")],
  refs_title="Výsledky z B2B a výroby",refs=["lead-generation-kampane-pre-ziza-sk","sprava-socials-pre-svetoveho-producenta-pripravkov-na-ochranu-rastlin","sprava-socialnych-sieti-facebook-a-instagram","vytvorenie-webovej-stranky"],
  svc=[("weby-a-eshopy","Weby a e-shopy","Firemný web s jazykovými verziami a napojením na CRM."),("socialne-siete","Sociálne siete","LinkedIn, Facebook a Instagram pre firemnú značku."),
       ("google-ads","Google Ads","Reklama pre firmy, ktoré hľadajú dodávateľa."),("seo","SEO a AI vyhľadávanie","Aby vás našli v Googli aj v odpovediach AI."),("ai-riesenia","AI a automatizácia","Spracovanie dopytov bez ručnej práce.")],
  faq_title="Otázky výrobných a B2B firiem",
  faq=[{"q":"Funguje online marketing aj v B2B?","a":["Áno, len sa meria inak ako pri e-shope. Cieľom je kvalitný dopyt od správnej firmy, nie okamžitý nákup. Pre ZIZA.sk priniesli obsah a kampane na Facebooku a Instagrame 764 B2B dopytov.",'Pozrite si <a href="/referencia/lead-generation-kampane-pre-ziza-sk/">prípadovú štúdiu ZIZA.sk</a>.']},
       {"q":"Koľko stojí marketing pre výrobnú alebo B2B firmu?","a":["Prezentačný web stojí od 1 190 €, správa sociálnych sietí od 390 € mesačne a správa Google Ads od 290 € mesačne, všetko bez DPH. Rozpočet na samotnú reklamu platíte priamo reklamným platformám.",PRICE_NOTE]},
       {"q":"Pracujete aj pre veľké firmy a korporácie?","a":["Áno. Medzi našich klientov patria Deutsche Telekom, Syngenta a Schweppes. Poznáme schvaľovacie procesy aj prácu s centrálou.",'Viac na stránke <a href="/spolupraca-pre-korporacie/">Spolupráca pre korporácie</a>.']},
       {"q":"Pomôžete nám aj s predajom do zahraničia?","a":["Áno. Weby a kampane pripravujeme v slovenčine, češtine, angličtine, nemčine a ukrajinčine a klientov máme aj v Česku a Chorvátsku."]},
       {"q":"Vieme cez marketing hľadať aj zamestnancov?","a":["Áno. Výrobným firmám pripravujeme kariérne stránky a náborové kampane.",'Viac na stránke <a href="/naborovy-marketing/">Náborový marketing</a>.']},IND_START],
  cta=("Chcete viac dopytov od firiem?","Napíšte nám, čo vyrábate alebo dodávate a komu. Do 24 hodín sa ozveme a pripravíme bezplatný audit vášho webu a marketingu."),
  seo=("B2B marketing pre výrobné firmy: viac dopytov | UPVISION","B2B marketing pre výrobné firmy a dodávateľov: web, obsah, sociálne siete a reklama, ktoré oslovia ľudí rozhodujúcich o nákupe. Bezplatný audit.","B2B marketing")),
 "naborovy-marketing":dict(name="Nábor zamestnancov",title="Náborový marketing",eyebrow="Odvetvie: veľké firmy a nábor zamestnancov",
  h1=["Náborový marketing,"],hl="ktorý privedie uchádzačov.",
  lead="Firmám a personálnym agentúram staviame kariérne weby a vedieme náborové kampane na sociálnych sieťach. Oslovíme aj ľudí, ktorí prácu aktívne nehľadajú, a odpovede pošleme priamo do vášho HR systému.",
  stats=[("53 295","reakcií od kandidátov na job portáli LUGERA"),("964","pracovných ponúk zverejnených na tom istom portáli"),("100 000","návštev portálu ročne")],
  intro=("Dobrí ľudia inzeráty nečítajú,","preto ideme za nimi.","Väčšina vhodných kandidátov má prácu a ponuky nehľadá. Oslovíme ich tam, kde trávia čas, ukážeme im vašu firmu zvnútra a reakciu im umožníme poslať za pár sekúnd."),
  bens=[("UserRound","Uchádzači, ktorí prácu nehľadajú","Kampane na Facebooku, Instagrame a TikToku cielené podľa regiónu a profesie."),
        ("PanelsTopLeft","Kariérny web, ktorý presvedčí","Voľné pozície, benefity a ľudia z firmy na jednom mieste, s jednoduchou odpoveďou z mobilu."),
        ("Plug","Odpovede priamo v HR systéme","Kariérny web prepojíme s vaším náborovým systémom cez API, bez prepisovania.")],
  how=("Od reklamy po pohovor","Vychádzame zo skúseností s kariérnymi webmi pre DTSE zo skupiny Deutsche Telekom a pre LUGERA."),
  steps=[("Oslovíme vhodných ľudí","Reklama na sociálnych sieťach pre ľudí z regiónu a odboru, ktorý potrebujete.","Meta Ads · TikTok Ads"),
         ("Ukážeme firmu zvnútra","Krátke videá s ľuďmi z tímu a z pracoviska, ktoré odpovedia na otázky uchádzačov.","Video · Reels"),
         ("Uľahčíme odpoveď","Formulár, ktorý uchádzač vyplní z mobilu aj bez životopisu.","Kariérny web · Formulár"),
         ("Pošleme kandidáta do HR systému","Každá reakcia sa uloží do vášho systému a vidíte, z ktorej kampane prišla.","API · Meranie")],
  refs_title="Kariérne weby a náborové portály",refs=["webova-platforma-s-integraciou-hr-systemu-pre-dtse","tvorba-webstranky-pre-lugera-chorvatsko-efektivny-job-portal","webova-stranka-pre-personalnu-agenturu-talent-solutions","webova-stranka-pre-personalnu-agenturu-storadis-hr"],
  svc=[("weby-a-eshopy","Weby a e-shopy","Kariérny web alebo job portál napojený na HR systém."),("meta-ads","Meta Ads","Náborové kampane na Facebooku a Instagrame."),
       ("video-reklamy","Video reklamy a Reels","Videá, ktoré ukážu firmu očami zamestnancov."),("socialne-siete","Sociálne siete","Značka zamestnávateľa budovaná dlhodobo."),("analytika","Analytika a meranie","Cena za uchádzača podľa kampane a pozície.")],
  faq_title="Otázky k náborovému marketingu",
  faq=[{"q":"Čo je náborový marketing?","a":["Náborový marketing využíva reklamu, obsah a kariérny web na to, aby firma získala uchádzačov o prácu. Na rozdiel od inzerátu oslovuje aj ľudí, ktorí prácu aktívne nehľadajú."]},
       {"q":"Aké skúsenosti s náborom máte?","a":["Pre DTSE zo skupiny Deutsche Telekom sme postavili kariérny web prepojený s HR systémom Datacruit. Job portál pre personálnu agentúru LUGERA v Chorvátsku zaznamenal 53 295 reakcií od kandidátov na 964 pracovných ponúk.",'Pozrite si <a href="/referencia/tvorba-webstranky-pre-lugera-chorvatsko-efektivny-job-portal/">prípadovú štúdiu LUGERA</a>.']},
       {"q":"Koľko stojí náborová kampaň?","a":["Správa Meta Ads stojí od 249 € mesačne a krátke náborové video od 119 € za kus, bez DPH. Rozpočet na samotnú reklamu platíte priamo reklamným platformám. Kariérny web a napojenie na HR systém naceníme podľa rozsahu, integrácie stoja od 390 € bez DPH.",PRICE_NOTE]},
       {"q":"Viete kariérny web prepojiť s naším HR systémom?","a":["Áno. Kariérne weby prepájame s náborovými systémami cez API, takže pozície sa na webe aktualizujú samy a odpovede uchádzačov prichádzajú priamo do systému."]},
       {"q":"Hodí sa to aj na robotnícke a výrobné pozície?","a":["Áno. Práve pri týchto pozíciách fungujú kampane na Facebooku, Instagrame a TikToku s jednoduchým formulárom, pretože uchádzači často nemajú pripravený životopis a odpovedajú z mobilu."]},IND_START],
  cta=("Potrebujete obsadiť pozície?","Napíšte nám, koho hľadáte a v ktorom regióne. Do 24 hodín sa ozveme a navrhneme náborovú kampaň alebo úpravy kariérneho webu."),
  seo=("Náborový marketing: kampane a kariérne weby | UPVISION","Náborový marketing pre firmy a personálne agentúry: kariérne weby napojené na HR systém a náborové kampane na sociálnych sieťach. Bezplatná konzultácia.","náborový marketing")),
}
IND_COMMON={"more":"Ďalšie odvetvia, ktorým rozumieme","corp":"Marketing pre korporácie","svc_title":"Služby, ktoré pre vaše odvetvie spájame","country":"Slovensko"}
def ind_local(slug,L=None):
    """Page data in the language L (data/odvetvia-i18n/<lang>.json); icons, service slugs and case studies come from the Slovak page."""
    c=dict(IND_PAGES[slug])
    if not L: return c,IND_COMMON,{k:v["title"] for k,v in IND_PAGES.items()}
    t=L["pages"][slug]; K=L["common"]
    fill=lambda x:x.replace("{PRICE}",K["price"])
    c.update(title=t["title"],eyebrow=t["eyebrow"],h1=t["h1"],hl=t["hl"],lead=t["lead"],intro=tuple(t["intro"]),how=tuple(t["how"]),refs_title=t["refs_title"],faq_title=t["faq_title"],cta=tuple(t["cta"]),seo=tuple(t["seo"]),
             stats=[(v,l) for v,l in zip(t.get("stat_values") or [x[0] for x in c["stats"]],t["stats"])],
             bens=[(o[0],n[0],n[1]) for o,n in zip(c["bens"],t["bens"])],steps=[tuple(x) for x in t["steps"]],
             svc=[(o[0],n[0],n[1]) for o,n in zip(c["svc"],t["svc"])],
             faq=[{"q":f["q"],"a":[fill(x) for x in f["a"]]} for f in t["faq"]]+[{"q":K["start_q"],"a":[K["start_a"]]}])
    return c,K,{k:v["title"] for k,v in L["pages"].items()}
def ind_links(current,K,titles):
    ls=", ".join(f'<a href="/{k}/">{titles[k]}</a>' for k in IND_PAGES if k!=current)
    ls+=f', <a href="/spolupraca-pre-korporacie/">{K["corp"]}</a>'
    return f'<p class="upv-cities" style="margin:32px 0 0;font-size:16px;line-height:1.6;color:#5B5B5B">{K["more"]}: {ls}.</p>'
def ind_schema(c,url,K):
    data={"@context":"https://schema.org","@type":"Service","name":c["title"],"serviceType":"Online marketing","url":url,"description":c["seo"][1],
          "provider":{"@id":"https://www.upvision.sk/#organization"},"areaServed":[{"@type":"Country","name":K["country"]}],
          "audience":{"@type":"BusinessAudience","name":c["eyebrow"].split(": ",1)[1]}}
    js=json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("</","<\\/")
    return el("widget",{"html":f'<script type="application/ld+json">{js}</script>',"_title":"Štruktúrované dáta služby pre odvetvie (pre Google a AI)"},w="html")
def industry_page(slug,L=None,url=None):
    c,K,titles=ind_local(slug,L); url=url or f"https://www.upvision.sk/{slug}/"
    t1,t2,il=c["intro"]
    bens="".join(f'<div class="upv-ben"><span class="upv-ic44">{icon(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i,t,d in c["bens"])
    steps="".join(f'<li><div class="upv-fbar b{i}" style="--bar:{100-i*12}%"><h3>{t}</h3><span aria-hidden="true">{i+1:02d}</span></div><div class="upv-fdesc"><p>{d}</p><p>{tag}</p></div></li>' for i,(t,d,tag) in enumerate(c["steps"]))
    return [
        page_hero([(c["title"],None)],c["h1"],c["hl"],c["lead"],actions=audit_actions(),eyebrow_text=c["eyebrow"],children=[stats_row(c["stats"],count=False)]),
        logo_marquee(),
        section([sheader(f'{t1} <span style="color:#EC1B35">{t2}</span>',"Čo pre vás urobíme?",il),T(f'<div class="upv-bens">{bens}</div>',extra={"_title":"Čo získate"}),ind_schema(c,url,K)],"surface",title="Čo pre vás urobíme",cls="upv-page"),
        section([sheader(c["how"][0],"Ako to riešime",c["how"][1],tone="dark"),T(f'<ol class="upv-funnel">{steps}</ol>',extra={"_title":"Kroky"})],"dark",title="Ako to riešime",cls="upv-page"),
        section([sheader(c["refs_title"],"Z praxe",action=B("Všetky referencie","/referencie",style="outline",tone="light")),SC(f'[upv_ref_cards slugs="{",".join(c["refs"])}"]',"Referencie")],"light",title="Z praxe",cls="upv-page"),
        section([sheader(K["svc_title"],"Prepojené služby",action=B("Cenník služieb","/cennik/",style="outline",tone="light")),
                 T('<div class="upv-rel">'+"".join(f'<a href="{svc_href(s)}"><span class="upv-rel-t"><span>{n}</span>{icon("ArrowUpRight")}</span><span class="upv-rel-d">{d}</span></a>' for s,n,d in c["svc"])+'</div>'+ind_links(slug,K,titles),extra={"_title":"Prepojené služby"})],"white",title="Prepojené služby",cls="upv-page"),
        faq_section(c["faq_title"],c["faq"]),
        contact_section(c["cta"][0],c["cta"][1],anchor="audit",submit="Chcem bezplatný audit"),
    ]
for _k in IND_PAGES: page(_k,IND_PAGES[_k]["title"])((lambda k:(lambda:industry_page(k)))(_k))

# ---------- Lead-generation landing pages (ads) ----------
_REFS={r["slug"]:r for r in json.load(open(os.path.join(DATA,"wordpress/data/references.json")))}
def lp_ref(slug,client,cat,summ=None,stat=None,statl=None):
    """A strip for the references slider built from the case-study catalog (image is a full URL)."""
    return (client,cat,summ or _REFS[slug]["excerpt"],stat,statl,_REFS[slug]["image"],slug)
import upvlib as _lib
def lp_refs(title,lead,items):
    old=_lib.asset; _lib.asset=lambda x:x if x.startswith("http") else old(x)
    try: return refs_section(title,lead,cta="Všetky referencie",items=items)
    finally: _lib.asset=old
R_OKMONT=lp_ref("online-reklama-na-socialnych-sietach","OKMONT","Reklama na sociálnych sieťach","Výrobca zimných záhrad a hliníkových systémov potreboval pravidelný prísun kontaktov na nových zákazníkov. Kampane na Facebooku a Instagrame ich prinášajú každý mesiac.","150+","dopytov mesačne")
R_MARKIZY=lp_ref("generovanie-leadov-pre-markizy-sk","Markízy","Získavanie dopytov","Systematický marketing ako stabilný zdroj nových dopytov na markízy a tienenie.","190+","dopytov mesačne")
R_SLNCO=refs[2]
R_OKMONT_G=lp_ref("adwords-reklama","OKMONT","Google Ads","Reklama vo vyhľadávaní oslovuje ľudí, ktorí zimnú záhradu alebo hliníkový systém práve hľadajú.","30+","kontaktov mesačne")
R_XBIONIC=lp_ref("ppc-reklamy-pre-x-bionic","X-BIONIC","PPC reklama pre e-shop",None,"440 %","nárast nákupov")
R_KOZM=lp_ref("ppc-kampane-pre-eshop-s-prirodnou-kozmetikou","E-shop s prírodnou kozmetikou","PPC reklama a sociálne siete","Kampane na Googli a sociálnych sieťach riadime podľa návratnosti. E-shop prijal viac ako 21 500 objednávok.","1 166 %","priemerná mesačná návratnosť reklamy")
R_SOLO=lp_ref("ecommerce-strategia-pre-solo-spirits","SOLO SPIRITS","E-shop a stratégia","Redizajn loga, nový e-shop, SEO obsah aj správa sociálnych sietí v jednom projekte.")
R_WEBS=[lp_ref("webova-stranka-pre-advokatsku-kancelariu-devens","DEVENS","Webová stránka","Web pre advokátsku kanceláriu: od návrhu dizajnu cez programovanie až po jazykovú verziu."),
        lp_ref("webova-stranka-pre-firmu-ok-mont","OKMONT","Webová stránka","Web s prehľadným portfóliom, ktorý zrozumiteľne predstavuje zasklenie a zimné záhrady."),
        lp_ref("prezentacny-web-pre-fintech-platformu-digfin","DigFin","Prezentačný web","Prezentačný web pre fintech platformu z oblasti hypoték."),
        lp_ref("webova-stranka-pre-uctovnu-firmu-bps-group","BPS Group","Webová stránka","Web na mieru pre účtovnú firmu vrátane anglickej verzie."),
        lp_ref("rezervacny-system-webova-stranka-pre-storange-sk","Storange","Web a rezervačný systém","Web s rezerváciou skladov online pre samoobslužné skladovanie.")]
LP_MKT_PRICE=dict(label="Cena",value="od 420 €",unit="mesačne, bez DPH",text="Správa marketingu pre vašu firmu. Presný rozsah navrhneme podľa vašich cieľov. Rozpočet na samotnú reklamu platíte priamo Googlu a Mete.")
LP_FREE_WEB=dict(label="Pre nových klientov",value="Nový web zadarmo",unit="pri ročnej spolupráci",text="Ak s nami začnete spolupracovať na celý rok, nový web vám pripravíme bez poplatku za tvorbu.")
LP_PAGES={
 "marketing-pre-montazne-firmy":dict(title="Marketing pre montážne firmy",eyebrow="Pre montážne firmy",
  h1=["Montážna firma,"],hl="ktorú zákazník nájde ako prvú.",
  lead="Montážnym firmám prinášame každý mesiac dopyty od ľudí z regiónov, kde naozaj montujete. Reklamu, web aj meranie robí jeden tím.",
  cta="Chcem viac zákaziek",note="Od 420 € mesačne. Nový web zadarmo pri ročnej spolupráci.",
  stats=[("150+","dopytov mesačne pre OKMONT"),("190+","dopytov mesačne pre Markízy"),("160+","dopytov mesačne pre SLNCO")],
  bens_title=("Čo z toho budete mať","vy a vaši montéri."),
  bens=[("Search","Zákazník vás nájde ako prvú","Keď niekto vo vašom okolí hľadá montáž, uvidí vašu firmu v Googli aj v Mapách medzi prvými."),
        ("MapPin","Dopyty len odtiaľ, kde montujete","Reklamu zobrazujeme iba v okresoch a krajoch, kam chodíte. Neplatíte za dopyty, ktoré by ste odmietli."),
        ("Clock","Plný kalendár počas celého roka","Kampane pripravíme pred sezónou a mimo nej držíme záujemcov v kontakte, aby ste mali prácu naplánovanú vopred."),
        ("Coins","Viete, koľko stojí jedna zákazka","Každý dopyt zmeriame. V reporte vidíte, odkiaľ prišiel, koľko stál a či z neho bola montáž.")],
  prices=[LP_MKT_PRICE,LP_FREE_WEB],
  refs=("Montážne firmy, ktorým plníme kalendár","Čísla pochádzajú z kampaní, ktoré sme sami nastavili a riadime.",[R_OKMONT,R_MARKIZY,R_SLNCO,R_OKMONT_G]),
  form=("Chcete viac zákaziek?","Nechajte nám kontakt. Do 24 hodín sa ozveme a bezplatne vám ukážeme, kde vaša firma stráca dopyty a ako ich získať."),
  ph="napr. fotovoltika, okná, klimatizácie alebo www.vasafirma.sk",ftype="full",
  seo=("Marketing pre montážne firmy od 420 € mesačne | UPVISION","Marketing pre montážne firmy: dopyty z regiónov, kde montujete. Pre OKMONT prinášame 150+ dopytov mesačne. Nový web zadarmo pri ročnej spolupráci.","marketing pre montážne firmy")),
 "bezplatny-audit-e-shopu":dict(title="Bezplatný audit e-shopu",eyebrow="Pre e-shopy",
  h1=["Bezplatný audit e-shopu:"],hl="zistite, kde strácate objednávky.",
  lead="Prejdeme váš e-shop, reklamu aj meranie a ukážeme vám, čo zmeniť, aby z rovnakej návštevnosti prišlo viac objednávok. Audit je zadarmo a nezaväzuje vás k spolupráci.",
  cta="Chcem audit e-shopu",note="Audit je bezplatný. Ozveme sa do 24 hodín.",
  stats=[("440 %","nárast nákupov pre X-BIONIC"),("1 166 %","priemerná mesačná návratnosť reklamy e-shopu s prírodnou kozmetikou"),("21 500+","objednávok zákazníkov toho istého e-shopu")],
  bens_title=("Čo sa z auditu","dozviete."),
  bens=[("ShoppingCart","Kde e-shop stráca objednávky","Pozrieme kategórie, produktové stránky aj košík a ukážeme miesta, kde zákazníci odchádzajú bez nákupu."),
        ("Coins","Či reklama zarába","Skontrolujeme Google Ads a Meta Ads a zistíme, ktoré kampane prinášajú zisk a ktoré iba míňajú rozpočet."),
        ("BarChart3","Či sa dá veriť vašim číslam","Overíme meranie objednávok a tržieb, aby ste sa rozhodovali podľa správnych dát."),
        ("ClipboardCheck","Čo urobiť ako prvé","Dostanete zoznam krokov zoradený podľa toho, koľko vám môžu priniesť.")],
  prices=[dict(label="Audit e-shopu",value="0 €",unit="bezplatne a nezáväzne",text="Výsledky auditu s vami prejdeme osobne alebo online a zostanú vám, aj keď sa pre spoluprácu nerozhodnete."),
          dict(label="Ak budete chcieť pokračovať",value="od 420 €",unit="mesačne, bez DPH",text="Správa marketingu pre váš e-shop. Rozpočet na samotnú reklamu platíte priamo Googlu a Mete.")],
  refs=("E-shopy, ktorým zvyšujeme objednávky","Čísla pochádzajú z kampaní, ktoré sme sami nastavili a riadime.",[R_XBIONIC,R_KOZM,R_SOLO]),
  form=("Získajte bezplatný audit e-shopu","Nechajte nám kontakt a adresu e-shopu. Do 24 hodín sa ozveme a dohodneme si termín."),
  ph="www.vas-eshop.sk",ftype="audit",
  seo=("Bezplatný audit e-shopu: viac objednávok | UPVISION","Bezplatný audit e-shopu: prejdeme e-shop, reklamu aj meranie a ukážeme, kde strácate objednávky. X-BIONIC: +440 % nákupov. Ozveme sa do 24 hodín.","audit e-shopu")),
 "marketingova-agentura-2027":dict(title="Marketingová agentúra pre vašu firmu na rok 2027",eyebrow="Marketing na rok 2027",
  h1=["Marketingová agentúra"],hl="pre vašu firmu na rok 2027.",
  lead="Pripravíme vám plán marketingu na celý rok a postaráme sa o jeho splnenie: reklamu, web, obsah aj video robí jeden tím. Vy sa venujete firme a každý mesiac vidíte, čo marketing priniesol.",
  cta="Chcem plán na 2027",note="Od 420 € mesačne. Nový web zadarmo pri ročnej spolupráci.",
  stats=[("2015","rok, odkedy robíme marketing a weby pre firmy"),("4,8 / 5","hodnotenie na Clutch z 8 overených recenzií"),("1 tím","marketing aj vývoj pod jednou strechou")],
  bens_title=("Čo získate,","keď marketing zveríte nám."),
  bens=[("Compass","Plán na celý rok 2027","Ciele, kanály a rozpočet rozdelený po mesiacoch. Viete vopred, čo sa bude diať a koľko to bude stáť."),
        ("UsersRound","Jeden tím namiesto piatich dodávateľov","Reklamu, web, sociálne siete, texty aj video robia ľudia, ktorí spolu sedia a ťahajú za jeden výsledok."),
        ("FileChartColumn","Každý mesiac viete, čo to prinieslo","Zrozumiteľný report s dopytmi, tržbami a nákladmi. Bez grafov, ktorým rozumie len marketér."),
        ("ShieldCheck","Účty a dáta sú vaše","Reklamné účty, web aj všetky dáta patria od prvého dňa vám, nie agentúre.")],
  prices=[LP_MKT_PRICE,LP_FREE_WEB],
  refs=None,
  form=("Získajte plán marketingu na rok 2027","Nechajte nám kontakt. Do 24 hodín sa ozveme, prejdeme vaše ciele a pripravíme návrh plánu aj s cenou."),
  ph="napr. stavebníctvo, služby alebo www.vasafirma.sk",ftype="full",
  seo=("Marketingová agentúra pre firmu na rok 2027 | UPVISION","Hľadáte marketingovú agentúru na rok 2027? Plán na celý rok, reklama, web aj obsah od jedného tímu. Od 420 € mesačne, nový web zadarmo pri ročnej spolupráci.","marketingová agentúra")),
 "webova-stranka-za-490-eur":dict(title="Webová stránka za 490 €",eyebrow="Web pre firmy a živnostníkov",
  h1=["Webová stránka za 490 €,"],hl="ktorá vám privedie zákazníkov.",
  lead="Jednostránkový web pre firmu alebo živnostníka, postavený tak, aby z návštevníka urobil zákazníka. Prehľadný na mobile aj počítači a pripravený na Google aj reklamu.",
  cta="Chcem web za 490 €",note="Jednorazovo 490 € bez DPH. Ozveme sa do 24 hodín.",
  stats=[("490 €","jednostránkový web, jednorazovo bez DPH"),("2015","rok, odkedy tvoríme weby a e-shopy"),("5 jazykov","weby robíme v slovenčine, češtine, angličtine, nemčine a ukrajinčine")],
  bens_title=("Čo budete mať","z nového webu."),
  bens=[("MousePointerClick","Web, ktorý privádza dopyty","Celá stránka vedie k jednému cieľu: aby vám návštevník zavolal alebo poslal dopyt."),
        ("PanelsTopLeft","Dobre vyzerá na mobile aj počítači","Väčšina ľudí vás uvidí na telefóne. Web preto navrhujeme najprv pre mobil."),
        ("Search","Pripravený pre Google aj reklamu","Rýchle načítanie a správna štruktúra, aby vás ľudia našli a aby sa na web dala hneď pustiť reklama."),
        ("ShieldCheck","Web patrí vám","Žiadny prenájom ani viazanosť. Doména, obsah aj prístupy sú vaše.")],
  prices=[dict(label="Cena",value="490 €",unit="jednorazovo, bez DPH",text='Jednostránkový web. Väčší prezentačný web do 5 podstránok stojí od 1 190 € bez DPH. Všetky ceny nájdete v <a href="/cennik/">cenníku služieb</a>.'),
          dict(label="Pre nových klientov",value="Alebo web zadarmo",unit="pri ročnej spolupráci",text="Ak nám na rok zveríte aj marketing (od 420 € mesačne bez DPH), nový web vám pripravíme bez poplatku za tvorbu.")],
  refs=("Weby, ktoré sme postavili","Od webov pre menšie firmy až po riešenia pre Deutsche Telekom a Finanzpartner.",R_WEBS),
  form=("Chcete web za 490 €?","Nechajte nám kontakt. Do 24 hodín sa ozveme, prejdeme, čo má web obsahovať, a dohodneme termín."),
  ph="napr. kaderníctvo, účtovníctvo alebo súčasný web",ftype="full",
  seo=("Webová stránka za 490 €: web pre firmu | UPVISION","Webová stránka za 490 € bez DPH: jednostránkový web pre firmu alebo živnostníka, prehľadný na mobile a pripravený na Google aj reklamu. Ozveme sa do 24 hodín.","webová stránka za 490 €")),
 "ai-procesy-konzultacia":dict(title="AI procesy: 30-minútová konzultácia",eyebrow="AI vo firme",
  h1=["AI procesy,"],hl="ktoré vášmu tímu ušetria hodiny práce.",
  lead="Na 30-minútovej konzultácii prejdeme, ako dnes vo firme pracujete, a ukážeme vám, ktoré opakované úlohy vie prevziať AI. Bez technických rečí a bez záväzkov.",
  cta="Chcem konzultáciu",note="30 minút online, bezplatne. Ozveme sa do 24 hodín.",
  stats=[("30 min","online konzultácia"),("0 €","bezplatne a nezáväzne"),("24 h","dokedy sa vám ozveme s termínom")],
  bens_title=("Čo vám AI vo firme","prinesie."),
  bens=[("Timer","Menej ručnej práce","Prepisovanie dopytov, reporty či odpovede na opakované otázky prevezme AI. Ľudia majú čas na prácu, ktorá zarába."),
        ("MessagesSquare","Rýchlejšia odpoveď zákazníkom","AI asistent odpovie na bežné otázky hneď a obchodník dostane dopyt už spracovaný."),
        ("GraduationCap","Tím, ktorý vie s AI pracovať","Ukážeme vašim ľuďom, ako AI používať v každodennej práci bezpečne a s rozumom."),
        ("ClipboardCheck","Jasný plán a cena vopred","Po konzultácii viete, čím začať, čo to bude stáť a čo vám to ušetrí.")],
  prices=[dict(label="Konzultácia",value="0 €",unit="30 minút online",text="Prejdeme vaše procesy a ukážeme, kde AI ušetrí najviac času. K ničomu vás to nezaväzuje."),
          dict(label="Ak budete chcieť pokračovať",value="od 549 €",unit="analýza procesov, bez DPH",text='Nasadenie AI asistenta stojí od 1 190 € a automatizácia marketingu od 649 €, bez DPH. Všetky ceny nájdete v <a href="/cennik/">cenníku služieb</a>.')],
  refs=None,refs_title=("Firmy, ktoré nám zverili marketing aj vývoj","Marketing aj IT robí jeden tím, preto vieme AI napojiť na váš web, CRM aj reklamu."),
  form=("Rezervujte si 30-minútovú konzultáciu","Nechajte nám kontakt. Do 24 hodín sa ozveme a dohodneme si termín online hovoru."),
  ph="napr. výroba, e-shop alebo www.vasafirma.sk",ftype="full",
  seo=("AI procesy vo firme: bezplatná konzultácia | UPVISION","AI procesy pre firmy: na bezplatnej 30-minútovej konzultácii ukážeme, ktoré opakované úlohy vie prevziať AI a koľko času ušetrí. Ozveme sa do 24 hodín.","AI procesy")),
}
LP_CSS=('<style>.upv-lp-bens{display:grid;gap:12px}@media(min-width:640px){.upv-lp-bens{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(min-width:1024px){.upv-lp-bens{grid-template-columns:repeat(4,minmax(0,1fr))}}'
        '.upv-lp-prices{display:grid;gap:12px}@media(min-width:768px){.upv-lp-prices{grid-template-columns:repeat(2,minmax(0,1fr))}}'
        '.upv-lp-price{padding:32px;background:#FAFAFA;border:1px solid #DEDEDE}.upv-lp-price.upv-lp-dark{background:#171717;border-color:#171717}'
        '.upv-lp-price .upv-lp-l{margin:0!important;font-size:14px;font-weight:600;color:#EC1B35}.upv-lp-price .upv-lp-v{margin:12px 0 0!important;font-size:48px;font-weight:700;line-height:1.1;color:#161616}'
        '.upv-lp-price .upv-lp-u{margin:8px 0 0!important;font-size:16px;font-weight:600;color:#161616}.upv-lp-price .upv-lp-t{margin:20px 0 0!important;font-size:16px;line-height:1.625;color:#5B5B5B}'
        '.upv-lp-dark .upv-lp-v,.upv-lp-dark .upv-lp-u{color:#FAFAFA}.upv-lp-dark .upv-lp-t{color:#A4A4A4}.upv-lp-price a{color:inherit;text-decoration:underline}'
        '@media(max-width:640px){.upv-lp-price{padding:24px}.upv-lp-price .upv-lp-v{font-size:36px}}</style>')
def lp_form(c):
    f=['<form class="upv-form" method="post" novalidate>',f'<input type="hidden" name="formType" value="{c["ftype"]}"><input type="hidden" name="goal" value="Landing page: {c["title"]}">',
       '<input type="text" name="fax" class="upv-hp" tabindex="-1" autocomplete="off" aria-hidden="true" aria-label="Toto pole nevypĺňajte">',
       '<label><span class="upv-lbl">Meno</span><input required name="name" autocomplete="name" type="text"></label>',
       '<label><span class="upv-lbl">Firma</span><input data-x name="company" autocomplete="organization" type="text"></label>',
       '<label><span class="upv-lbl">Telefón</span><input type="tel" name="phone" autocomplete="tel"></label>',
       '<label><span class="upv-lbl">E-mail</span><input required type="email" name="email" autocomplete="email"></label>',
       f'<label class="upv-span"><span class="upv-lbl">Odvetvie alebo web (nepovinné)</span><input type="text" name="industry" placeholder="{c["ph"]}"></label>',
       '<label class="upv-consent upv-span"><input type="checkbox" required name="privacyConsent"><span><a href="/informacna-povinnost-gdpr" target="_blank">Súhlasím so spracovaním osobných údajov na účely odpovede na dopyt.</a></span></label>',
       f'<div class="upv-span" style="display:flex;flex-wrap:wrap;align-items:center;gap:16px"><button type="submit">{c["cta"]}</button><p class="upv-msg" role="status" style="margin:0"></p></div></form>']
    return "".join(f)
def lp_form_section(c):
    rows=contact_row("Phone","Radšej zavoláte?",CONTACT["phone"],CONTACT["phoneHref"])+contact_row("Mail","Napíšte e-mail",CONTACT["email"],"mailto:"+CONTACT["email"])
    left=con([eyebrow("Nezáväzne"),H(c["form"][0],color=FG_L),T(f'<p>{c["form"][1]}</p>',size=18,extra={"_margin":mt(20),"_max_width":px(448)}),
              T(f'<div class="upv-crows">{rows}</div>',cls="upv-crows-w",extra={"_margin":mt(40)})],w=None,cls="upv-contact-l",extra={"_flex_size":"grow"})
    right=con([T(f'<p class="upv-24">{icon("Clock")} Odpovedáme do 24 hodín</p>',size=14,extra={"_margin":mb(32)}),
               el("widget",{"html":lp_form(c),"_title":"Formulár"},w="html")],
              bg="#FAFAFA",pad=box(40),pad_m=box(24),w=55,w_t=100,w_m=100,cls="upv-form-light",extra={"_flex_size":"none","align_self":"flex-start"})
    e=con([con([left,right],d="row",d_t="column",g=64,g_t=48,g_m=48)],bg=WHITE,pad=box(112,32),pad_m=box(80,20),boxed=True,cls="upv-page upv-tone-white",extra={"html_tag":"section","_title":"Formulár","_element_id":"formular"})
    e["isInner"]=False; return e
def landing_page(slug):
    c=LP_PAGES[slug]; t1,t2=c["bens_title"]
    bens="".join(f'<div class="upv-ben"><span class="upv-ic44">{icon(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i,t,d in c["bens"])
    prices="".join(f'<div class="upv-lp-price{" upv-lp-dark" if n else ""}"><p class="upv-lp-l">{p["label"]}</p><p class="upv-lp-v">{p["value"]}</p><p class="upv-lp-u">{p["unit"]}</p><p class="upv-lp-t">{p["text"]}</p></div>' for n,p in enumerate(c["prices"]))
    if c["refs"]: rs=lp_refs(*c["refs"])
    else: rs=refs_section(*(c.get("refs_title") or ()),cta="Všetky referencie") if c.get("refs_title") else refs_section(cta="Všetky referencie")
    return [
        page_hero([(c["title"],None)],c["h1"],c["hl"],c["lead"],actions=audit_actions(c["cta"],c["note"],"#formular"),eyebrow_text=c["eyebrow"],children=[stats_row(c["stats"],count=False)]),
        logo_marquee(),
        section([sheader(f'{t1} <span style="color:#EC1B35">{t2}</span>',"Prínosy"),T(LP_CSS+f'<div class="upv-lp-bens">{bens}</div>',extra={"_title":"Prínosy"})],"surface",title="Prínosy",cls="upv-page"),
        section([sheader("Koľko to stojí","Cena"),T(f'<div class="upv-lp-prices">{prices}</div>',extra={"_title":"Cena"}),con([B(c["cta"],"#formular",lg=True)],d="row",extra={"margin":mt(40)})],"white",title="Cena",cls="upv-page"),
        rs,
        lp_form_section(c),
    ]
for _k in LP_PAGES: page(_k,LP_PAGES[_k]["title"])((lambda k:(lambda:landing_page(k)))(_k))

# ---------- Prečo UPVISION (what sets the agency apart: web, data and measurement next to ads) ----------
WHY_CSS=('<style>.upv-why{display:grid;gap:12px;margin:0;padding:0;list-style:none}.upv-why li{display:grid;gap:0;background:#1F1F1F}'
 '.upv-why h3{margin:0;padding:24px 24px 0;font-size:20px;font-weight:600;line-height:1.4;color:#FAFAFA}'
 '.upv-why div{padding:16px 24px 24px}.upv-why div+div{border-top:1px solid rgba(255,255,255,.1);padding-top:20px}'
 '.upv-why span{display:block;margin:0 0 6px;font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#A4A4A4}'
 '.upv-why .upv-why-us span{color:#EC1B35}.upv-why p{margin:0!important;font-size:15px;line-height:1.6;color:#A4A4A4}.upv-why .upv-why-us p{color:#FAFAFA}'
 '@media(min-width:900px){.upv-why li{grid-template-columns:260px 1fr 1fr;align-items:stretch}.upv-why h3{padding:28px}.upv-why div{padding:28px}'
 '.upv-why div+div{border-top:0;border-left:1px solid rgba(255,255,255,.1);padding-top:28px}.upv-why div:first-of-type{border-left:1px solid rgba(255,255,255,.1)}}</style>')
WHY=dict(
 title="Prečo UPVISION",eyebrow="Prečo UPVISION",
 h1=["Reklamu vie spustiť každá agentúra."],hl="My riešime aj web, dáta a meranie.",
 lead="Keď firma rastie, kampane prestanú stačiť. Narazia na pomalý web, nepresné meranie a dáta, ktorým nikto neverí. V UPVISION robí marketing aj vývoj jeden tím, takže tieto limity odstránime sami a nečakáme na ďalšieho dodávateľa.",
 stats=[("2015","Na trhu od roku 2015, s kanceláriami v Bratislave a Senici"),("4,8 / 5","Hodnotenie klientov na nezávislom portáli Clutch"),("1 tím","Marketing aj vývoj pod jednou strechou, pre firmy na Slovensku, v Česku a Chorvátsku")],
 intro=("Šesť dôvodov,","prečo si firmy vyberajú UPVISION","Každý bod nižšie je služba, ktorú robíme vlastným tímom a ktorú nájdete aj v našom cenníku."),
 bens=[("Gauge","Meranie, ktorému sa dá veriť","Nastavíme GA4, Google Tag Manager a režim súhlasu (Consent Mode). Kde to dáva zmysel, nasadíme server-side tracking, aby sa konverzie nestrácali ani pri blokovaní cookies a reklamné systémy dostali presnejšie signály."),
       ("FileChartColumn","Reporty v eurách, nie v klikoch","Dáta z reklamných účtov a webu spojíme do jedného dashboardu v Looker Studio. Vidíte tržby, dopyty, ROAS a PNO, podľa ktorých sa dá rozhodovať o rozpočte."),
       ("PanelsTopLeft","Web a e-shop upravíme sami","Weby a e-shopy programuje náš tím. Keď kampaň ukáže, že ľudia odchádzajú z košíka alebo že stránka načítava pomaly, upravíme dizajn aj kód bez čakania na externú firmu."),
       ("Search","Technické SEO a AI vyhľadávanie","Riešime rýchlosť, indexáciu, štruktúru webu, presmerovania pri migrácii aj štruktúrované dáta. Web pripravíme tak, aby ho našiel Google a aby z neho vedeli citovať ChatGPT, Gemini a Perplexity."),
       ("Bot","AI a prepojenie systémov","Nasadzujeme AI asistentov a automatizujeme opakovanú prácu. Formuláre, CRM, e-maily a reklamy prepájame cez API, aby sa údaje neprepisovali ručne."),
       ("Handshake","Jeden tím a jedna zodpovednosť","Za reklamu, web aj dáta zodpovedá jeden dodávateľ, takže sa nemá kto na koho vyhovárať. Reklamné účty, dáta a podklady patria vám od prvého dňa.")],
 cmp_title="Kde bežná agentúra končí a kde pokračujeme my",
 cmp_lead="Správa kampaní je základ. Rozdiel vzniká v tom, čo sa deje okolo nich.",
 cmp=[("Meranie konverzií","Základné nastavenie GA4. Časť objednávok a dopytov sa stratí pre cookies a blokovanie.","GA4, Tag Manager, režim súhlasu a server-side tracking. Pred spustením kampaní overíme, že čísla sedia."),
      ("Web a rýchlosť","Odporúčanie v reporte, ktoré má zapracovať váš programátor.","Úpravu webu, vstupnej stránky alebo košíka urobí náš vývojár v rámci tej istej spolupráce."),
      ("SEO","Kľúčové slová a texty.","Aj technická časť: indexácia, presmerovania, štruktúrované dáta a príprava na AI vyhľadávače."),
      ("Reporting","Prehľad klikov, zobrazení a ceny za klik.","Dashboard s tržbami, dopytmi a návratnosťou, ktorému rozumie aj vedenie."),
      ("AI a automatizácia","Texty a obrázky z AI nástrojov.","AI asistenti napojení na vaše dáta a automatizácia medzi webom, CRM a reklamou.")],
 proofs_title="Ako to vyzerá v praxi",
 proofs=[{"client":"X-BIONIC","text":"Dashboard a kampane riadené podľa ROAS a PNO","ref":"ppc-reklamy-pre-x-bionic","figures":[{"v":"+440 %","l":"nákupov"}]},
         {"client":"Annemarie Börlind","text":"Kampane e-shopu riadené podľa návratnosti","ref":"ppc-kampane-pre-eshop-s-prirodnou-kozmetikou","figures":[{"v":"1 166 %","l":"priemerný mesačný ROAS"}]},
         {"client":"Komparz.tv","text":"Web a meranie pre castingovú platformu","ref":"webstranka-pre-najvacsiu-castingovu-firmu-na-trhu","figures":[{"v":"1,5 mil.+","l":"meraných udalostí ročne"}]},
         {"client":"Deutsche Telekom","text":"Web prepojený s HR systémom Datacruit cez API","ref":"webova-platforma-s-integraciou-hr-systemu-pre-dtse"}],
 quote=("Zaujali nás ich skúsenosti z mnohých oblastí a široký rozsah služieb.","Barbora Kalčoková","Head of Marketing, Gepard Finance"),
 svc=[("analytika","Analytika a meranie","GA4, server-side tracking a dashboardy."),
      ("seo","SEO a AI vyhľadávanie","Technické a obsahové SEO, GEO."),
      ("weby-a-eshopy","Weby a e-shopy","Vývoj, UX/UI dizajn a integrácie."),
      ("ai-riesenia","AI riešenia","Asistenti, automatizácia a školenia."),
      ("ppc-reklama","PPC reklama","Google Ads, Meta Ads, TikTok a ChatGPT Ads."),
      ("socialne-siete","Sociálne siete a video","Správa profilov a vlastná video produkcia.")],
 faq=[{"q":"Čím sa UPVISION líši od bežnej marketingovej agentúry?","a":["UPVISION je online marketingová a IT agentúra. Okrem správy reklamy v Google Ads a Meta Ads robíme vlastným tímom aj weby a e-shopy, technické SEO, meranie a AI riešenia. Keď kampaň narazí na limit webu alebo merania, vyriešime ho sami."]},
      {"q":"Čo je server-side tracking a potrebujem ho?","a":["Je to meranie, pri ktorom dáta o konverziách posiela váš server, nie len prehliadač návštevníka. Menej udalostí sa tak stratí pre blokovanie cookies. Oplatí sa najmä e-shopom a firmám s vyšším rozpočtom na reklamu. Či sa oplatí vám, povieme po audite merania.",'Nastavenie stojí od 549 € bez DPH, bez nákladov na server. '+PRICE_NOTE]},
      {"q":"Robíte aj technické SEO pri veľkom webe alebo e-shope?","a":["Áno. Riešime rýchlosť, indexáciu, štruktúru webu, štruktúrované dáta a presmerovania pri migrácii webu. Pri prechode na nový web pripravíme mapu presmerovaní, aby ste neprišli o pozície vo vyhľadávaní."]},
      {"q":"Komu patria reklamné účty a dáta?","a":["Vám. Reklamné účty, analytika aj podklady sú od prvého dňa vo vašom vlastníctve a máte do nich plný prístup."]},
      {"q":"Môžeme si u vás objednať len jednu službu?","a":["Áno. Môžete začať jednou službou, napríklad auditom merania alebo správou kampaní. Najväčší prínos má spolupráca vtedy, keď reklamu, web a dáta rieši jeden tím."]},
      {"q":"Ako začať?","a":["Vyplňte formulár na bezplatný marketingový audit. Do 24 hodín sa ozveme, prejdeme váš web, kampane a meranie a navrhneme, čo zlepšiť ako prvé."]}],
 cta=("Chcete vedieť, kde vám unikajú zákazníci?","Napíšte nám adresu webu a čo chcete dosiahnuť. Do 24 hodín sa ozveme a v bezplatnom audite prejdeme kampane, web aj meranie."),
 seo=("Prečo UPVISION: marketing, web aj dáta v jednom tíme","Prečo si vybrať UPVISION: okrem reklamy riešime aj meranie, server-side tracking, technické SEO, vývoj webov a AI. Marketing aj vývoj robí jeden tím.","prečo UPVISION"))
@page("preco-upvision","Prečo UPVISION")
def why_upvision():
    c=WHY; t1,t2,il=c["intro"]; q=c["quote"]
    bens="".join(f'<div class="upv-ben"><span class="upv-ic44">{icon(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i,t,d in c["bens"])
    rows="".join(f'<li><h3>{t}</h3><div><span>Bežne</span><p>{a}</p></div><div class="upv-why-us"><span>V UPVISION</span><p>{b}</p></div></li>' for t,a,b in c["cmp"])
    quote=(f'<figure class="upv-qcard"><blockquote>„{q[0]}“</blockquote><figcaption><p class="upv-qn" translate="no">{q[1]}</p><p class="upv-qr">{q[2]}</p><p class="upv-qv">Overená recenzia na Clutch</p></figcaption></figure>')
    schema={"@context":"https://schema.org","@type":"AboutPage","name":c["seo"][0],"url":"https://www.upvision.sk/preco-upvision/","description":c["seo"][1],"about":{"@id":"https://www.upvision.sk/#organization"}}
    js=json.dumps(schema,ensure_ascii=False,separators=(",",":")).replace("</","<\\/")
    return [
        page_hero([(c["title"],None)],c["h1"],c["hl"],c["lead"],actions=audit_actions(url="#audit"),eyebrow_text=c["eyebrow"],children=[stats_row(c["stats"],count=False)]),
        logo_marquee(),
        section([sheader(f'{t1} <span style="color:#EC1B35">{t2}</span>',"Výhody spolupráce",il),T(f'<div class="upv-bens">{bens}</div>',extra={"_title":"Výhody spolupráce"}),
                 el("widget",{"html":f'<script type="application/ld+json">{js}</script>',"_title":"Štruktúrované dáta stránky (pre Google a AI)"},w="html")],"surface",title="Výhody spolupráce",cls="upv-page"),
        section([sheader(c["cmp_title"],"Porovnanie",c["cmp_lead"],tone="dark"),T(WHY_CSS+f'<ul class="upv-why">{rows}</ul>',extra={"_title":"Porovnanie"})],"dark",title="Porovnanie",cls="upv-page"),
        section([sheader(c["proofs_title"],"Z praxe",action=B("Všetky referencie","/referencie",style="outline",tone="light")),proof_cards(c["proofs"],bg="#fff"),T(quote.replace('class="upv-qcard"','class="upv-qcard" style="background:#fff"'),extra={"_title":"Recenzia","_margin":mt(12)})],"light",title="Z praxe",cls="upv-page"),
        section([sheader("Služby, ktoré spájame do jedného systému","Prepojené služby",action=B("Cenník služieb","/cennik/",style="outline",tone="light")),
                 T('<div class="upv-rel">'+"".join(f'<a href="{svc_href(s)}"><span class="upv-rel-t"><span>{n}</span>{icon("ArrowUpRight")}</span><span class="upv-rel-d">{d}</span></a>' for s,n,d in c["svc"])+'</div>',extra={"_title":"Prepojené služby"})],"white",title="Prepojené služby",cls="upv-page"),
        faq_section("Časté otázky o spolupráci s UPVISION",c["faq"]),
        contact_section(c["cta"][0],c["cta"][1],anchor="audit",submit="Chcem bezplatný audit"),
    ]

if __name__=="__main__":
    out=sys.argv[1]; want=sys.argv[2:] or list(PAGES)
    os.makedirs(out,exist_ok=True)
    for slug in want:
        title,fn=PAGES[slug]
        p=os.path.join(out,f"page-{slug}.json")
        json.dump(page_doc(f"UPVISION – {title}",fn()),open(p,"w"),ensure_ascii=False,separators=(",",":"))
        print(slug,os.path.getsize(p))

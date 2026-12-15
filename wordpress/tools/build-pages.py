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
        section([sheader(c["local_title"],c["local_eb"]),T('<ul class="upv-aud">'+"".join(f"<li>{x}</li>" for x in c["local"])+'</ul>',extra={"_title":"Miestny trh"})],"white",title="Miestny trh",cls="upv-page"),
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
 "kosice":dict(name="Košice",loc="v Košiciach",gen="z Košíc",adj="košické",area=["Košický kraj","východné Slovensko"],refs_order=[0,2,3,1,4],
  lead="UPVISION je online marketingová a IT agentúra, ktorá funguje od roku 2015. Firmám v Košiciach a na východnom Slovensku spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e-shopy, robíme SEO a nasadzujeme AI riešenia. Spolupracujeme online a na dôležité stretnutia prídeme za vami.",
  why0="Pre Deutsche Telekom Systems Solutions Slovakia, ktorá sídli v Košiciach, sme vytvorili kariérny web napojený na HR systém.",
  local_eb="Košice a východné Slovensko",local_title="Druhé najväčšie mesto, silné IT a priemysel",
  local=["Košice sú centrom IT a zdieľaných služieb na východe. Firmám, ktoré súperia o ľudí, staviame kariérne weby a náborové kampane, podobne ako pre Deutsche Telekom Systems Solutions Slovakia.",
         "Výrobným a strojárskym firmám z regiónu pripravujeme B2B kampane na získavanie dopytov, na Slovensku aj v zahraničí.",
         "Miestnym službám, klinikám a prevádzkam cielime reklamu na Košice a okolie a staráme sa o firemný profil na Googli.",
         "E-shopom z východného Slovenska pomáhame predávať po celej krajine a rozšíriť sa do Česka."],
  faq=[{"q":"Pracujete s firmami z východného Slovenska na diaľku?","a":["Áno. Väčšinu spolupráce vedieme online: pravidelné videohovory, zdieľané reporty a jeden stály kontakt. Na úvodné stretnutie alebo workshop prídeme do Košíc osobne."]},
       {"q":"Robíte aj náborové kampane a kariérne weby?","a":["Áno. Pre Deutsche Telekom Systems Solutions Slovakia sme vytvorili kariérny web prepojený s HR systémom Datacruit a pre LUGERA job portál, ktorý priniesol 53 295 reakcií od kandidátov."]}]),
 "zilina":dict(name="Žilina",loc="v Žiline",gen="zo Žiliny",adj="žilinské",area=["Žilinský kraj","severné Slovensko"],refs_order=[2,0,1,3,4],
  lead="UPVISION je online marketingová a IT agentúra, ktorá funguje od roku 2015. Firmám v Žiline a na severnom Slovensku spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e-shopy, robíme SEO a nasadzujeme AI riešenia. Spolupracujeme online a na dôležité stretnutia prídeme za vami.",
  why0="Firmám z priemyslu a služieb prinášame dopyty, ktoré vieme odmerať: pre SLNCO je to 160+ záujemcov mesačne.",
  local_eb="Žilina a sever Slovenska",local_title="Priemysel, logistika a cestovný ruch na jednom mieste",
  local=["V okolí Žiliny je silný automobilový priemysel a jeho dodávatelia. Výrobným firmám staviame weby a B2B kampane, ktoré prinášajú dopyty od odberateľov aj nových zamestnancov.",
         "Hotelom, penziónom a strediskám v Malej Fatre a na Kysuciach plánujeme sezónne kampane tak, aby mali obsadené termíny v zime aj v lete.",
         "Logistickým a obchodným firmám nastavujeme meranie, aby videli, z ktorej reklamy prichádzajú objednávky.",
         "Miestnym prevádzkam cielime reklamu na Žilinu, Martin, Čadcu a okolie."],
  faq=[{"q":"Máte skúsenosti s výrobnými a B2B firmami?","a":["Áno. Pre výrobcu hliníkových systémov OKMONT prinášame z Google Ads 30+ kontaktov mesačne a z reklamy na sociálnych sieťach 150+ dopytov mesačne."]},
       {"q":"Viete pripraviť sezónne kampane pre cestovný ruch?","a":["Áno. Kampane plánujeme podľa sezóny, počasia a obsadenosti a spájame reklamu vo vyhľadávaní, na sociálnych sieťach a video."]}]),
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
 "banska-bystrica":dict(name="Banská Bystrica",loc="v Banskej Bystrici",gen="z Banskej Bystrice",adj="banskobystrické",area=["Banskobystrický kraj","stredné Slovensko"],refs_order=[4,2,0,1,3],
  lead="UPVISION je online marketingová a IT agentúra, ktorá funguje od roku 2015. Firmám v Banskej Bystrici a na strednom Slovensku spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e-shopy, robíme SEO a nasadzujeme AI riešenia. Spolupracujeme online a na dôležité stretnutia prídeme za vami.",
  why0="Kampane, weby aj video robí jeden tím, takže nemusíte koordinovať troch dodávateľov z troch miest.",
  local_eb="Banská Bystrica a stredné Slovensko",local_title="Centrum stredného Slovenska",
  local=["Z Banskej Bystrice je blízko do celého Slovenska. Firmám, ktoré odtiaľto obsluhujú celú krajinu, staviame kampane s celoslovenským dosahom a presným meraním.",
         "Strediskám, hotelom a kúpeľom na Donovaloch, v Nízkych Tatrách a okolí plánujeme sezónne kampane a video obsah.",
         "Službám, klinikám a vzdelávacím inštitúciám cielime reklamu na Banskú Bystricu, Zvolen, Brezno a okolie.",
         "Výrobným firmám z regiónu pomáhame získavať dopyty a zamestnancov."],
  faq=[{"q":"Robíte aj video a obsah pre cestovný ruch?","a":["Áno. Scenár, natáčanie a strih robíme vlastným tímom. Celkový dosah 9 našich videí je 826 425."]},
       {"q":"Pracujete aj pre menšie miestne firmy?","a":["Áno. Rozsah prác nastavíme podľa vášho rozpočtu, často začíname jednou službou, napríklad správou Google Ads alebo sociálnych sietí."]}]),
 "presov":dict(name="Prešov",loc="v Prešove",gen="z Prešova",adj="prešovské",area=["Prešovský kraj","východné Slovensko"],refs_order=[2,4,0,1,3],
  lead="UPVISION je online marketingová a IT agentúra, ktorá funguje od roku 2015. Firmám v Prešove a v Prešovskom kraji spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e-shopy, robíme SEO a nasadzujeme AI riešenia. Spolupracujeme online a na dôležité stretnutia prídeme za vami.",
  why0="Miestnej firme vieme priniesť zákazníkov z celého Slovenska: reklamu, web aj meranie robí jeden tím.",
  local_eb="Prešov a Prešovský kraj",local_title="Tretie najväčšie mesto a najľudnatejší kraj",
  local=["Prešovský kraj je najľudnatejší na Slovensku. Obchodom a službám pomáhame osloviť zákazníkov v Prešove, Poprade, Bardejove, Humennom aj v menších mestách.",
         "Hotelom a penziónom v Tatrách a kúpeľom v regióne plánujeme kampane pre slovenských, českých a poľských hostí.",
         "E-shopom z východu pomáhame predávať po celom Slovensku, aby ich rast nebrzdil miestny trh.",
         "Výrobným firmám pripravujeme weby a kampane na získavanie odberateľov a zamestnancov."],
  faq=[{"q":"Pomôžete e-shopu z Prešova predávať po celom Slovensku?","a":["Áno. Produktové kampane v Google Ads a Meta Ads riadime podľa marží a návratnosti. E-shopu s prírodnou kozmetikou prinášajú naše kampane priemernú mesačnú návratnosť reklamy 1 166 %."]},
       {"q":"Ako prebieha spolupráca na diaľku?","a":["Máte jeden stály kontakt, pravidelné videohovory a mesačný report s tržbami, dopytmi a nákladmi. Na úvodné stretnutie prídeme osobne."]}]),
 "trencin":dict(name="Trenčín",loc="v Trenčíne",gen="z Trenčína",adj="trenčianske",area=["Trenčiansky kraj","Považie"],refs_order=[1,2,0,3,4],
  lead="UPVISION je online marketingová a IT agentúra, ktorá funguje od roku 2015. Firmám v Trenčíne a na Považí spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e-shopy, robíme SEO a nasadzujeme AI riešenia. Stretneme sa online, u vás alebo v našej kancelárii v Senici či v Bratislave.",
  why0="Český trh poznáme: máme klientov v Česku a kampane aj weby pripravujeme v češtine.",
  local_eb="Trenčín a Považie",local_title="Na skok do Česka",
  local=["Z Trenčína je blízko na českú hranicu. Firmám, ktoré chcú predávať aj v Česku, pripravíme český web, kampane a porovnávače tovarov.",
         "Strojárskym a výrobným firmám z Považia staviame B2B weby a kampane na dopyty od odberateľov.",
         "Módnym značkám, obchodom a službám spravujeme sociálne siete a reklamu na Facebooku a Instagrame.",
         "Kúpeľom a hotelom v Trenčianskych Tepliciach a okolí plánujeme kampane pre slovenských aj českých hostí."],
  faq=[{"q":"Pomôžete nám rozbehnúť predaj v Česku?","a":["Áno. Pripravíme českú verziu webu alebo e-shopu, kampane v Google Ads, Skliku a na sociálnych sieťach a meranie zvlášť pre každý trh."]},
       {"q":"Vieme sa stretnúť osobne?","a":["Áno. Z Trenčína je to do našej kancelárie v Senici aj v Bratislave približne hodina až hodina a pol cesty. Radi prídeme aj za vami."]}]),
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

if __name__=="__main__":
    out=sys.argv[1]; want=sys.argv[2:] or list(PAGES)
    os.makedirs(out,exist_ok=True)
    for slug in want:
        title,fn=PAGES[slug]
        p=os.path.join(out,f"page-{slug}.json")
        json.dump(page_doc(f"UPVISION – {title}",fn()),open(p,"w"),ensure_ascii=False,separators=(",",":"))
        print(slug,os.path.getsize(p))

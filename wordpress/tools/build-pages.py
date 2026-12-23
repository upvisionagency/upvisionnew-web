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

# ---------- AI riešenia (own layout: concrete use cases, prices from the price list, longer FAQ) ----------
AI_USES=[("Chatbot na webe, ktorý pozná vašu ponuku","Odpovedá z vášho cenníka, častých otázok a produktov, aj večer a cez víkend. Keď si nevie rady alebo zákazník prejaví záujem, odovzdá rozhovor s kontaktom vášmu obchodníkovi."),
         ("Dopyty spracované bez prepisovania","Dopyt z formulára, e-mailu alebo reklamy sa sám zapíše do CRM, priradí obchodníkovi a zákazník hneď dostane potvrdenie. Nič sa nestratí v schránke."),
         ("Texty a obsah s kontrolou človeka","AI pripraví návrhy reklamných textov, popisov produktov alebo článkov podľa vašich podkladov. Každý výstup pred zverejnením skontroluje a upraví náš copywriter."),
         ("Reporty, ktoré sa pripravia samy","Dáta z Google Ads, Meta Ads a Google Analytics 4 spojíme do jedného prehľadu. Vedenie vidí tržby, dopyty a náklady bez ručného skladania tabuliek."),
         ("Interný asistent pre váš tím","Asistent, ktorý odpovedá z vašich interných dokumentov, postupov a cenníkov. Nový kolega nájde odpoveď za pár sekúnd namiesto hľadania v zdieľaných priečinkoch."),
         ("Preklady a jazykové verzie","Web, e-shop alebo kampaň pripravíme s pomocou AI vo viacerých jazykoch. Každý preklad pred zverejnením prejde človek, ktorý jazyk ovláda.")]
AI_PAINS=[("Chceme AI, ale nevieme, kde začať","Začneme analýzou procesov. Ukáže, ktoré úlohy sa oplatí automatizovať ako prvé a ktoré zatiaľ nie."),
          ("Na dopyty odpovedáme neskoro","Chatbot a automatické potvrdenie odpovedia zákazníkovi hneď a obchodník dostane dopyt so všetkými údajmi."),
          ("Tím prepisuje údaje medzi systémami","Formuláre, CRM, e-mailing a reklamné systémy prepojíme, aby sa údaje prenášali samy."),
          ("Bojíme sa o firemné dáta","Pred nasadením určíme, ku ktorým dátam má AI prístup, kto vidí výstupy a čo zostáva len vo vašich systémoch.")]
AI_STEPS=[("Analýza procesov","Prejdeme, kde váš tím trávi čas opakovanou prácou, a vyberieme úlohy s najväčším prínosom."),
          ("Návrh riešenia","Navrhneme, čo urobí AI, čo človek, a na ktoré systémy sa riešenie napojí."),
          ("Nasadenie a prepojenie","Riešenie postavíme, napojíme na web, CRM a vaše nástroje a otestujeme na reálnych prípadoch."),
          ("Školenie a ladenie","Zaškolíme tím a riešenie priebežne ladíme podľa toho, ako sa používa.")]
AI_KNOW=["AI sa môže mýliť. Pri výstupoch, ktoré idú k zákazníkom, preto vždy nastavíme kontrolu človekom alebo jasné hranice, na čo asistent odpovedá.",
         "Odporúčame začať jedným procesom a až po vyhodnotení pridávať ďalšie.",
         "Asistent je taký dobrý, aké dobré sú podklady. Cenník, časté otázky a postupy si pred nasadením prejdeme spolu.",
         "Prístupy, účty aj dáta zostávajú vaše. Po skončení spolupráce vám riešenie ostáva."]
AI_FAQ=[
    {"q":"Koľko stojí AI chatbot pre firmu?","a":["Tvorba a nasadenie AI asistenta alebo chatbota stojí od 1 190 € jednorazovo bez DPH. Prevádzka a ladenie stoja od 119 € mesačne.","Konečná cena závisí od toho, z koľkých podkladov asistent čerpá a na ktoré systémy sa napája. Presnú ponuku pripravíme po bezplatnom audite."]},
    {"q":"Koľko stojí automatizácia marketingu a analýza procesov?","a":["Automatizácia marketingu, teda e-mailing, spracovanie dopytov a reporting bez ručnej práce, stojí od 649 € jednorazovo bez DPH. Analýza procesov stojí od 549 € jednorazovo.","AI školenie pre tím stojí od 549 € za polodenné školenie do 15 osôb."]},
    {"q":"Potrebujeme na AI vlastných programátorov?","a":["Nie. Návrh, vývoj aj prepojenie so systémami robí náš tím."]},
    {"q":"Sú naše dáta v bezpečí?","a":["Riešenie navrhujeme tak, aby citlivé dáta neopustili vaše systémy bez vášho súhlasu.","Pred nasadením spolu určíme, ku ktorým dátam má AI prístup a kto vidí jej výstupy."]},
    {"q":"Dá sa chatbot napojiť na náš web, e-shop alebo CRM?","a":["Áno. Weby, e-shopy aj prepojenia cez API robí ten istý tím, ktorý nasadzuje AI. Pre Deutsche Telekom sme napríklad prepojili web s HR systémom Datacruit."]},
    {"q":"Nahradí AI našich zamestnancov?","a":["Nie. AI prevezme opakovanú prácu, ako je prepisovanie údajov, triedenie dopytov alebo prvé odpovede zákazníkom. Rozhodnutia a kontrola výstupov zostávajú na ľuďoch."]},
    {"q":"Ako dlho trvá nasadenie AI riešenia?","a":["Závisí od rozsahu. Jednoduchú automatizáciu jedného procesu vieme nasadiť rýchlejšie než asistenta napojeného na viac systémov. Termín vám povieme po analýze procesov."]},
    {"q":"Ako sa naša firma dostane do odpovedí ChatGPT a Googlu?","a":["To rieši služba SEO a AI vyhľadávanie (GEO). Upravíme obsah a štruktúrované dáta webu tak, aby im AI asistenti rozumeli, a sledujeme, či vašu značku spomínajú. Platenú reklamu priamo v ChatGPT spravujeme v službe ChatGPT Ads."]},
]
def _dark_steps(steps):
    g=process_steps(steps,tone="dark")
    def fix(e):
        if e.get("widgetType")=="text-editor": e["settings"]["text_color"]=MFG_D
        for k in e.get("elements",[]): fix(k)
    fix(g); return g
def ai_riesenia():
    a,_=find_area("ai-riesenia"); pg=CONTENT["areaPages"]["ai-riesenia"]
    grp=next(g for g in json.load(open(os.path.join(HERE,"..","data","cennik.json"))) if g["name"]=="AI a automatizácia")
    tgrid='<div class="upv-types">'+"".join(f'<div><span class="upv-types-n">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(AI_USES))+'</div>'
    proofs=section([sheader("Prepojenia systémov, ktoré sme postavili","Z praxe",action=B("Všetky prípadové štúdie","/referencie",style="outline",tone="light")),proof_cards([p for p in pg["proofs"] if p.get("ref")])],"white",title="Z praxe",cls="upv-page")
    proofs["settings"].update({"border_border":"solid","border_width":box(1,0,0,0),"border_color":BORDER_L})
    know=con([con([H("Čo treba vedieť pred nasadením AI"),con([B("Bezplatný marketingový audit","/kontakt")],d="row",d_m="row",extra={"margin":mt(32)})],w=None,extra={"_flex_size":"grow","width":px(47.6,"%"),"width_tablet":px(100,"%"),"width_mobile":px(100,"%")}),
              con([checklist(AI_KNOW,tone="light",size=18)],bg=WHITE,pad=box(40),pad_m=box(24),w=None,extra={"_flex_size":"grow","width":px(52.4,"%"),"width_tablet":px(100,"%"),"width_mobile":px(100,"%")})],
             d="row",d_t="column",g=64,g_t=40,g_m=40,align="center",extra={"flex_align_items_tablet":"stretch"})
    return [
        page_hero([("Služby","/sluzby/"),(a["name"],None)],["AI riešenia a automatizácia"],"pre firmy",
                  "Nasadzujeme AI chatboty, automatické spracovanie dopytov a prepojenia systémov, ktoré vášmu tímu uberú opakovanú prácu. Marketing aj vývoj robí jeden tím, preto AI napojíme priamo na váš web, CRM a reklamu.",
                  actions=audit_actions(),eyebrow_text=a["name"],aside=[trust_badges()]),
        section([sheader("Čo v tejto oblasti robíme",a["name"],a["summary"]),area_items(a,pg["sections"])],"light",title="Čo robíme",cls="upv-page"),
        section([sheader("Kde AI vo firme pomáha najčastejšie","Konkrétne príklady","Šesť riešení, ktoré vieme nasadiť samostatne alebo spojiť do jedného systému."),T(tgrid,extra={"_title":"Príklady použitia AI"})],"white",title="Príklady",cls="upv-page"),
        section([sheader("S týmto za nami firmy prichádzajú","Poznáte to?",tone="dark"),
                 dark_cards([f'<div class="upv-dcard"><p class="upv-dcard-q">„{q}“</p><p class="upv-dcard-a"><span></span>{x}</p></div>' for q,x in AI_PAINS])],"dark",title="Poznáte to?",cls="upv-page"),
        section([sheader("Koľko stojí AI riešenie pre firmu","Cena","Orientačné ceny bez DPH. Presnú ponuku pripravíme po bezplatnom audite.",action=B("Celý cenník","/cennik/",style="outline",tone="light")),
                 T(price_table(grp,PRICE_SK,lambda s:s),extra={"_title":"Ceny AI a automatizácie"})],"light",title="Cena",cls="upv-page"),
        proofs,
        section([sheader("Ako prebieha nasadenie AI","Ako spolupracujeme",tone="dark"),_dark_steps(AI_STEPS)],"dark",title="Ako spolupracujeme",cls="upv-page"),
        section([know],"light",title="Čo treba vedieť",cls="upv-page"),
        related_cards("AI využívame aj v marketingu",[{"slug":"seo","name":"SEO a AI vyhľadávanie","desc":"Aby vašu firmu odporúčali ChatGPT, Gemini aj prehľady AI v Googli."},{"slug":"chatgpt-ads","name":"ChatGPT Ads","desc":"Platená reklama pri rozhovoroch v ChatGPT."},{"slug":"analytika","name":"Analytika a meranie","desc":"Presné dáta, z ktorých automatizácia a reporty vychádzajú."}]),
        faq_section(pg["faqTitle"],AI_FAQ),
        contact_section("Zistite, kde vám AI ušetrí najviac času","Napíšte nám adresu webu a čo vás dnes stojí najviac ručnej práce. Do 24 hodín sa ozveme s termínom bezplatného auditu.",variant="short"),
    ]
PAGES["sluzby-ai-riesenia"]=("AI a automatizácia",ai_riesenia)

# ---------- AI v marketingu: questions people ask AI assistants and Google, answered first, with FAQPage data ----------
AIQ_URL="https://www.upvision.sk/ai-v-marketingu/"
AIQ=[("ai-vo-firme","AI vo firme","Kde AI firme reálne pomôže a koľko to stojí",[
      ("Na čo môže malá alebo stredná firma využiť AI?",["Najčastejšie na opakovanú prácu: chatbot na webe, ktorý odpovedá z cenníka a častých otázok, automatické spracovanie dopytov z formulárov do CRM, návrhy textov a prekladov s kontrolou človeka a reporty, ktoré sa skladajú samy.","Spoločné majú to, že AI prevezme rutinu a ľudia riešia rozhodnutia. Konkrétne príklady nájdete na stránke <a href=\"/sluzby/ai-riesenia/\">AI riešenia a automatizácia</a>."]),
      ("Koľko stojí AI chatbot pre firmu?",["V agentúre UPVISION stojí tvorba a nasadenie AI asistenta alebo chatbota od 1 190 € jednorazovo bez DPH. Prevádzka a ladenie stoja od 119 € mesačne.","Cena závisí od toho, z koľkých podkladov asistent čerpá a na ktoré systémy sa napája. Všetky ceny sú v <a href=\"/cennik/\">cenníku</a>."]),
      ("Čím začať pri zavádzaní AI vo firme?",["Analýzou procesov. Zistíte, kde tím trávi najviac času opakovanou prácou, a vyberiete jeden proces, na ktorom si AI overíte. Až po vyhodnotení sa oplatí pridávať ďalšie.","Analýza procesov v UPVISION stojí od 549 € jednorazovo bez DPH."]),
      ("Je bezpečné dávať firemné dáta do AI?",["Závisí od nastavenia. Pred nasadením treba určiť, ku ktorým dátam má AI prístup, kto vidí jej výstupy a ktoré údaje do nej nejdú vôbec.","Riešenia navrhujeme tak, aby citlivé dáta neopustili vaše systémy bez vášho súhlasu."]),
      ("Potrebuje firma na AI vlastných programátorov?",["Nie. Návrh, vývoj aj prepojenie s webom, e-shopom a CRM urobí agentúra, ktorá má vlastný vývojový tím. V UPVISION robí marketing aj vývoj jeden tím."]),
      ("Koľko stojí AI školenie pre zamestnancov?",["Polodenné AI školenie pre tím do 15 osôb stojí v UPVISION od 549 € bez DPH. Je praktické: tím si AI skúša na vlastných úlohách."])]),
     ("ai-vyhladavanie","AI vyhľadávanie (GEO)","Ako sa firma dostane do odpovedí ChatGPT, Gemini a Googlu",[
      ("Čo je GEO?",["GEO (generative engine optimization) je úprava webu a obsahu tak, aby vašu firmu spomínali a odporúčali AI asistenti ako ChatGPT, Gemini a Perplexity a prehľady AI v Googli.","Nadväzuje na SEO. Rozdiel je v cieli: pri SEO chcete pozíciu vo výsledkoch, pri GEO chcete byť v odpovedi."]),
      ("Ako sa firma dostane do odpovedí ChatGPT a prehľadov AI v Googli?",["AI asistenti skladajú odpovede z webových stránok a zdrojov, ktorým dôverujú. Pomáhajú preto štyri veci: stránky, ktoré jasne odpovedajú na konkrétne otázky, štruktúrované dáta, rovnaké údaje o firme všade na internete a zmienky na dôveryhodných weboch, napríklad v katalógoch, recenziách a odborných článkoch.","Miesto v odpovedi sa nedá kúpiť ani zaručiť. Dá sa systematicky zvyšovať šanca, že vás AI spomenie."]),
      ("Nahradí AI vyhľadávanie klasické SEO?",["Nie. AI asistenti čerpajú z webových stránok a z vyhľadávačov, takže web, ktorý je technicky v poriadku a má kvalitný obsah, je základom pre Google aj pre AI.","Mení sa forma obsahu: viac sa oplácajú jasné odpovede na otázky, konkrétne čísla a ceny a overiteľné údaje o firme."]),
      ("Dá sa zmerať, či nás AI odporúča?",["Čiastočne áno. Návštevy z AI asistentov sa dajú sledovať v Google Analytics 4 a viditeľnosť značky sa overuje pravidelným testovaním otázok, ktoré zákazníci AI kladú.","Presné počty zobrazení v odpovediach AI asistenti zatiaľ neposkytujú tak podrobne ako Google pri klasickom vyhľadávaní."]),
      ("Koľko stojí optimalizácia pre AI vyhľadávanie?",["Priebežná správa AI vyhľadávania (GEO) stojí v UPVISION od 290 € mesačne bez DPH vrátane mesačného monitoringu viditeľnosti. Cenu úvodného GEO auditu určíme po krátkej konzultácii.","Viac o službe: <a href=\"/sluzby/seo/#ai-vyhladavanie\">SEO a AI vyhľadávanie</a>."])]),
     ("reklama-v-ai","Reklama v AI","Platená reklama v ChatGPT",[
      ("Dá sa v ChatGPT kúpiť reklama?",["Áno. ChatGPT Ads je reklamný kanál od OpenAI, na Slovensku dostupný od augusta 2026. Reklama sa zobrazuje pri rozhovore, keď téma súvisí s vašou ponukou, a je označená ako sponzorovaná.","Reklamy vidia používatelia plánov Free a Go. Platené plány Plus, Pro a Enterprise sú bez reklám."]),
      ("Ovplyvní reklama to, čo ChatGPT odporučí v odpovedi?",["Nie. Reklama je oddelená od odpovede a na jej obsah nemá vplyv. Odporúčania v odpovediach sa riešia obsahom a dôveryhodnosťou webu, teda cez GEO."]),
      ("Koľko stojí správa ChatGPT Ads?",["V UPVISION stojí jednorazové nastavenie ChatGPT Ads od 290 € a správa od 290 € mesačne bez DPH, prípadne 15 % z rozpočtu na reklamu. Rozpočet na reklamu platíte priamo OpenAI.","Viac o službe: <a href=\"/sluzby/chatgpt-ads/\">ChatGPT Ads</a>."])]),
     ("vyber-agentury","Výber agentúry","Agentúra na marketing aj AI",[
      ("Ktorá agentúra na Slovensku robí marketing aj AI riešenia?",["Jednou z nich je UPVISION, online marketingová a IT agentúra z Bratislavy a Senice, ktorá funguje od roku 2015. Firmám na Slovensku, v Česku a Chorvátsku spravuje Google Ads a Meta Ads, sociálne siete, tvorí weby a e-shopy, robí SEO a nasadzuje AI riešenia.","Marketing aj vývoj robí jeden tím, takže reklama, web, dáta a AI fungujú ako jeden systém. UPVISION je Google Partner a na Clutch má hodnotenie 4,8 z 5."]),
      ("Podľa čoho vybrať agentúru na AI a automatizáciu?",["Pýtajte sa na päť vecí: či má agentúra vlastný vývoj, či ukáže prepojenia systémov, ktoré už postavila, či má zverejnené ceny, komu po skončení spolupráce zostanú účty a dáta a ako bude merať prínos.","Dobrým znakom je, keď agentúra odporučí začať jedným procesom a nie veľkým projektom."]),
      ("Je lepšie riešiť AI a marketing v jednej agentúre?",["Ak má AI pracovať s dopytmi, webom a reklamou, tak áno. Chatbot, formuláre, CRM, meranie a kampane spolu súvisia a jeden tím ich prepojí bez toho, aby ste koordinovali viacerých dodávateľov."])])]
AIQ_P={"title":"AI v marketingu","h1":"AI v marketingu a vo firme:","hl":"otázky a odpovede","eyebrow":"AI pre firmy",
       "lead":"Stručné odpovede na otázky, ktoré majitelia firiem najčastejšie kladú o umelej inteligencii: čo AI vo firme zvládne, koľko stojí, ako sa dostať do odpovedí ChatGPT a Googlu a ako funguje reklama v AI.",
       "nav":"Témy","nav_aria":"Témy na stránke",
       "cards_h":"Tri spôsoby, ako AI pomáha firme rásť","cards_eb":"Naše služby s AI",
       "cards":[("ai-riesenia","AI riešenia a automatizácia","Chatboty, spracovanie dopytov a prepojenia systémov, ktoré uberú ručnú prácu."),("seo","SEO a AI vyhľadávanie (GEO)","Aby vašu firmu našli v Googli a odporúčali ju AI asistenti."),("chatgpt-ads","ChatGPT Ads","Platená reklama pri rozhovoroch v ChatGPT.")],
       "cta_h":"Chcete vedieť, kde AI pomôže vašej firme?","cta_p":"Napíšte nám adresu webu. Do 24 hodín sa ozveme s termínom bezplatného auditu.",
       "seo":("AI v marketingu a vo firme: otázky a odpovede | UPVISION","Čo AI vo firme zvládne, koľko stojí chatbot, ako sa dostať do odpovedí ChatGPT a Googlu a ako funguje reklama v AI. Odpovede agentúry UPVISION.","AI v marketingu")}
def aiq_page(P=AIQ_P,Q=AIQ,url=AIQ_URL):
    nav=f'<nav aria-label="{P["nav_aria"]}" class="upv-ftn"><p>{P["nav"]}</p><ul>'+"".join(f'<li><a href="#{sid}">{name}<span>{len(items)}</span></a></li>' for sid,name,_,items in Q)+'</ul></nav>'
    secs="".join(f'<section id="{sid}" class="upv-fts"><h2>{h}</h2>{faq_list([{"q":q,"a":a} for q,a in items])}</section>' for sid,_,h,items in Q)
    allq=[{"q":q,"a":a} for _,_,_,items in Q for q,a in items]
    cards="".join(f'<a href="{svc_href(s)}"><span class="upv-rel-t"><span>{n}</span>{icon("ArrowUpRight")}</span><span class="upv-rel-d">{d}</span></a>' for s,n,d in P["cards"])
    return [
        page_hero([(P["title"],None)],[P["h1"]],P["hl"],P["lead"],actions=audit_actions(),eyebrow_text=P["eyebrow"],aside=[trust_badges()]),
        section([T(f'<div class="upv-ft">{nav}<div class="upv-ft-main">{secs}</div></div>',extra={"_title":"Otázky a odpovede podľa tém"}),faq_schema(allq)],"light",title="Otázky a odpovede",cls="upv-page"),
        section([sheader(P["cards_h"],P["cards_eb"]),T(f'<div class="upv-rel">{cards}</div>',extra={"_title":"Služby s AI"})],"white",title="Služby s AI",cls="upv-page"),
        contact_section(P["cta_h"],P["cta_p"],variant="short"),
    ]
page("ai-v-marketingu","AI v marketingu")(lambda:aiq_page())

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
          ("Video reklamy a Reels","Scenár, natáčanie a strih vlastným tímom. Celkový dosah 20 videí: 1 384 364.","video-reklamy"),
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
CITY_ALL=[("bratislava","Bratislava"),("senica","Senica"),("trnava","Trnava"),("nitra","Nitra"),("topolcany","Topoľčany"),("trencin","Trenčín"),("zilina","Žilina"),("banska-bystrica","Banská Bystrica"),("kosice","Košice"),("presov","Prešov")]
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
        "svc_title":"Online marketing pre bratislavské firmy","svc_lead":"Ako digitálna agentúra v Bratislave pokryjeme celý váš marketing jedným tímom. Vyberiete si jednu službu alebo nám zveríte všetko.",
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
 "kosice":dict(name="Košice",loc="v Košiciach",gen="z Košíc",adj="košické",area=["Košický kraj","východné Slovensko"],refs_order=[0,2,1,3,4],
  lead="UPVISION je online marketingová a IT agentúra, ktorá funguje od roku 2015. Firmám v Košiciach a na východnom Slovensku spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e-shopy, robíme SEO a nasadzujeme AI riešenia. Kanceláriu v Košiciach nemáme, pracujeme s vami online a na dôležité stretnutia prídeme osobne.",
  why0="Spolupráca na diaľku je pre nás bežná: klientov máme po celom Slovensku, v Česku aj v Chorvátsku.",
  local_eb="Košice a východné Slovensko",local_title="Druhé najväčšie mesto, zákazníci z celej krajiny",
  local=["Košice sú druhé najväčšie mesto na Slovensku a miestny trh je dosť veľký na to, aby sa o zákazníka súperilo aj v reklame. Kampane cielime na mesto, okolité okresy alebo na celé Slovensko podľa toho, kde máte zákazníkov.",
         "IT firmám a centrám služieb, ktoré v Košiciach súperia o ľudí, pripravujeme kariérne weby a náborové kampane. Kariérny web prepojený s HR systémom sme postavili pre DTSE zo skupiny Deutsche Telekom.",
         "Výrobným a strojárskym firmám z regiónu staviame weby v cudzích jazykoch a kampane, ktoré prinášajú dopyty od odberateľov zo Slovenska aj zo zahraničia.",
         "Miestnym službám, klinikám a prevádzkam cielime reklamu na Košice a okolie, napríklad na Michalovce, Spišskú Novú Ves a Trebišov, a staráme sa o firemný profil na Googli."],
  faq=[{"q":"Ako prebieha spolupráca, keď sídlite na západe Slovenska?","a":["Úvodný audit, pravidelné porady aj reporty riešime cez videohovor. Máte jeden stály kontakt, zdieľaný report s výsledkami a prístup do vlastných reklamných účtov.","Pri spustení spolupráce alebo pri väčších projektoch za vami prídeme osobne."]},
       {"q":"Pomôžete košickej firme získať zákazníkov z celého Slovenska?","a":["Áno. Reklamu vieme cieliť na Košice a okolie, na vybrané kraje alebo na celé Slovensko. Weby a kampane pripravujeme aj v češtine, angličtine, nemčine a ukrajinčine."]}],
  seo=("Marketingová agentúra Košice: reklama, weby, SEO | UPVISION","Online marketingová agentúra pre firmy v Košiciach: Google Ads, Meta Ads, sociálne siete, weby a SEO. Pracujeme online, ceny sú verejné. Bezplatný audit.","marketingová agentúra Košice")),
 "zilina":dict(name="Žilina",loc="v Žiline",gen="zo Žiliny",adj="žilinské",area=["Žilinský kraj"],refs_order=[2,0,1,3,4],
  lead="UPVISION je online marketingová a IT agentúra, ktorá funguje od roku 2015. Firmám v Žiline a v Žilinskom kraji spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e-shopy, robíme SEO a nasadzujeme AI riešenia. Kanceláriu v Žiline nemáme, pracujeme s vami online a na dôležité stretnutia prídeme osobne.",
  why0="Firmám, ktoré montujú a vyrábajú, prinášame dopyty každý mesiac: pre SLNCO viac ako 160 kvalifikovaných dopytov mesačne.",
  local_eb="Žilina a severné Slovensko",local_title="Priemysel, logistika a hory na dosah",
  local=["Žilinský kraj stojí na priemysle a jeho dodávateľoch. Výrobným firmám pripravujeme weby a kampane na dopyty od odberateľov a náborové kampane na obsadenie výrobných aj odborných pozícií.",
         "Stavebným a montážnym firmám, predajcom okien, tienenia či fotovoltiky prinášame dopyty z regiónu, v ktorom naozaj montujú.",
         "Hotelom, penziónom a službám pod Malou Fatrou a v okolí plánujeme kampane podľa sezóny, aby boli vidieť vtedy, keď si ľudia vyberajú pobyt.",
         "Miestnym prevádzkam cielime reklamu na Žilinu, Martin, Čadcu, Bytču a okolie a staráme sa o firemný profil na Googli a v Mapách."],
  faq=[{"q":"Máte skúsenosti s priemyselnými a montážnymi firmami?","a":["Áno. Pre SLNCO, ktoré montuje fotovoltiku, prinášame viac ako 160 kvalifikovaných dopytov mesačne. Pre výrobcu zimných záhrad a hliníkových systémov OKMONT prinášajú kampane na Facebooku a Instagrame viac ako 150 dopytov mesačne.",'Viac na stránke <a href="/marketing-pre-vyrobne-a-b2b-firmy/">Marketing pre výrobné a B2B firmy</a>.']},
       {"q":"Pomôžete nám aj s náborom zamestnancov?","a":["Áno. Pripravujeme kariérne weby a náborové kampane na sociálnych sieťach, ktoré oslovia aj ľudí, čo prácu aktívne nehľadajú.",'Viac na stránke <a href="/naborovy-marketing/">Náborový marketing</a>.']}],
  seo=("Marketingová agentúra Žilina: reklama, weby, SEO | UPVISION","Online marketingová agentúra pre firmy v Žiline a okolí: Google Ads, Meta Ads, sociálne siete, weby a SEO. Pracujeme online, ceny sú verejné. Bezplatný audit.","marketingová agentúra Žilina")),
 "trencin":dict(name="Trenčín",loc="v Trenčíne",gen="z Trenčína",adj="trenčianske",area=["Trenčiansky kraj","Považie"],refs_order=[2,1,0,3,4],
  lead="UPVISION je online marketingová a IT agentúra, ktorá funguje od roku 2015. Firmám v Trenčíne a na Považí spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e-shopy, robíme SEO a nasadzujeme AI riešenia. Kanceláriu v Trenčíne nemáme, stretneme sa online, u vás alebo v našej kancelárii v Bratislave či v Senici.",
  why0="Do Trenčína to máme zo Senice aj z Bratislavy po diaľnici blízko, takže osobné stretnutie nie je problém.",
  local_eb="Trenčín a Považie",local_title="Kraj výrobcov, ktorí predávajú ďaleko za jeho hranice",
  local=["Na Považí sídli veľa strojárskych a výrobných firiem, ktoré väčšinu produkcie predávajú mimo regiónu. Pripravujeme im weby v cudzích jazykoch, B2B kampane a obsah, ktorý osloví ľudí rozhodujúcich o nákupe.",
         "Vystavovateľom na veľtrhoch pomáhame vyťažiť z účasti viac: kampaň pred výstavou, obsah počas nej a zber kontaktov po nej.",
         "Kúpeľom, hotelom a službám v Trenčianskych Tepliciach a okolí plánujeme kampane pre slovenských aj zahraničných hostí.",
         "Miestnym prevádzkam cielime reklamu na Trenčín, Nové Mesto nad Váhom, Dubnicu nad Váhom, Považskú Bystricu a okolie."],
  faq=[{"q":"Vieme sa stretnúť osobne?","a":["Áno. Radi prídeme za vami do Trenčína, prípadne sa stretneme v našej kancelárii v Senici alebo v Bratislave. Bežnú spoluprácu vedieme online."]},
       {"q":"Pomôžete výrobnej firme získať odberateľov v zahraničí?","a":["Áno. Weby a kampane pripravujeme v slovenčine, češtine, angličtine, nemčine a ukrajinčine a klientov máme aj v Česku a Chorvátsku.",'Viac na stránke <a href="/marketing-pre-vyrobne-a-b2b-firmy/">Marketing pre výrobné a B2B firmy</a>.']}],
  seo=("Marketingová agentúra Trenčín: reklama, weby, SEO | UPVISION","Online marketingová agentúra pre firmy v Trenčíne a na Považí: Google Ads, Meta Ads, sociálne siete, weby a SEO. Ceny sú verejné. Bezplatný audit.","marketingová agentúra Trenčín")),
 "banska-bystrica":dict(name="Banská Bystrica",loc="v Banskej Bystrici",gen="z Banskej Bystrice",adj="banskobystrické",area=["Banskobystrický kraj","stredné Slovensko"],refs_order=[1,2,0,3,4],
  lead="UPVISION je online marketingová a IT agentúra, ktorá funguje od roku 2015. Firmám v Banskej Bystrici a na strednom Slovensku spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e-shopy, robíme SEO a nasadzujeme AI riešenia. Kanceláriu v Banskej Bystrici nemáme, pracujeme s vami online a na dôležité stretnutia prídeme osobne.",
  why0="Miestnej firme vieme priniesť zákazníkov z celého Slovenska: reklamu, web aj meranie robí jeden tím.",
  local_eb="Banská Bystrica a stredné Slovensko",local_title="V strede Slovenska, blízko ku každému zákazníkovi",
  local=["Zo stredu Slovenska je rovnako ďaleko na západ aj na východ. Firmám a e-shopom z Banskej Bystrice pomáhame predávať po celej krajine, aby rast nezávisel len od regiónu.",
         "Hotelom, penziónom a strediskám v okolitých horách plánujeme kampane podľa letnej a zimnej sezóny a weby napojené na rezervačný systém.",
         "Drevárskym, nábytkárskym a výrobným firmám z okolia Zvolena a Brezna staviame weby a kampane, ktoré prinášajú dopyty od odberateľov aj koncových zákazníkov.",
         "Miestnym službám a ambulanciám cielime reklamu na Banskú Bystricu, Zvolen, Brezno, Žiar nad Hronom a okolie."],
  faq=[{"q":"Robíte aj marketing pre hotely a cestovný ruch?","a":["Áno. Pre hotel v historickom kaštieli Grand Castle sme vytvorili web napojený na rezervačný systém. Kampane pre ubytovanie plánujeme podľa sezóny.",'Viac na stránke <a href="/marketing-pre-hotely-a-gastro/">Marketing pre hotely, gastro a nápojové značky</a>.']},
       {"q":"Oplatí sa online marketing aj menšej regionálnej firme?","a":["Áno. Reklamu cielime presne na okolie alebo naopak na celé Slovensko, takže platíte len za ľudí, ktorí môžu byť vašimi zákazníkmi. Začať sa dá jednou službou a menším rozpočtom."]}],
  seo=("Marketingová agentúra Banská Bystrica | UPVISION","Online marketingová agentúra pre firmy v Banskej Bystrici: Google Ads, Meta Ads, sociálne siete, weby a SEO. Pracujeme online. Bezplatný audit.","marketingová agentúra Banská Bystrica")),
 "presov":dict(name="Prešov",loc="v Prešove",gen="z Prešova",adj="prešovské",area=["Prešovský kraj","východné Slovensko"],refs_order=[2,3,1,0,4],
  lead="UPVISION je online marketingová a IT agentúra, ktorá funguje od roku 2015. Firmám v Prešove a v Prešovskom kraji spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e-shopy, robíme SEO a nasadzujeme AI riešenia. Kanceláriu v Prešove nemáme, pracujeme s vami online a na dôležité stretnutia prídeme osobne.",
  why0="Začať sa dá jednou službou a menším rozpočtom. Ceny máme zverejnené a rovnaké pre celé Slovensko.",
  local_eb="Prešov a Prešovský kraj",local_title="Tretie najväčšie mesto a kraj malých a stredných firiem",
  local=["Prešov je tretie najväčšie mesto na Slovensku a v kraji prevažujú malé a stredné firmy. Práve im sa oplatí reklama cielená presne: na mesto, okres alebo konkrétnu skupinu zákazníkov.",
         "Výrobcom, remeselníkom a e-shopom z regiónu pomáhame predávať po celom Slovensku aj v zahraničí, aby neboli odkázaní len na miestny dopyt.",
         "Ubytovaniu a službám pod Tatrami, v Bardejove a okolí plánujeme kampane podľa sezóny pre slovenských aj zahraničných hostí.",
         "Miestnym prevádzkam a ambulanciám cielime reklamu na Prešov, Poprad, Bardejov, Sabinov, Vranov nad Topľou a okolie a staráme sa o firemný profil na Googli."],
  faq=[{"q":"Ako prebieha spolupráca, keď sídlite na západe Slovenska?","a":["Úvodný audit, pravidelné porady aj reporty riešime cez videohovor. Máte jeden stály kontakt, zdieľaný report s výsledkami a prístup do vlastných reklamných účtov.","Pri spustení spolupráce alebo pri väčších projektoch za vami prídeme osobne."]},
       {"q":"S akým rozpočtom sa dá začať?","a":["Správa Meta Ads stojí od 249 € mesačne a správa Google Ads od 290 € mesačne, bez DPH. Rozpočet na samotnú reklamu platíte priamo Googlu a Mete a nastavíme ho podľa vašich možností."]}],
  seo=("Marketingová agentúra Prešov: reklama, weby, SEO | UPVISION","Online marketingová agentúra pre firmy v Prešove a okolí: Google Ads, Meta Ads, sociálne siete, weby a SEO. Pracujeme online, ceny sú verejné. Bezplatný audit.","marketingová agentúra Prešov")),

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
 "marketing-pre-realitne-kancelarie":dict(name="Realitné kancelárie",title="Marketing pre realitné kancelárie",eyebrow="Odvetvie: realitné kancelárie, makléri a developeri",
  h1=["Marketing pre realitné kancelárie,"],hl="ktorý prináša predávajúcich aj kupcov.",
  lead="Realitným kanceláriám, maklérom a developerom spravujeme sociálne siete a reklamu, ktoré predávajú konkrétne nehnuteľnosti a zároveň budujú meno v regióne. Obsah, kampane aj meranie robí jeden tím.",
  stats=[("3 siete","Instagram, Facebook a TikTok spravujeme pre RE/MAX Vista"),("Meta Ads","kampane rozdelené podľa lokality a typu nehnuteľnosti"),("Reels","videoprehliadky nehnuteľností a krátke vstupy maklérov")],
  intro=("Inzerát na portáli má každý,","dôveru v regióne len niekto.","Ľudia si makléra vyberajú dávno predtým, než idú predávať. Preto vás ukazujeme pravidelne: nehnuteľnosti, rady k predaju a kúpe aj ľudí, ktorí za kanceláriou stoja."),
  bens=[("MapPin","Dopyty z vašej lokality","Reklamu cielime na mesto a okolie, kde nehnuteľnosti predávate, a na ľudí, ktorí o kúpe alebo predaji uvažujú."),
        ("Clapperboard","Nehnuteľnosti vo videu","Krátke videoprehliadky a vstupy maklérov, ktoré si ľudia pozrú do konca a pošlú ďalej."),
        ("Handshake","Značka, ktorej predávajúci veria","Rady, zákulisie a skúsenosti klientov budujú meno, vďaka ktorému sa predávajúci ozvú vám.")],
  how=("Od prvého videa po obhliadku","Postup, ktorým vedieme marketing pre realitnú kanceláriu RE/MAX Vista."),
  steps=[("Ukážeme nehnuteľnosti aj maklérov","Pravidelný obsah na Instagrame, Facebooku a TikToku: ponuky, rady a zákulisie práce.","Sociálne siete · Reels · TikTok"),
         ("Podporíme konkrétne ponuky","Reklama na vybrané nehnuteľnosti pre ľudí z lokality, ktorí hľadajú bývanie alebo investíciu.","Meta Ads · Video"),
         ("Pripomenieme sa záujemcom","Ľuďom, ktorí si ponuku pozreli, ju pripomenieme a pozveme ich na obhliadku.","Remarketing"),
         ("Zmeriame dopyty","Viete, z ktorej kampane prišiel záujemca o kúpu a z ktorej majiteľ, ktorý chce predať.","GA4 · Formuláre · Report")],
  refs_title="Z praxe v realitách a prenájme priestorov",refs=["digitalny-marketing-pre-realitnu-kancelariu-re-max-vista","rezervacny-system-webova-stranka-pre-storange-sk","sprava-social-media-pre-self-storage-sklady"],
  svc=[("socialne-siete","Sociálne siete","Pravidelný obsah, ktorý buduje meno kancelárie a maklérov."),("meta-ads","Meta Ads","Kampane na konkrétne nehnuteľnosti a na získavanie predávajúcich."),
       ("video-reklamy","Video reklamy a Reels","Videoprehliadky a krátke videá s maklérmi."),("google-ads","Google Ads","Reklama pre ľudí, ktorí hľadajú realitnú kanceláriu vo vašom meste."),("weby-a-eshopy","Weby a vstupné stránky","Web kancelárie alebo stránka developerského projektu s formulárom.")],
  faq_title="Otázky realitných kancelárií a maklérov",
  faq=[{"q":"Aké skúsenosti máte s realitným marketingom?","a":["Pre realitnú kanceláriu RE/MAX Vista dlhodobo spravujeme Instagram, Facebook a TikTok a vedieme Meta Ads kampane na konkrétne nehnuteľnosti, získavanie dopytov a budovanie značky.",'Pozrite si <a href="/referencia/digitalny-marketing-pre-realitnu-kancelariu-re-max-vista/">prípadovú štúdiu RE/MAX Vista</a>.']},
       {"q":"Koľko stojí marketing pre realitnú kanceláriu?","a":["Správa sociálnych sietí stojí od 390 € mesačne, správa Meta Ads od 249 € mesačne a krátke video od 119 € za kus, všetko bez DPH. Rozpočet na samotnú reklamu platíte priamo reklamným platformám.",PRICE_NOTE]},
       {"q":"Vieme reklamou získať aj majiteľov, ktorí chcú predať?","a":["Áno. Popri reklame na ponuky vedieme kampane pre majiteľov nehnuteľností, napríklad s ponukou ocenenia alebo konzultácie k predaju. Meriame ich oddelene, aby ste videli cenu za dopyt od predávajúceho."]},
       {"q":"Stačí nám inzercia na realitných portáloch?","a":["Portály oslovia ľudí, ktorí už aktívne hľadajú. Sociálne siete a reklama vás ukážu aj tým, ktorí o kúpe alebo predaji len začínajú uvažovať, a budujú meno, podľa ktorého si makléra vyberú."]},
       {"q":"Natočíte nám aj videoprehliadky?","a":["Áno. Scenár, natáčanie aj strih robí náš vlastný tím. Krátke video stojí od 119 € za kus a deň foto a video produkcie od 490 €, bez DPH."]},IND_START],
  cta=("Chcete viac dopytov od predávajúcich aj kupcov?","Napíšte nám, v ktorom meste pôsobíte a čo predávate. Do 24 hodín sa ozveme a pripravíme bezplatný audit vašich sociálnych sietí, reklamy a webu."),
  seo=("Marketing pre realitné kancelárie a maklérov | UPVISION","Realitný marketing: sociálne siete, Meta Ads a videoprehliadky pre realitné kancelárie, maklérov a developerov. Referencia RE/MAX Vista. Bezplatný audit.","marketing pre realitné kancelárie")),
 "marketing-pre-financne-sluzby":dict(name="Finančné služby",title="Marketing pre finančné služby",eyebrow="Odvetvie: finančné sprostredkovanie, fintech, účtovníctvo a právo",
  h1=["Marketing pre finančné služby,"],hl="ktorý buduje dôveru a prináša klientov.",
  lead="Finančným sprostredkovateľom, fintech firmám, účtovným a advokátskym kanceláriám staviame weby a aplikácie a vedieme kampane, ktoré prinášajú dopyty. Pri financiách rozhoduje dôvera, preto dbáme na presné texty, bezpečnosť a meranie.",
  stats=[("6","referencií z financií, účtovníctva a práva"),("ePodpis","webová aplikácia na online podpis zmlúv pre Finanzpartner"),("Google Ads","kampane na dopyty pre Gepard Finance")],
  intro=("Peniaze ľudia nezveria hocikomu,","preto najprv budujeme dôveru.","Klient si o vás urobí názor skôr, než sa ozve. Postaráme sa, aby na webe našiel jasné odpovede, v Googli vás videl vtedy, keď hľadá hypotéku či účtovníka, a aby sa mohol ozvať na pár kliknutí."),
  bens=[("ShieldCheck","Web, ktorý pôsobí dôveryhodne","Zrozumiteľne vysvetlené služby, tím a referencie, s jazykovými verziami a rýchlym načítaním."),
        ("Search","Dopyty od ľudí, ktorí práve hľadajú","Reklama vo vyhľadávaní pre ľudí, ktorí riešia hypotéku, poistenie, účtovníctvo alebo právnu pomoc."),
        ("Workflow","Menej papierov, viac zmlúv","Kalkulačky, online formuláre a aplikácie, ktoré skracujú cestu od záujmu po podpis.")],
  how=("Od vyhľadania po podpis","Vychádzame zo skúseností s Finanzpartner, Gepard Finance, DigFin a Hypotékou z mobilu."),
  steps=[("Zachytíme aktívny záujem","Vyhľadávacie kampane rozdelené podľa služieb, s meraním každého dopytu.","Google Ads · Vyhľadávanie"),
         ("Presvedčíme na webe","Stránka služby, ktorá vysvetlí postup, odpovie na otázky a ukáže, kto za firmou stojí.","Web · Obsah · SEO"),
         ("Uľahčíme prvý krok","Kalkulačka alebo krátky formulár, ktorý záujemca vyplní z mobilu.","Kalkulačka · Formulár"),
         ("Skrátime cestu k zmluve","Dopyt príde priamo vášmu tímu a papierové kroky nahradíme online procesom.","CRM · Webová aplikácia")],
  refs_title="Výsledky z financií a poradenstva",refs=["webova-aplikacia-epodpis-pre-finanzpartner","google-ads-pre-gepard-finance","prezentacny-web-pre-fintech-platformu-digfin","webova-stranka-fintech-startup-pre-hypoteka-z-mobilu"],
  svc=[("weby-a-eshopy","Weby a webové aplikácie","Prezentačný web, kalkulačka alebo aplikácia na mieru."),("google-ads","Google Ads","Reklama pre ľudí, ktorí finančnú službu práve hľadajú."),
       ("seo","SEO a AI vyhľadávanie","Odborný obsah, ktorý vás dostane do Googlu aj do odpovedí AI."),("analytika","Analytika a meranie","Prehľad o cene a kvalite každého dopytu."),("ai-riesenia","AI a automatizácia","Spracovanie dopytov a dokumentov bez ručnej práce.")],
  faq_title="Otázky finančných a poradenských firiem",
  faq=[{"q":"Aké skúsenosti máte s finančným sektorom?","a":["Pre Finanzpartner sme vyvinuli webovú aplikáciu ePodpis na online uzatváranie zmlúv. Pre Gepard Finance sme od nuly nastavili Google Ads. Weby sme vytvorili pre fintech platformu DigFin, startup Hypotéka z mobilu, účtovnú firmu BPS Group a advokátsku kanceláriu DEVENS.",'Pozrite si <a href="/referencia/webova-aplikacia-epodpis-pre-finanzpartner/">prípadovú štúdiu Finanzpartner</a>.']},
       {"q":"Koľko stojí marketing pre finančnú firmu?","a":["Správa Google Ads stojí od 290 € mesačne a prezentačný web od 1 190 €, bez DPH. Rozpočet na samotnú reklamu platíte priamo Googlu. Webové aplikácie a kalkulačky naceníme podľa rozsahu.",PRICE_NOTE]},
       {"q":"Dá sa na finančné služby robiť reklama v Googli a na sociálnych sieťach?","a":["Áno, platformy však majú pre finančné produkty vlastné pravidlá a pri niektorých vyžadujú overenie inzerenta. Kampane a texty pripravujeme tak, aby im vyhoveli a reklamy neboli zamietané."]},
       {"q":"Vyviniete nám aj kalkulačku alebo klientsku aplikáciu?","a":["Áno. Vývoj robí náš vlastný tím. Pre Hypotéku z mobilu sme pripravili web s online kalkulačkou a pre Finanzpartner aplikáciu s rolami pre sprostredkovateľov, tipérov a klientov."]},
       {"q":"Kto schvaľuje texty a reklamy?","a":["Každý text, reklamu aj stránku pred zverejnením schvaľujete vy. Pri regulovaných službách počítame so schvaľovaním u vášho právnika alebo oddelenia compliance a harmonogram tomu prispôsobíme."]},IND_START],
  cta=("Chcete viac klientov pre finančné služby?","Napíšte nám, aké služby ponúkate a odkiaľ dnes prichádzajú klienti. Do 24 hodín sa ozveme a pripravíme bezplatný audit vášho webu, reklamy a merania."),
  seo=("Marketing pre finančné služby a fintech | UPVISION","Marketing pre finančných sprostredkovateľov, fintech, účtovníkov a advokátov: weby, aplikácie, Google Ads a SEO. Referencie Finanzpartner, Gepard Finance.","marketing pre finančné služby")),
 "marketing-pre-polnohospodarstvo":dict(name="Poľnohospodárstvo",title="Marketing pre poľnohospodárstvo",eyebrow="Odvetvie: poľnohospodárstvo, agro firmy a predajcovia techniky",
  h1=["Marketing pre agro firmy,"],hl="ktorý hovorí jazykom pestovateľov.",
  lead="Výrobcom a predajcom osív, prípravkov, hnojív a techniky spravujeme sociálne siete a weby a vedieme kampane podľa sezóny na poli. Pre Syngentu to robíme na slovenskom aj českom trhu.",
  stats=[("6,5 mil.+","impresií ročne na sociálnych sieťach Syngenty"),("400k+","zobrazení ročne pre Syngentu"),("SK + CZ","obsah a weby pre slovenský a český trh")],
  intro=("Agronóm nemá čas na reklamu,","ale na dobrú radu si ho nájde.","V poľnohospodárstve predáva odbornosť a správne načasovanie. Obsah preto plánujeme podľa agrotechnických termínov a píšeme ho tak, aby pestovateľovi pomohol rozhodnúť sa."),
  bens=[("Sprout","Obsah podľa sezóny na poli","Témy a kampane plánujeme podľa termínov sejby, ošetrovania a zberu, nie podľa kalendára marketingu."),
        ("UsersRound","Oslovíme pestovateľov aj agronómov","Cielime podľa regiónu a záujmov, aby sa reklama dostala k ľuďom z odboru."),
        ("Globe","Lokálny obsah v súlade s centrálou","Texty prispôsobíme slovenskému a českému trhu a technické požiadavky vyriešime s centrálou v angličtine.")],
  how=("Od sezónneho plánu po vyhodnotenie","Postup, ktorým spravujeme sociálne siete a weby pre Syngentu."),
  steps=[("Naplánujeme sezónu","Obsahový plán podľa plodín, produktov a termínov prác na poli.","Stratégia · Obsahový plán"),
         ("Pripravíme odborný obsah","Grafika, príspevky a videá, ktoré vysvetlia prínos produktu zrozumiteľne a presne.","Sociálne siete · Video"),
         ("Podporíme kľúčové kampane","Reklama na Facebooku cielená na pestovateľov v správnom čase.","Meta Ads"),
         ("Udržíme web aktuálny","Produktové stránky a vstupné stránky kampaní upravujeme priebežne počas sezóny.","Web · SEO · Vstupné stránky")],
  refs_title="Výsledky z poľnohospodárstva",refs=["sprava-socials-pre-svetoveho-producenta-pripravkov-na-ochranu-rastlin","obsahova-sprava-webu-pre-syngenta"],
  svc=[("socialne-siete","Sociálne siete","Pravidelný odborný obsah pre pestovateľov."),("meta-ads","Meta Ads","Kampane načasované podľa sezóny."),
       ("weby-a-eshopy","Weby a vstupné stránky","Produktové stránky a stránky sezónnych kampaní."),("seo","SEO a AI vyhľadávanie","Aby vás pestovatelia našli, keď hľadajú riešenie."),("video-reklamy","Video reklamy a Reels","Videá z poľa a odborné vysvetlenia.")],
  faq_title="Otázky agro firiem",
  faq=[{"q":"Aké skúsenosti máte s poľnohospodárstvom?","a":["Pre Syngentu, svetového producenta prípravkov na ochranu rastlín a osív, spravujeme sociálne siete na slovenskom a českom trhu s dosahom viac ako 6,5 milióna impresií ročne. Staráme sa aj o obsah a technickú správu jej webov.",'Pozrite si <a href="/referencia/sprava-socials-pre-svetoveho-producenta-pripravkov-na-ochranu-rastlin/">prípadovú štúdiu Syngenta</a>.']},
       {"q":"Koľko stojí marketing pre agro firmu?","a":["Správa sociálnych sietí stojí od 390 € mesačne, správa Meta Ads od 249 € mesačne a vstupná stránka kampane od 490 €, všetko bez DPH. Rozpočet na samotnú reklamu platíte priamo reklamným platformám.",PRICE_NOTE]},
       {"q":"Sú poľnohospodári vôbec na sociálnych sieťach?","a":["Áno. Sociálne siete Syngenty oslovia na Slovensku a v Česku viac ako 6,5 milióna zobrazení ročne. Rozhoduje odborný a praktický obsah, nie reklamné heslá."]},
       {"q":"Viete pracovať podľa pravidiel medzinárodnej centrály?","a":["Áno. Obsah pripravujeme v súlade s globálnymi štandardmi značky a s centrálou komunikujeme v angličtine.",'Viac na stránke <a href="/spolupraca-pre-korporacie/">Spolupráca pre korporácie</a>.']},
       {"q":"Pripravíte obsah aj pre český trh?","a":["Áno. Obsah a kampane pripravujeme v slovenčine aj v češtine, na požiadanie aj v angličtine, nemčine a ukrajinčine."]},IND_START],
  cta=("Chcete osloviť pestovateľov?","Napíšte nám, čo vyrábate alebo predávate a pre ktoré plodiny. Do 24 hodín sa ozveme a pripravíme bezplatný audit vašich sociálnych sietí, webu a reklamy."),
  seo=("Marketing pre poľnohospodárstvo a agro firmy | UPVISION","Marketing pre agro firmy: sociálne siete, weby a kampane podľa sezóny. Pre Syngentu 6,5 mil.+ impresií ročne na Slovensku a v Česku. Bezplatný audit.","marketing pre poľnohospodárstvo")),
 "marketing-pre-hotely-a-gastro":dict(name="Hotely a gastro",title="Marketing pre hotely, gastro a nápojové značky",eyebrow="Odvetvie: hotely, gastro prevádzky a nápojové značky",
  h1=["Marketing pre hotely a gastro,"],hl="ktorý plní izby aj stoly.",
  lead="Hotelom, reštauráciám, kaviarňam a nápojovým značkám staviame weby s rezerváciou, spravujeme sociálne siete a pripravujeme kampane priamo v prevádzkach. Pre Schweppes sme pripravili súťažnú kampaň v gastro prevádzkach, pre hotel Grand Castle web napojený na rezervačný systém.",
  stats=[("2","súťažné kampane v prevádzkach: Schweppes a Poctivá limonáda"),("QR","zapojenie do súťaže cez QR kód priamo pri stole"),("Online","rezervácia ubytovania na webe hotela Grand Castle")],
  intro=("Hosť sa rozhoduje očami,","rezervuje tam, kde je to jednoduché.","Fotky, videá a recenzie rozhodnú, či si vás hosť vyberie. Jednoduchá rezervácia rozhodne, či to aj dokončí. Staráme sa o oboje."),
  bens=[("Camera","Obsah, na ktorý dostanete chuť","Fotky a krátke videá jedál, izieb a atmosféry natočí náš vlastný tím."),
        ("ClipboardCheck","Rezervácia na pár kliknutí","Web napojený na rezervačný systém, aby hosť nemusel volať ani písať."),
        ("Megaphone","Kampane priamo v prevádzke","Súťaže a akcie, ktoré podporia predaj pri stole a prepoja ho s webom a sociálnymi sieťami.")],
  how=("Od prvého dojmu po rezerváciu","Postup, ktorý spája sociálne siete, reklamu a web prevádzky."),
  steps=[("Ukážeme atmosféru","Pravidelný obsah na Instagrame a Facebooku: jedlá, izby, podujatia a ľudia z tímu.","Sociálne siete · Reels"),
         ("Oslovíme hostí z okolia aj z diaľky","Reklama cielená na mesto pri reštaurácii, na celé Slovensko či zahraničie pri hoteli.","Meta Ads · Google Ads"),
         ("Uľahčíme rezerváciu","Web s ponukou, cenami a rezerváciou, ktorá funguje aj z mobilu.","Web · Rezervačný systém"),
         ("Podporíme predaj na mieste","Súťaž alebo akcia v prevádzke, do ktorej sa hosť zapojí cez QR kód.","Kampaň v prevádzke · Web súťaže")],
  refs_title="Z praxe v hoteloch, gastre a nápojoch",refs=["namiesali-sme-zazitok-pre-schweppes-behind-the-tma-campaign","webova-stranka-segment-hotelierstvo","tma-campaign-pre-poctivu-limonadu","ecommerce-strategia-pre-solo-spirits"],
  svc=[("socialne-siete","Sociálne siete","Obsah, ktorý ukáže prevádzku tak, ako ju zažije hosť."),("meta-ads","Meta Ads","Reklama na Instagrame a Facebooku pre hostí z okolia."),
       ("weby-a-eshopy","Weby a e-shopy","Web s rezerváciou, menu a ponukou podujatí."),("video-reklamy","Video reklamy a Reels","Krátke videá z kuchyne, baru a izieb."),("branding","Branding","Vizuál značky, menu a materiály do prevádzky.")],
  faq_title="Otázky hotelov, gastro prevádzok a nápojových značiek",
  faq=[{"q":"Aké skúsenosti máte s hotelmi a gastrom?","a":["Pre Schweppes sme pripravili súťažnú kampaň v gastro prevádzkach, do ktorej sa hostia zapájali cez QR kód, a podobnú kampaň pre Poctivú limonádu. Pre hotel v historickom kaštieli Grand Castle sme vytvorili web napojený na rezervačný systém a pre Solo Spirits značku, web aj kampane.",'Pozrite si <a href="/referencia/namiesali-sme-zazitok-pre-schweppes-behind-the-tma-campaign/">prípadovú štúdiu Schweppes</a>.']},
       {"q":"Koľko stojí marketing pre hotel alebo reštauráciu?","a":["Správa sociálnych sietí stojí od 390 € mesačne, správa Meta Ads od 249 € mesačne a prezentačný web od 1 190 €, všetko bez DPH. Rozpočet na samotnú reklamu platíte priamo reklamným platformám.",PRICE_NOTE]},
       {"q":"Prepojíte web s naším rezervačným systémom?","a":["Áno. Web hotela Grand Castle sme napojili na externý rezervačný modul pre ubytovanie. Integrácie stoja od 390 € bez DPH, presnú cenu určíme podľa systému, ktorý používate."]},
       {"q":"Oplatí sa reklama aj menšej reštaurácii alebo kaviarni?","a":["Áno. Reklamu zobrazujeme len ľuďom vo vašom okolí, takže aj menší rozpočet stačí na to, aby o vás v meste vedeli. Začať sa dá správou profilu a jednou kampaňou."]},
       {"q":"Natočíte nám fotky a videá jedál a priestorov?","a":["Áno. Scenár, natáčanie aj strih robí náš vlastný tím. Krátke video stojí od 119 € za kus a deň foto a video produkcie od 490 €, bez DPH."]},IND_START],
  cta=("Chcete viac hostí?","Napíšte nám, akú prevádzku máte a v ktorom meste. Do 24 hodín sa ozveme a pripravíme bezplatný audit vašich sociálnych sietí, webu a reklamy."),
  seo=("Marketing pre hotely, reštaurácie a gastro | UPVISION","Marketing pre hotely, reštaurácie a nápojové značky: sociálne siete, weby s rezerváciou a kampane v prevádzkach. Referencie Schweppes, Grand Castle.","marketing pre hotely a reštaurácie")),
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

# ---------- Free tool: ROAS and PNO calculator ----------
from calc_roas import calc_html, SK as CALC_SK
CALC_URL="https://www.upvision.sk/kalkulacka-roas-pno/"
# Texts of the page. A translation (tools/calc_i18n.py) supplies the same keys; links are written as Slovak paths.
CALC_P={
 "title":"Kalkulačka ROAS a PNO","eyebrow":"Bezplatný nástroj","h1":"Kalkulačka ROAS a PNO.","hl":"Zarába vaša reklama?",
 "lead":"Zadajte výdavky na reklamu, tržby a maržu. Kalkulačka hneď vypočíta ROAS, PNO a hranicu, od ktorej reklama zarába. Zadarmo a bez registrácie.",
 "seo":("Kalkulačka ROAS a PNO: zarába vaša reklama? | UPVISION","Bezplatná kalkulačka ROAS a PNO. Zadajte výdavky na reklamu, tržby a maržu a hneď uvidíte návratnosť, hraničné PNO a či reklama zarába.","kalkulačka ROAS a PNO"),
 "f_eb":"Vzorce","f_h":"Ako kalkulačka počíta ROAS a PNO","f_lead":"Štyri vzorce, ktoré stačia na rozhodnutie, či reklama zarába. Všetky sumy sú bez DPH.",
 "fx":[("ROAS: návratnosť výdavkov na reklamu","ROAS = tržby z reklamy ÷ výdavky na reklamu × 100 %","Hovorí, koľko eur tržieb prinieslo jedno euro v reklame. Čím vyšší, tým lepšie. ROAS 100 % znamená, že tržby sa rovnajú výdavkom, čo je po odrátaní tovaru strata."),
       ("PNO: podiel nákladov na obrate","PNO = výdavky na reklamu ÷ tržby z reklamy × 100 %","Hovorí, aký podiel z tržieb reklama stála. Čím nižšie, tým lepšie. PNO sa dá priamo porovnať s maržou, ktorá je tiež podielom z tržieb."),
       ("Hranica ziskovosti","Hraničné PNO = hrubá marža<br>Hraničný ROAS = 100 ÷ hrubá marža × 100 %","Pri tejto hodnote reklama nezarába ani neprerába. Všetko, čo po odrátaní tovaru ostalo, išlo na reklamu."),
       ("Cieľové PNO","Cieľové PNO = hrubá marža − podiel, ktorý si chcete ponechať","Pri marži 35 % a potrebe ponechať si 15 % z tržieb na mzdy, sklad a zisk je cieľové PNO 20 %, teda ROAS 500 %.")],
 "tbl_cap":"Prepočet PNO na ROAS","th":["PNO","ROAS","Tržby z 1 € v reklame","Zarába pri marži nad"],"num":("{} %"," ",",","{} €"),
 "txt":'PNO a ROAS sú prevrátené hodnoty toho istého čísla: PNO = 10 000 ÷ ROAS a ROAS = 10 000 ÷ PNO, ak obe píšete v percentách. Podrobný výklad s príkladmi a najčastejšími chybami nájdete v článku <a href="/pno-a-roas/">PNO a ROAS: ako ich vypočítať a aká hodnota je dobrá</a>. Ďalšie pojmy ako CPA, CPL alebo konverzný pomer vysvetľuje <a href="/slovnik-online-marketingu/">slovník online marketingu</a>.',
 "n_eb":"Ďalší krok","n_h":"Čo urobiť s výsledkom","n_lead":"Výsledok je len začiatok. Podľa toho, kde vaše PNO oproti marži leží, sa líši ďalší postup.",
 "bens":[("PNO je hlboko pod maržou","Reklama zarába a pravdepodobne znesie vyšší rozpočet. Pridávajte postupne a sledujte, či PNO rastie pomalšie ako tržby. Príliš prísny cieľ kampane priškrtí a tržby klesnú."),
         ("PNO je tesne pod maržou","Na réžiu a zisk ostáva málo. Rozdeľte výsledok podľa kampaní a produktov: časť z nich býva hlboko v strate a kazí priemer. Tam uberte a rozpočet presuňte."),
         ("PNO je nad maržou","Reklama prerába. Najprv overte meranie hodnoty objednávok, potom vypnite stratové produkty a kľúčové slová. Výnimkou sú zákazníci, ktorí sa vracajú a zisk prinesú ďalšie nákupy.")],
 "after":'Kalkulačka počíta s priemerom za celý účet. Či zarába každá kampaň, produkt a kľúčové slovo zvlášť, ukáže až pohľad do účtov. Kampane spravujeme v rámci služby <a href="/sluzby/ppc-reklama/">PPC reklama</a>, meranie hodnoty objednávok nastavujeme v službe <a href="/sluzby/analytika/">Analytika a meranie</a> a ceny nájdete v <a href="/cennik/">cenníku</a>. Či funguje celý marketing, nielen reklama, ukáže <a href="/test-zdravia-marketingu/">test zdravia marketingu</a>.',
 "faq_h":"Časté otázky o ROAS a PNO",
 "faq":[("Ako sa počíta ROAS?","ROAS = tržby z reklamy ÷ výdavky na reklamu × 100 %. Ak reklama stála 2 000 € a priniesla tržby 10 000 €, ROAS je 500 %. Z každého eura v reklame máte 5 € tržieb."),
        ("Ako sa počíta PNO?","PNO (podiel nákladov na obrate) = výdavky na reklamu ÷ tržby z reklamy × 100 %. Pri výdavkoch 2 000 € a tržbách 10 000 € je PNO 20 %. Z každého eura tržieb ide 20 centov na reklamu."),
        ("Aké PNO je dobré?","Také, ktoré je nižšie ako vaša hrubá marža. Univerzálne číslo neexistuje: obchod s maržou 60 % zarába aj pri PNO 30 %, obchod s maržou 15 % by pri rovnakom PNO prerábal. Cieľové PNO nastavte pod maržu tak, aby ostalo aj na mzdy, sklad a zisk."),
        ("Ako z marže zistím minimálny ROAS?","Vydeľte 100 hrubou maržou v percentách a výsledok vynásobte 100. Pri marži 25 % je hraničný ROAS 400 %, pri marži 35 % je to 286 % a pri marži 50 % je to 200 %. Pod touto hodnotou reklama prerába."),
        ("Mám zadávať sumy s DPH alebo bez DPH?","Bez DPH, a to tržby aj výdavky. Ak tržby zadáte s DPH a výdavky bez nej, vyjde ROAS lepší než v skutočnosti. Od tržieb odrátajte aj storná a vrátený tovar, pretože reklamný systém ich nevidí."),
        ("Dá sa kalkulačka použiť aj pre firmu, ktorá nepredáva online?","Čiastočne. Firma, ktorá zbiera dopyty, nemá tržbu hneď pri konverzii. Do tržieb zadajte hodnotu zákaziek, ktoré z dopytov z reklamy naozaj vznikli. Bežnejšie sa pri dopytoch sleduje cena za dopyt a cena za zákazníka, ktoré vysvetľuje <a href=\"/slovnik-online-marketingu/#cpa-cpl\">slovník online marketingu</a>."),
        ("Ukladáte čísla, ktoré do kalkulačky zadám?","Nie. Výpočet prebieha vo vašom prehliadači a čísla sa nikam neodosielajú. K nám sa dostanú len vtedy, keď si výsledok sami pošlete e-mailom cez formulár pod kalkulačkou.")],
 "cta_h":"Chcete vedieť, kde vaša reklama stráca peniaze?","cta_p":"Pri bezplatnom audite prejdeme vaše kampane a meranie a ukážeme, ktoré časti účtu zarábajú a ktoré nie. Ozveme sa do 24 hodín v pracovný deň.",
 "features":["Výpočet ROAS","Výpočet PNO","Hraničné PNO a hraničný ROAS podľa marže","Cieľové PNO a rozpočet na reklamu","Cena za objednávku a jej strop"],"js_req":"Vyžaduje JavaScript","lang":"sk",
}
CALC_SEO=CALC_P["seo"]
def calc_schema(P=CALC_P,url=CALC_URL):
    data={"@context":"https://schema.org","@type":"WebApplication","@id":url+"#app","name":P["title"],"url":url,"description":P["seo"][1],
          "applicationCategory":"BusinessApplication","operatingSystem":"Web","browserRequirements":P["js_req"],"inLanguage":P["lang"],"isAccessibleForFree":True,
          "offers":{"@type":"Offer","price":"0","priceCurrency":"EUR"},"featureList":P["features"],
          "provider":{"@id":"https://www.upvision.sk/#organization"},"publisher":{"@id":"https://www.upvision.sk/#organization"}}
    js=json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("</","<\\/")
    return el("widget",{"html":f'<script type="application/ld+json">{js}</script>',"_title":"Štruktúrované dáta kalkulačky (pre Google a AI)"},w="html")
def calc_roas_page(P=CALC_P,L=CALC_SK,url=CALC_URL):
    fx='<div class="upv-rp-fx">'+"".join(f'<div><h3>{h}</h3><p class="upv-rp-eq">{eq}</p><p>{d}</p></div>' for h,eq,d in P["fx"])+'</div>'
    pc,th,dc,eu=P["num"]
    conv=[(10,"1"+th+"000","10"+dc+"00"),(15,"667","6"+dc+"67"),(20,"500","5"+dc+"00"),(25,"400","4"+dc+"00"),(30,"333","3"+dc+"33"),(40,"250","2"+dc+"50"),(50,"200","2"+dc+"00")]
    tbl=(f'<div class="upv-rp-tw"><table class="upv-rp-tbl"><caption class="upv-sr">{P["tbl_cap"]}</caption><thead><tr>'+"".join(f'<th scope="col">{t}</th>' for t in P["th"])+'</tr></thead><tbody>'
         +"".join(f'<tr><td>{pc.format(p)}</td><td>{pc.format(r)}</td><td>{eu.format(e)}</td><td>{pc.format(p)}</td></tr>' for p,r,e in conv)+'</tbody></table></div>')
    txt=f'<div class="upv-rp-txt"><p>{P["txt"]}</p></div>'
    bh="".join(f'<div class="upv-ben"><span class="upv-ic44">{icon(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in zip(("TrendingUp","Gauge","Target"),P["bens"]))
    after=f'<div class="upv-rp-txt"><p>{P["after"]}</p></div>'
    calc=section([el("widget",{"html":calc_html(L),"_title":"Kalkulačka ROAS a PNO"},w="html"),calc_schema(P,url)],"surface",anchor="kalkulacka",title="Kalkulačka",cls="upv-page")
    calc["settings"]["padding"]=box(56,32,112,32); calc["settings"]["padding_mobile"]=box(32,20,80,20)  # the tool starts right under the hero
    return [
        page_hero([(P["title"],None)],[P["h1"]],P["hl"],P["lead"],eyebrow_text=P["eyebrow"],compact=True),
        calc,
        section([sheader(P["f_h"],P["f_eb"],P["f_lead"]),T(fx+tbl+txt,extra={"_title":"Vzorce a prepočet"})],"light",title="Vzorce",cls="upv-page"),
        section([sheader(P["n_h"],P["n_eb"],P["n_lead"]),T(f'<div class="upv-bens">{bh}</div>'+after,extra={"_title":"Čo s výsledkom"})],"surface",title="Čo s výsledkom",cls="upv-page"),
        faq_section(P["faq_h"],[{"q":q,"a":[a]} for q,a in P["faq"]]),
        contact_section(P["cta_h"],P["cta_p"],anchor="audit",submit="Chcem bezplatný audit",variant="audit"),
    ]
page("kalkulacka-roas-pno","Kalkulačka ROAS a PNO")(lambda:calc_roas_page())

# ---------- Free tool: marketing health test ----------
from quiz_health import quiz_html, SK as QUIZ_SK
QUIZ_URL="https://www.upvision.sk/test-zdravia-marketingu/"
# Texts of the page. A translation (tools/quiz_i18n.py) supplies the same keys; links are written as Slovak paths.
QUIZ_P={
 "title":"Test zdravia marketingu","eyebrow":"Bezplatný nástroj","h1":"Test zdravia marketingu.","hl":"Ako zdravý je váš marketing?",
 "lead":"Odpovedzte na 8 otázok a za 2 minúty uvidíte skóre, slabé miesta a čo opraviť ako prvé. Zadarmo a bez registrácie.",
 "seo":("Test zdravia marketingu: 8 otázok, výsledok hneď | UPVISION","Bezplatný test marketingu pre majiteľov firiem. Odpovedzte na 8 otázok a za 2 minúty uvidíte skóre, slabé miesta a odporúčania, čo opraviť ako prvé.","test marketingu"),
 "a_eb":"8 oblastí","a_h":"Čo test hodnotí","a_lead":"Osem oblastí, ktoré rozhodujú o tom, či marketing prináša zákazníkov. Ku každej je v teste jedna otázka.",
 "areas":[
  ("Ciele a čísla","Či poznáte cenu za nového zákazníka. Bez nej sa rozpočet delí podľa pocitu, nie podľa výsledku."),
  ("Meranie","Či viete, z ktorého kanála prišiel dopyt alebo objednávka. Nastavujeme ho v službe <a href=\"/sluzby/analytika/\">Analytika a meranie</a>."),
  ("Web","Či web pravidelne prináša dopyty alebo objednávky. Súvisí s tým, ako sú postavené <a href=\"/sluzby/weby-a-eshopy/\">weby a e-shopy</a>."),
  ("Platená reklama","Či viete, že reklama zarába, a nielen koľko mala klikov. Pozrite si službu <a href=\"/sluzby/ppc-reklama/\">PPC reklama</a> alebo <a href=\"/kalkulacka-roas-pno/\">kalkulačku ROAS a PNO</a>."),
  ("Google a AI vyhľadávanie","Či vás ľudia nájdu, keď hľadajú službu, a nie názov firmy. Tomu sa venuje <a href=\"/sluzby/seo/\">SEO</a>."),
  ("Sociálne siete a obsah","Či obsah vzniká podľa plánu a s cieľom. Viac v službe <a href=\"/sluzby/socialne-siete/\">Sociálne siete</a>."),
  ("Existujúci zákazníci","Či pracujete s ľuďmi, ktorí už nakúpili: recenzie, e-maily, opakovaný predaj."),
  ("Stratégia a zodpovednosť","Či má marketing plán, rozpočet a človeka, ktorý zodpovedá za výsledok. Celé to rieši <a href=\"/riesenia/kompletny-marketing-na-kluc/\">Kompletný marketing na kľúč</a>."),
 ],
 "r_eb":"Skóre","r_h":"Ako čítať výsledok","r_lead":"Skóre je súčet bodov prepočítaný na stupnicu 0 až 100. Dôležitejšie než číslo je, ktoré oblasti vyšli najslabšie.",
 "levels":[("0 až 39: marketing stojí na náhode","Zákazníci prichádzajú hlavne z odporúčaní. Začnite meraním a webom, ktorý vie zachytiť dopyt. Až potom má zmysel platiť reklamu."),
           ("40 až 69: funguje, ale peniaze unikajú","Základ máte. Najviac získate opravou dvoch až troch najslabších oblastí, nie pridávaním nových kanálov."),
           ("70 až 100: dobrá kondícia","Dôležité veci máte pod kontrolou. Rast príde z doladenia detailov a z vyšších rozpočtov tam, kde reklama preukázateľne zarába.")],
 "after":'Test vychádza z vašich odpovedí, nie z dát. Presný obraz dá až pohľad do Google Analytics, reklamných účtov a na web. Ak robíte platenú reklamu, jej návratnosť si hneď overíte v <a href="/kalkulacka-roas-pno/">kalkulačke ROAS a PNO</a>. Pojmy ako konverzia alebo PNO vysvetľuje <a href="/slovnik-online-marketingu/">slovník online marketingu</a> a ceny služieb nájdete v <a href="/cennik/">cenníku</a>.',
 "faq_h":"Časté otázky o teste marketingu",
 "faq":[("Ako dlho test trvá?","Približne 2 minúty. Test má 8 otázok a pri každej vyberáte jednu z troch odpovedí. Výsledok vidíte hneď po poslednej otázke."),
        ("Pre koho je test určený?","Pre majiteľov a konateľov malých a stredných firiem, ktorí chcú rýchlo zistiť, kde ich marketing stráca výkon. Otázky sú napísané bez odborných pojmov a nepotrebujete k nim žiadne podklady."),
        ("Ako sa počíta skóre?","Každá odpoveď má 0, 1 alebo 2 body. Body sa sčítajú a prepočítajú na stupnicu 0 až 100. Skóre do 39 znamená, že marketing stojí na náhode, 40 až 69 že funguje s rezervami, a od 70 že je v dobrej kondícii."),
        ("Čo dostanem e-mailom?","Skóre, hodnotenie všetkých 8 oblastí a konkrétne odporúčanie k trom najslabším z nich. Do 24 hodín v pracovný deň sa ozveme aj s ponukou bezplatného auditu, pri ktorom sa pozrieme priamo na váš web, reklamu a meranie."),
        ("Je test zadarmo?","Áno. Test aj výsledok sú zadarmo a bez registrácie. E-mail zadávate len vtedy, ak chcete výsledok s odporúčaniami dostať do schránky."),
        ("Ukladáte moje odpovede?","Nie. Odpovede ostávajú vo vašom prehliadači. K nám sa dostanú len vtedy, keď si výsledok sami pošlete e-mailom cez formulár pod ním."),
        ("Nahradí test marketingový audit?","Nie. Test vychádza z vašich odpovedí a ukáže, kde hľadať. Audit sa pozerá na skutočné dáta: návštevnosť, reklamné účty, meranie a web. Preto ho po teste ponúkame ako ďalší krok, <a href=\"#audit\">bezplatne</a>.")],
 "cta_h":"Chcete vedieť, čo presne opraviť?","cta_p":"Pri bezplatnom audite prejdeme váš web, reklamu a meranie a povieme, kde marketing stráca výkon a čo má zmysel urobiť ako prvé. Ozveme sa do 24 hodín v pracovný deň.",
 "features":["8 otázok o marketingu firmy","Skóre 0 až 100","Hodnotenie 8 oblastí marketingu","Odporúčania k najslabším oblastiam e-mailom"],"audience":"Majitelia a konatelia malých a stredných firiem","js_req":"Vyžaduje JavaScript","lang":"sk",
}
QUIZ_SEO=QUIZ_P["seo"]
def quiz_schema(P=QUIZ_P,url=QUIZ_URL):
    data={"@context":"https://schema.org","@type":"WebApplication","@id":url+"#app","name":P["title"],"url":url,"description":P["seo"][1],
          "applicationCategory":"BusinessApplication","operatingSystem":"Web","browserRequirements":P["js_req"],"inLanguage":P["lang"],"isAccessibleForFree":True,
          "offers":{"@type":"Offer","price":"0","priceCurrency":"EUR"},"featureList":P["features"],
          "audience":{"@type":"BusinessAudience","name":P["audience"]},
          "provider":{"@id":"https://www.upvision.sk/#organization"},"publisher":{"@id":"https://www.upvision.sk/#organization"}}
    js=json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("</","<\\/")
    return el("widget",{"html":f'<script type="application/ld+json">{js}</script>',"_title":"Štruktúrované dáta testu (pre Google a AI)"},w="html")
def quiz_page(P=QUIZ_P,L=QUIZ_SK,url=QUIZ_URL):
    ar='<div class="upv-qz-ar">'+"".join(f'<div><h3>{i}. {t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(P["areas"],1))+'</div>'
    lh="".join(f'<div class="upv-ben"><span class="upv-ic44">{icon(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in zip(("Target","Gauge","TrendingUp"),P["levels"]))
    after=f'<div class="upv-qz-txt"><p>{P["after"]}</p></div>'
    quiz=section([el("widget",{"html":quiz_html(L),"_title":"Test zdravia marketingu"},w="html"),quiz_schema(P,url)],"surface",anchor="test",title="Test",cls="upv-page")
    quiz["settings"]["padding"]=box(56,32,112,32); quiz["settings"]["padding_mobile"]=box(32,20,80,20)  # the tool starts right under the hero
    return [
        page_hero([(P["title"],None)],[P["h1"]],P["hl"],P["lead"],eyebrow_text=P["eyebrow"],compact=True),
        quiz,
        section([sheader(P["a_h"],P["a_eb"],P["a_lead"]),T(ar,extra={"_title":"Oblasti testu"})],"light",title="Oblasti",cls="upv-page"),
        section([sheader(P["r_h"],P["r_eb"],P["r_lead"]),T(f'<div class="upv-bens">{lh}</div>'+after,extra={"_title":"Ako čítať výsledok"})],"surface",title="Výsledok",cls="upv-page"),
        faq_section(P["faq_h"],[{"q":q,"a":[a]} for q,a in P["faq"]]),
        contact_section(P["cta_h"],P["cta_p"],anchor="audit",submit="Chcem bezplatný audit",variant="audit"),
    ]
page("test-zdravia-marketingu","Test zdravia marketingu")(lambda:quiz_page())

if __name__=="__main__":
    out=sys.argv[1]; want=sys.argv[2:] or list(PAGES)
    os.makedirs(out,exist_ok=True)
    for slug in want:
        title,fn=PAGES[slug]
        p=os.path.join(out,f"page-{slug}.json")
        json.dump(page_doc(f"UPVISION – {title}",fn()),open(p,"w"),ensure_ascii=False,separators=(",",":"))
        print(slug,os.path.getsize(p))

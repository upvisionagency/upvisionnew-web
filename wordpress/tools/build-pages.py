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

if __name__=="__main__":
    out=sys.argv[1]; want=sys.argv[2:] or list(PAGES)
    os.makedirs(out,exist_ok=True)
    for slug in want:
        title,fn=PAGES[slug]
        p=os.path.join(out,f"page-{slug}.json")
        json.dump(page_doc(f"UPVISION – {title}",fn()),open(p,"w"),ensure_ascii=False,separators=(",",":"))
        print(slug,os.path.getsize(p))

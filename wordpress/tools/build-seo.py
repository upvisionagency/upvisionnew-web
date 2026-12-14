"""Builds data/seo.json: SEO title and description of every page, taken from the Lovable routes.
Usage: python3 -I build-seo.py"""
import json, os
HERE=os.path.dirname(os.path.abspath(__file__))
C=json.load(open(os.path.join(HERE,"..","data","content.json")))
P=[
 ("/","Online marketingová agentúra s výsledkami","Online marketingová agentúra UPVISION: stratégia, reklamy, video a meranie v jednom tíme. ROAS 1 166 % pre e-shop. Bezplatný audit, ozveme sa do 24 hodín."),
 ("/o-nas","Marketingová agentúra Senica a Bratislava","Marketingová agentúra zo Senice a Bratislavy, na trhu od roku 2015. Google Partner, klienti ako Deutsche Telekom a Syngenta. Priamy kontakt so zakladateľom."),
 ("/informacna-povinnost-gdpr","Zásady ochrany osobných údajov","Informácie o tom, ako spoločnosť upvision.s.r.o. spracúva osobné údaje a aké sú vaše práva."),
 ("/cookies","Cookies","Čo web upvision.sk ukladá vo vašom prehliadači, čo o návštevách meriame a ako zmeníte svoju voľbu."),
 ("/kariera","Kariéra: voľné pracovné pozície","Pracovné ponuky v online marketingovej agentúre UPVISION v Senici. Pozrite si otvorené pozície alebo nám pošlite životopis."),
 ("/kontakt","Kontakt: bezplatný marketingový audit","Kontakt na marketingovú agentúru UPVISION v Senici. Dohodnite si bezplatný marketingový audit, ozveme sa do 24 hodín. Tel. +421 918 995 516."),
 ("/pre-marketingovych-riaditelov","Outsourcing marketingu pre marketingové tímy","Outsourcing marketingu pre marketingových riaditeľov: PPC, video a weby podľa vašej stratégie a reporty pre vedenie. Robili sme pre Deutsche Telekom aj Syngentu."),
 ("/reklamy","Video reklamy a Reels pre sociálne siete – portfólio","Portfólio video reklám a Instagram Reels od UPVISION: celkový dosah 12 videí: 1 136 834. Scenár, natáčanie, strih aj reklama v jednom tíme."),
 ("/sluzby","Marketingové služby od stratégie po reklamu","Marketingové služby v jednom tíme: stratégia, PPC reklama, video, weby, SEO a meranie. Ku každej službe výsledok konkrétneho klienta. Bezplatný audit."),
 ("/sluzby/ppc-reklama","PPC reklama, ktorá sa vám vráti","PPC reklama na Googli, Facebooku a Instagrame riadená podľa ROAS a reálnych objednávok. 1 166 % ROAS pre Annemarie Börlind. Bezplatný audit účtu."),
 ("/sluzby/google-ads","Google Ads správa kampaní s výsledkami","Správa Google Ads: vyhľadávanie, Shopping, Performance Max a YouTube. Google Partner. Bezplatný audit Google Ads a merania, ozveme sa do 24 hodín."),
 ("/sluzby/chatgpt-ads","ChatGPT Ads: reklama v ChatGPT pre firmy","Reklama v ChatGPT (ChatGPT Ads) pre slovenské firmy: nastavenie účtu, meranie konverzií, reklamy a vyhodnotenie spolu s Google Ads a Meta Ads. Bezplatný audit."),
 ("/sluzby/video-reklamy","Video reklamy a Reels, ktoré si ľudia pozrú","Video reklamy a Reels od scenára po kampaň. Celkový dosah 12 videí: 1 136 834. Natáčame, strihame aj spustíme reklamu."),
 ("/riesenia","Online marketingová stratégia podľa vášho cieľa","Online marketingová stratégia podľa toho, čo potrebujete: viac predajov, viac dopytov, silnejšia značka. Výsledky klientov a bezplatný audit."),
 ("/riesenia/kompletny-marketing-na-kluc",C["turnkey"]["seoTitle"],C["turnkey"]["description"]),
 ("/tipy","Tipy na online marketing","Praktické rady a novinky z online marketingu: PPC reklama, SEO, sociálne siete aj weby."),
 ("/tipy/caste-otazky","Časté otázky o online marketingu","Prehľadne a zrozumiteľne o PPC reklame, Googli, sociálnych sieťach, remarketingu aj meraní výsledkov."),
 ("/referencie","Referencie a výsledky klientov","Referencie marketingovej agentúry UPVISION: prípadové štúdie s číslami. Deutsche Telekom, Syngenta, Schweppes, X-BIONIC, Annemarie Börlind."),
]
areas={a["slug"]:a for g in C["serviceGroups"] for a in g["areas"]}
for k in ("areaPages","servicePages"):
    for s,v in C[k].items():
        a=areas.get(s,{})
        P.append((f"/sluzby/{s}",v.get("seoTitle") or a.get("name",s),v.get("seoDescription") or a.get("short","")))
sols={s["slug"]:s for s in C["solutions"]}
for s,v in C["solutionPages"].items():
    P.append((f"/riesenia/{s}",sols[s]["short"],v.get("lead") or sols[s]["lead"]))
out=[{"path":p,"title":f"{t} | UPVISION","desc":d} for p,t,d in P]
json.dump(out,open(os.path.join(HERE,"..","data","seo.json"),"w"),ensure_ascii=False,indent=1)
for o in out:
    print(len(o["title"]),len(o["desc"]),o["path"])

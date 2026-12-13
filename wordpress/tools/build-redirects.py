"""Builds data/redirects.csv: old upvision.sk URLs whose address changes on the new site.
Articles (275) and SK references (37) keep their addresses, so they need no redirect."""
import csv, os
HERE=os.path.dirname(os.path.abspath(__file__))
R=[]
def add(src,dst,code=301,note=""): R.append((src,dst,code,note))
S="/sluzba/"; N="/sluzby/"
svc={
 "ppc-reklama/":"ppc-reklama/","ppc-reklama/ppc-strategie/":"ppc-reklama/","ppc-reklama/remarketing/":"ppc-reklama/",
 "ppc-reklama/google-reklama/":"google-ads/","ppc-reklama/facebook-reklama/":"meta-ads/","ppc-reklama/reklama-na-instagrame/":"meta-ads/",
 "ppc-reklama/webova-analytika/":"analytika/",
 "marketing-na-socialnych-sietach/":"socialne-siete/","marketing-na-socialnych-sietach/komunikacna-strategia-na-socialnych-sietach/":"socialne-siete/",
 "marketing-na-socialnych-sietach/sprava-socialnych-sieti/":"socialne-siete/#sprava-socialnych-sieti",
 "marketing-na-socialnych-sietach/reklamne-kampane-pre-socialne-siete/":"meta-ads/","marketing-na-socialnych-sietach/video-na-socialne-siete/":"video-reklamy/",
 "copywriting/":"socialne-siete/#copywriting","seo-optimalizacia/":"seo/","graficky-dizajn/":"branding/#graficky-dizajn","branding/":"branding/",
 "tvorba-web-stranok/":"weby-a-eshopy/","tvorba-web-stranok/frontend-a-backend-programovanie/":"weby-a-eshopy/#tvorba-webovych-stranok",
 "tvorba-web-stranok/sprava-web-stranok/":"weby-a-eshopy/#sprava-webu","tvorba-web-stranok/ecommerce-a-tvorba-e-shopov/":"weby-a-eshopy/#eshopy",
 "tvorba-web-stranok/implementacia-gdpr-a-cookies-na-web/":"weby-a-eshopy/","ai-riesenia/":"ai-riesenia/"}
for k,v in svc.items(): add(S+k,N+v)
add(S+"ppc-reklama/lead-generation-ads/","/riesenia/viac-dopytov/")
add("/blog/","/tipy/"); add("/hr-ebook/","/tipy/",note="e-book už nie je")
for c in ["marketing","social-media","web-a-it"]: add(f"/category/{c}/","/tipy/")
add("/category/case-studies/","/referencie/")
add("^/kategoria/(.*)","/tipy/",note="regex: všetky staré kategórie článkov")
for c in ["case-studies","ppc-reklama","socialne-siete","trendy-a-tipy","weby-a-webove-aplikacie"]: add(f"/kategoria-referencie/{c}/","/referencie/")
add("/tajomstva-efektivneho-vyhladavania-ktore-pozna-malokto-2/","/tajomstva-efektivneho-vyhladavania-ktore-pozna-malokto/",note="duplicitný článok, novšia verzia na čistej adrese")
# English: old upvision.sk/en/* addresses -> the new English version (/en/ on the new site, later www.upvision.digital).
E="/en/services/"
en_pages={"":"/en/","contact/":"/en/contact/","careers/":"/en/careers/","privacy-policy/":"/en/privacy-policy/","cookies-2/":"/en/cookies/","references/":"/en/references/","blog/":"/en/tips/","services/":"/en/services/","about-us/":"/en/about-us/"}
for k,v in en_pages.items():
    if "/en/"+k!=v: add("/en/"+k,v)
en_svc={"graphic-design/":"branding/","branding-2/":"branding/","copywriting-2/":"social-media/",
 "social-media-marketing/":"social-media/","social-media-marketing/video-on-social-networks/":"video-ads/","social-media-marketing/social-network-management/":"social-media/",
 "social-media-marketing/advertising-campaigns-for-social-networks/":"meta-ads/","social-media-marketing/communication-strategy-on-social-networks/":"social-media/",
 "seo-optimization/":"seo/","creation-of-web-pages/":"websites-and-eshops/","creation-of-web-pages/ecommerce-and-e-shop-creation/":"websites-and-eshops/",
 "creation-of-web-pages/frontend-and-backend-programming/":"websites-and-eshops/","creation-of-web-pages/website-management/":"websites-and-eshops/",
 "creation-of-web-pages/implementation-of-gdpr-and-cookies-on-the-web/":"websites-and-eshops/","ppc-advertising/":"ppc-advertising/","ppc-advertising/web-analytics/":"analytics/",
 "ppc-advertising/remarketing/":"ppc-advertising/","ppc-advertising/facebook-advertising/":"meta-ads/","ppc-advertising/advertising-on-instagram/":"meta-ads/",
 "ppc-advertising/google-advertising/":"google-ads/","ppc-advertising/ppc-strategy/":"ppc-advertising/","ai-solutions/":"ai-solutions/"}
for k,v in en_svc.items(): add("/en/service/"+k,E+v)
add("/en/service/ppc-advertising/lead-generation-ads/","/en/solutions/more-leads/")
# English references keep their old slugs (/en/reference/<slug>/), only the one without a counterpart moves.
add("/en/reference/website-development-for-industrial-services/","/en/references/",note="EN referencia na novom webe nie je")
for k,v in {"social-networks-psychology-and-marketing-in-practice":"social-media-psychology-and-marketing-in-practice",
 "google-ai-overviews-the-new-era-of-google-search":"google-ai-overviews-a-new-era-of-google-search",
 "creating-a-website-based-on-wcag":"building-a-website-based-on-wcag"}.items(): add(f"/en/{k}/",f"/en/{v}/")
for k in ["assistant-director-in-a-digital-agency","junior-social-media-manager","online-marketer-performance-specialist","graphic-designer"]: add(f"/en/job-position/{k}/","/en/careers/")
for k in ["marketing-en","social-media-en"]: add(f"/en/category/{k}/","/en/tips/")
for k in ["case-studies-en","ppc-ads","social-media","trends-and-tips","websites-and-web-apps"]: add(f"/en/reference-category/{k}/","/en/references/")
for p in ("../data/redirects.csv","/mnt/project-files/wordpress/presmerovania-301.csv"):
    with open(os.path.join(HERE,p) if not p.startswith("/mnt") else p,"w",newline="",encoding="utf-8-sig") as f:
        w=csv.writer(f,delimiter=";",lineterminator="\n"); w.writerow(["Stará adresa","Nová adresa","Kód","Poznámka"]); w.writerows(R)
print(len(R),sum(1 for r in R if r[2]==301),sum(1 for r in R if r[2]==302))

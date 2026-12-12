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
add("/kariera/","/kariera/",note="rovnaká adresa, stránku Kariéra treba ešte postaviť")
for j in ["junior-social-media-manazer","asistent-ka-riaditela-v-digitalnej-agenture","online-marketer-performance-specialist","graficky-dizajner-ka"]:
    add(f"/pracovna-pozicia/{j}/",f"/kariera/{j}/",note="platí, ak inzerát ostáva; inak na /kariera/")
for c in ["marketing","social-media","web-a-it"]: add(f"/category/{c}/","/tipy/")
add("/category/case-studies/","/referencie/")
add("^/kategoria/(.*)","/tipy/",note="regex: všetky staré kategórie článkov")
for c in ["case-studies","ppc-reklama","socialne-siete","trendy-a-tipy","weby-a-webove-aplikacie"]: add(f"/kategoria-referencie/{c}/","/referencie/")
# English: temporary (302) to the Slovak page until the English version exists.
T="dočasne na SK, po spustení EN verzie zmeniť na EN adresu"
en_pages={"":"/","contact/":"/kontakt/","careers/":"/kariera/","privacy-policy/":"/informacna-povinnost-gdpr/","cookies-2/":"/cookies/","references/":"/referencie/","blog/":"/tipy/","services/":"/sluzby/","about-us/":"/o-nas/"}
for k,v in en_pages.items(): add("/en/"+k,v,302,T)
en_svc={"graphic-design/":"branding/#graficky-dizajn","branding-2/":"branding/","copywriting-2/":"socialne-siete/#copywriting",
 "social-media-marketing/":"socialne-siete/","social-media-marketing/video-on-social-networks/":"video-reklamy/","social-media-marketing/social-network-management/":"socialne-siete/#sprava-socialnych-sieti",
 "social-media-marketing/advertising-campaigns-for-social-networks/":"meta-ads/","social-media-marketing/communication-strategy-on-social-networks/":"socialne-siete/",
 "seo-optimization/":"seo/","creation-of-web-pages/":"weby-a-eshopy/","creation-of-web-pages/ecommerce-and-e-shop-creation/":"weby-a-eshopy/#eshopy",
 "creation-of-web-pages/frontend-and-backend-programming/":"weby-a-eshopy/#tvorba-webovych-stranok","creation-of-web-pages/website-management/":"weby-a-eshopy/#sprava-webu",
 "creation-of-web-pages/implementation-of-gdpr-and-cookies-on-the-web/":"weby-a-eshopy/","ppc-advertising/":"ppc-reklama/","ppc-advertising/web-analytics/":"analytika/",
 "ppc-advertising/remarketing/":"ppc-reklama/","ppc-advertising/facebook-advertising/":"meta-ads/","ppc-advertising/advertising-on-instagram/":"meta-ads/",
 "ppc-advertising/google-advertising/":"google-ads/","ppc-advertising/ppc-strategy/":"ppc-reklama/","ai-solutions/":"ai-riesenia/"}
for k,v in en_svc.items(): add("/en/service/"+k,N+v,302,T)
add("/en/service/ppc-advertising/lead-generation-ads/","/riesenia/viac-dopytov/",302,T)
en_ref={"google-ads-for-gepard-finance":"google-ads-pre-gepard-finance","website-for-talent-solutions-recruitment-agency":"webova-stranka-pre-personalnu-agenturu-talent-solutions",
 "website-for-the-accounting-firm-bps-group":"webova-stranka-pre-uctovnu-firmu-bps-group","we-have-mixed-up-an-experience-for-schweppes-behind-the-tma-campaign":"namiesali-sme-zazitok-pre-schweppes-behind-the-tma-campaign",
 "booking-engine-website-for-storange-sk":"rezervacny-system-webova-stranka-pre-storange-sk","creating-a-website-for-windowglass":"vytvorenie-webovej-stranky",
 "website-development-for-industrial-services":None,"website-of-the-hotel-industry-segment":"webova-stranka-segment-hotelierstvo",
 "website-for-recruitment-agency-storadis-hr":"webova-stranka-pre-personalnu-agenturu-storadis-hr","fintech-startup-website-for-mortgage-from-mobile":"webova-stranka-fintech-startup-pre-hypoteka-z-mobilu",
 "social-networks-facebook-and-instagram-for-kancelaria-ba-sk":"socialne-siete-facebook-a-instagram-pre-kancelaria-ba-sk","web-application-esignature-for-finanzpartner":"webova-aplikacia-epodpis-pre-finanzpartner",
 "presentation-website-for-digfin-fintech-platform":"prezentacny-web-pre-fintech-platformu-digfin","web-content-management-for-syngenta":"obsahova-sprava-webu-pre-syngenta",
 "website-for-devens-law-firm":"webova-stranka-pre-advokatsku-kancelariu-devens","ppc-advertising-google-ads-for-stylish-acupiercing":"ppc-reklama-google-ads-pre-stylovy-akupiercing",
 "adwords-advertising-for-aluminium-systems-manufacturer":"adwords-reklama","social-network-management-for-self-storage-warehouses":"sprava-social-media-pre-self-storage-sklady",
 "social-media-marketing-for-a-global-producer-of-plant-protection-products":"sprava-socials-pre-svetoveho-producenta-pripravkov-na-ochranu-rastlin",
 "social-media-management-facebook-and-instagram":"sprava-socialnych-sieti-facebook-a-instagram","instagram-advertising-and-social-media-management":"instagram-reklama-a-sprava-social-media",
 "online-advertising-on-social-networks-segment-glazing":"online-reklama-na-socialnych-sietach","website-development-for-lugera-croatia-effective-job-portal":"tvorba-webstranky-pre-lugera-chorvatsko-efektivny-job-portal",
 "advertising-portal-web-for-bridee-sk":"inzertny-portal-web-pre-bridee-sk","website-for-ok-mont":"webova-stranka-pre-firmu-ok-mont"}
for k,v in en_ref.items(): add(f"/en/reference/{k}/",f"/referencia/{v}/" if v else "/referencie/",302,T+("" if v else "; SK náprotivok som nenašiel, prosím o kontrolu"))
for k in ["social-networks-psychology-and-marketing-in-practice","google-ai-overviews-the-new-era-of-google-search","creating-a-website-based-on-wcag"]: add(f"/en/{k}/","/tipy/",302,T+"; doplním SK článok, ak ho určíte")
for k in ["assistant-director-in-a-digital-agency","junior-social-media-manager","online-marketer-performance-specialist","graphic-designer"]: add(f"/en/job-position/{k}/","/kariera/",302,T)
for k in ["marketing-en","social-media-en"]: add(f"/en/category/{k}/","/tipy/",302,T)
for k in ["case-studies-en","ppc-ads","social-media","trends-and-tips","websites-and-web-apps"]: add(f"/en/reference-category/{k}/","/referencie/",302,T)
for p in ("../data/redirects.csv","/mnt/project-files/wordpress/presmerovania-301.csv"):
    with open(os.path.join(HERE,p) if not p.startswith("/mnt") else p,"w",newline="",encoding="utf-8-sig") as f:
        w=csv.writer(f,delimiter=";"); w.writerow(["Stará adresa","Nová adresa","Kód","Poznámka"]); w.writerows(R)
print(len(R),sum(1 for r in R if r[2]==301),sum(1 for r in R if r[2]==302))

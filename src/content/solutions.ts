import type { LinkProps } from "@tanstack/react-router";
import { BarChart3, Bot, Clock, Coins, Fingerprint, Gauge, LayoutTemplate, MailCheck, Megaphone, MessagesSquare, MousePointerClick, Palette, ShieldCheck, ShoppingCart, Sprout, Timer, TrendingUp, Zap, type LucideIcon } from "lucide-react";
import { eshopFaq, type Faq } from "@/content/faq";
import { reels, type Reference } from "@/content/references";

export type ShowcaseCard = Pick<Reference, "slug" | "client" | "category" | "tag" | "summary" | "image" | "stat" | "statLabel">;

export type SolutionPageContent = {
  eyebrow: string;
  lines: string[];
  highlight: string;
  lead: string;
  cta: string;
  intro: { title: string; accent?: string; lead: string };
  benefits: { icon: LucideIcon; t: string; d: string }[];
  how: { title: string; lead: string };
  steps: { t: string; d: string; tag: string }[];
  refsTitle?: string;
  /** Slugs of case studies from references.ts, in display order. */
  refs: string[];
  /** A showcase that has no case-study page of its own and links elsewhere. */
  extraRef?: { card: ShowcaseCard; to: LinkProps["to"] };
  servicesTitle: string;
  services: { slug: string; name: string; desc: string }[];
  newsletter?: boolean;
  faqTitle: string;
  faq: Faq[];
  closing: { title: string; lead: string };
};

const q = (question: string, answer: string): Faq => ({ q: question, a: [answer] });
const closingLead = "Prejdeme vaše ciele a navrhneme, ako ich dosiahnuť.";

export const solutionPages: Record<string, SolutionPageContent> = {
  "viac-predajov-z-eshopu": {
    eyebrow: "Chcem viac predajov z e-shopu",
    lines: ["Viac objednávok", "z e-shopu,"],
    highlight: "ktoré sa oplatia",
    lead: "Pomôžeme vášmu e-shopu získať viac objednávok a vyššie tržby. Reklamu na Googli a sociálnych sieťach nastavíme tak, aby každé euro pracovalo tam, kde predáva najviac.",
    cta: "Bezplatný marketingový audit",
    intro: { title: "Váš e-shop môže predávať viac.", accent: "Ukážeme vám ako.", lead: "Postaráme sa o celý výkonnostný marketing vášho e-shopu, od reklamy cez kreatívu až po meranie. Vy sa môžete venovať produktom a zákazníkom." },
    benefits: [
      { icon: ShoppingCart, t: "Viac zákazníkov, ktorí nakupujú", d: "Oslovíme ľudí, ktorí majú o vaše produkty skutočný záujem, a privedieme ich priamo k nákupu." },
      { icon: TrendingUp, t: "Reklama, ktorá sa vám vráti", d: "Kampane riadime podľa tržieb a návratnosti, nie podľa počtu kliknutí. Rozpočet presúvame tam, kde zarába." },
      { icon: BarChart3, t: "Jasný prehľad o výsledkoch", d: "Vo vlastnom online prehľade vidíte tržby, náklady a návratnosť každej kampane. Kedykoľvek a bez čakania na report." },
    ],
    how: { title: "Ako vám pomôžeme predávať viac?", lead: "Sprevádzame zákazníka od prvého kontaktu s vašou značkou až po dokončenú objednávku. Každý krok na seba nadväzuje a spolu tvoria fungujúci systém." },
    steps: [
      { t: "Oslovíme nových zákazníkov", d: "Vaše produkty ukážeme ľuďom, ktorí o ne majú záujem, na Facebooku a Instagrame.", tag: "Meta Ads · Video" },
      { t: "Budete na Googli prví", d: "Keď zákazník hľadá váš produkt, uvidí vašu ponuku s cenou a fotkou hneď navrchu.", tag: "Google Shopping · Performance Max" },
      { t: "Privedieme ich späť", d: "Návštevníkom, ktorí ešte nenakúpili, vašu ponuku pripomenieme v správnej chvíli.", tag: "Dynamický remarketing" },
      { t: "Zmeriame každé euro", d: "Presne viete, ktorá kampaň priniesla objednávku a akú má návratnosť.", tag: "GA4 · Looker Studio · Meranie konverzií" },
    ],
    refsTitle: "E-shopy, ktoré s nami predávajú viac",
    refs: ["ppc-reklamy-pre-x-bionic", "ppc-kampane-pre-eshop-s-prirodnou-kozmetikou"],
    servicesTitle: "Služby pre marketing e-shopu",
    services: [
      { slug: "google-ads", name: "Google Ads", desc: "Shopping, Performance Max a vyhľadávanie pre ľudí, ktorí chcú kúpiť." },
      { slug: "meta-ads", name: "Meta Ads", desc: "Produktové a video kampane na Facebooku a Instagrame." },
      { slug: "analytika", name: "Analytika a meranie", desc: "GA4, meranie konverzií a prehľadný online report." },
    ],
    newsletter: true,
    faqTitle: "Časté otázky majiteľov e-shopov",
    faq: eshopFaq,
    closing: { title: "Poďme zvýšiť predaje vášho e-shopu", lead: "Na nezáväznej konzultácii prejdeme vaše ciele a navrhneme konkrétny postup, ako ich dosiahnuť." },
  },
  "viac-dopytov": {
    eyebrow: "Chcem viac dopytov od zákazníkov",
    lines: ["Viac dopytov."],
    highlight: "Každý mesiac.",
    lead: "Pravidelné dopyty z Googlu, sociálnych sietí a webu. Reklama, web aj meranie v jednom tíme.",
    cta: "Bezplatný marketingový audit",
    intro: { title: "Dopyty nenecháme na náhodu.", lead: "Reklama, web a meranie v jednom systéme. Vy už len vybavujete zákazníkov." },
    benefits: [
      { icon: MessagesSquare, t: "Stabilný prísun dopytov", d: "Oslovíme ľudí, ktorí vašu službu práve hľadajú." },
      { icon: Coins, t: "Rozumná cena za dopyt", d: "Rozpočet presúvame tam, kde prináša kvalitných záujemcov." },
      { icon: MailCheck, t: "Žiadny dopyt sa nestratí", d: "Formuláre napojíme na e-mail aj CRM." },
    ],
    how: { title: "Ako získate viac dopytov?", lead: "Štyri kroky od prvého kliknutia po zákazku." },
    steps: [
      { t: "Zachytíme dopyt", d: "Keď vás niekto hľadá na Googli, uvidí vás medzi prvými.", tag: "Google Ads · Vyhľadávanie" },
      { t: "Oslovíme nových záujemcov", d: "Cielená reklama na Facebooku a Instagrame.", tag: "Meta Ads · Formuláre" },
      { t: "Premeníme návštevu na dopyt", d: "Vstupná stránka, ktorá presvedčí.", tag: "Vstupná stránka · Formulár" },
      { t: "Zmeriame výsledky", d: "Viete, odkiaľ dopyt prišiel a koľko stál.", tag: "GA4 · Meranie konverzií · CRM" },
    ],
    refsTitle: "Firmy, ktorým prinášame viac dopytov",
    refs: ["lead-generation-kampane-pre-ziza-sk", "webova-platforma-s-integraciou-hr-systemu-pre-dtse"],
    servicesTitle: "Služby pre viac dopytov",
    services: [
      { slug: "google-ads", name: "Google Ads", desc: "Reklama pre ľudí, ktorí vás hľadajú." },
      { slug: "meta-ads", name: "Meta Ads", desc: "Kampane s formulármi." },
      { slug: "weby-a-eshopy", name: "Weby a e-shopy", desc: "Vstupné stránky, ktoré predávajú." },
      { slug: "ai-riesenia", name: "AI a automatizácia", desc: "Rýchla reakcia na každý dopyt." },
      { slug: "analytika", name: "Analytika a meranie", desc: "Prehľad o každom dopyte." },
    ],
    faqTitle: "Časté otázky o získavaní dopytov",
    faq: [
      q("Pre koho je riešenie vhodné?", "Pre firmy so službami a B2B firmy, ktoré získavajú zákazníkov cez dopyty."),
      q("Kedy prídu prvé dopyty?", "Zvyčajne do niekoľkých týždňov od spustenia."),
      q("Koľko ma stojí jeden dopyt?", "Cenu každého dopytu vidíte v online prehľade."),
      q("Potrebujem nový web?", "Nie vždy. Často stačí jedna dobrá vstupná stránka."),
    ],
    closing: { title: "Poďme získať viac dopytov pre vašu firmu", lead: closingLead },
  },
  "prva-strana-na-googli": {
    eyebrow: "SEO, GEO a viditeľnosť vo vyhľadávaní",
    lines: ["Buďte viditeľní."],
    highlight: "Pred konkurenciou.",
    lead: "Dostaneme vás vyššie v Googli aj v AI vyhľadávaní. SEO, obsah a reklama v jednom tíme.",
    cta: "Bezplatný marketingový audit",
    intro: { title: "Nestačí byť online. Musíte byť viditeľní.", lead: "SEO, obsah, autorita webu a reklama v jednej stratégii." },
    benefits: [
      { icon: MousePointerClick, t: "Viac návštev bez platby za klik", d: "Lepšie pozície prinášajú zákazníkov z Googlu zadarmo." },
      { icon: Bot, t: "Viditeľnosť v AI", d: "Web pripravíme tak, aby vás citovali ChatGPT aj Gemini." },
      { icon: Timer, t: "Výsledky hneď aj dlhodobo", d: "Reklama prináša zákazníkov hneď, SEO natrvalo." },
    ],
    how: { title: "Od analýzy k prvej strane.", lead: "SEO je systematická práca, nie jednorazová úprava." },
    steps: [
      { t: "Analyzujeme potenciál", d: "Kľúčové slová a príležitosti, ktoré konkurencia nevyužíva.", tag: "Analýza kľúčových slov" },
      { t: "Opravíme technické základy", d: "Rýchly web, ktorému Google rozumie.", tag: "Technické SEO · Core Web Vitals" },
      { t: "Tvoríme obsah s potenciálom", d: "Texty pre ľudí, Google aj AI.", tag: "Obsahové SEO · GEO" },
      { t: "Budujeme autoritu", d: "Kvalitné odkazy a pravidelné vyhodnotenie.", tag: "Linkbuilding · Search Console" },
    ],
    refsTitle: "Výsledky, za ktorými stoja dáta.",
    refs: ["ppc-reklamy-pre-x-bionic", "ppc-kampane-pre-eshop-s-prirodnou-kozmetikou"],
    servicesTitle: "Služby pre viditeľnosť",
    services: [
      { slug: "seo", name: "SEO a AI vyhľadávanie", desc: "Technické a obsahové SEO aj GEO." },
      { slug: "google-ads", name: "Google Ads", desc: "Reklama vo vyhľadávaní." },
      { slug: "weby-a-eshopy", name: "Weby a e-shopy", desc: "Web pripravený na SEO." },
      { slug: "copywriting", name: "Copywriting", desc: "Texty pre ľudí aj vyhľadávače." },
      { slug: "analytika", name: "Analytika a meranie", desc: "Pozície, návštevnosť a konverzie." },
    ],
    faqTitle: "Časté otázky o SEO, GEO a AI vyhľadávaní",
    faq: [
      q("Kedy SEO prinesie výsledky?", "Prvé zlepšenia o pár týždňov, výrazný rast po niekoľkých mesiacoch."),
      q("Garantujete prvé miesto?", "Nie, poradie určuje Google. Garantujeme poctivú prácu a pravidelné vyhodnotenie."),
      q("Čo je GEO?", "Optimalizácia pre AI vyhľadávanie, aby vás citovali ChatGPT, Gemini či AI Overviews."),
      q("SEO alebo Google Ads?", "Ideálne oboje. Reklama prináša zákazníkov hneď, SEO dlhodobo."),
    ],
    closing: { title: "Získajte náskok vo vyhľadávaní.", lead: closingLead },
  },
  "silna-znacka": {
    eyebrow: "Branding a budovanie povedomia o značke",
    lines: ["Silná značka"],
    highlight: "predáva za vás.",
    lead: "Stratégia, branding a kreatíva pre značku, ktorá vynikne medzi konkurenciou.",
    cta: "Bezplatný marketingový audit",
    intro: { title: "Značky, ktoré majú na trhu svoje miesto.", lead: "Od stratégie po vizuál a komunikáciu. Značka, ktorej ľudia veria." },
    benefits: [
      { icon: Fingerprint, t: "Jasné odlíšenie", d: "Ukážeme, čím ste iní ako konkurencia." },
      { icon: Megaphone, t: "Väčšie povedomie", d: "Kampane a video, ktoré dostanú značku k ľuďom." },
      { icon: Palette, t: "Jednotný štýl", d: "Rovnaký vizuál a tón všade, kde vás stretnú." },
    ],
    how: { title: "Od stratégie k rozpoznateľnosti.", lead: "Každé kreatívne rozhodnutie má jasný dôvod." },
    steps: [
      { t: "Stratégia značky", d: "Pozicioning, hodnoty a tón komunikácie.", tag: "Brand stratégia · Pozicioning" },
      { t: "Vizuálna identita", d: "Logo, farby, písmo a brand manuál.", tag: "Logo · Brand manuál" },
      { t: "Kreatíva a video", d: "Obsah, ktorý ukáže, kým ste.", tag: "Video · Reels · Fotografie" },
      { t: "Povedomie a dosah", d: "Kampane, ktoré značku dostanú k správnym ľuďom.", tag: "Meta Ads · Sociálne siete" },
    ],
    refsTitle: "Značky, ktorým pomáhame byť viditeľnejšie.",
    refs: ["namiesali-sme-zazitok-pre-schweppes-behind-the-tma-campaign"],
    extraRef: {
      to: "/sluzby/video-reklamy",
      card: { slug: "okmont-reels", client: "OKMONT", category: "Video reklamy a Reels", tag: "Reels pre výrobcu zimných záhrad", summary: "Reels pre výrobcu zimných záhrad s 333 293 zobrazeniami.", stat: "214 624", statLabel: "zasiahnutých ľudí", image: reels[0]?.cover ?? "" },
    },
    servicesTitle: "Služby pre silnú značku",
    services: [
      { slug: "branding", name: "Branding a kreatíva", desc: "Stratégia, logo a vizuálna identita." },
      { slug: "socialne-siete", name: "Sociálne siete a video", desc: "Obsah, video a Reels." },
      { slug: "meta-ads", name: "Meta Ads", desc: "Kampane na povedomie a dosah." },
      { slug: "weby-a-eshopy", name: "Weby a e-shopy", desc: "Web, ktorý reprezentuje značku." },
      { slug: "copywriting", name: "Copywriting", desc: "Slogany a texty s charakterom." },
    ],
    faqTitle: "Časté otázky o brandingu a budovaní značky",
    faq: [
      q("Branding alebo rebranding?", "Branding značku vytvára, rebranding ju mení alebo modernizuje."),
      q("Ako dlho trvá vytvorenie značky?", "Stratégia a vizuál zvyčajne niekoľko týždňov. Povedomie budujeme dlhodobo."),
      q("Ako meriate povedomie o značke?", "Sledujeme dosah, vyhľadávanie názvu značky, rast publika a priamu návštevnosť."),
      q("Robíte aj fotenie a video?", "Áno. Fotky aj videá pre web, sociálne siete a kampane."),
    ],
    closing: { title: "Dajte svojej značke silnejšiu pozíciu na trhu.", lead: closingLead },
  },
  "novy-web-alebo-eshop": {
    eyebrow: "Tvorba webových stránok a e-shopov",
    lines: ["Nový web,"],
    highlight: "ktorý zarába.",
    lead: "Weby a e-shopy, ktoré spájajú moderný dizajn, rýchlosť a marketing. Od návrhu po spustenie.",
    cta: "Bezplatný marketingový audit",
    intro: { title: "Web má byť investíciou. Nie len vizitkou.", lead: "Dizajn, vývoj, texty, SEO aj analytika v jednom tíme." },
    benefits: [
      { icon: LayoutTemplate, t: "Dizajn, ktorý predáva", d: "Návštevníka prirodzene dovedie k nákupu alebo dopytu." },
      { icon: Gauge, t: "Rýchly a pripravený na SEO", d: "Viditeľný v Googli aj v AI vyhľadávaní." },
      { icon: Sprout, t: "Rastie s vami", d: "Jednoduchá správa a priestor na ďalšie funkcie." },
    ],
    how: { title: "Od stratégie k hotovému webu.", lead: "Každé rozhodnutie robíme podľa vašich cieľov a zákazníkov." },
    steps: [
      { t: "Stratégia a štruktúra", d: "Ciele, obsah a funkcie webu.", tag: "Analýza · Informačná architektúra" },
      { t: "UX/UI dizajn", d: "Prehľadný návrh na mieru vašej značke.", tag: "UX/UI · Responzívny dizajn" },
      { t: "Vývoj a napojenia", d: "WordPress, WooCommerce alebo vývoj na mieru.", tag: "WordPress · WooCommerce · API" },
      { t: "Spustenie a rast", d: "SEO, meranie a ďalší rozvoj návštevnosti.", tag: "SEO · GA4 · Online marketing" },
    ],
    refsTitle: "Digitálne riešenia pre ambiciózne značky.",
    refs: ["webstranka-pre-najvacsiu-castingovu-firmu-na-trhu", "webova-platforma-s-integraciou-hr-systemu-pre-dtse"],
    servicesTitle: "Služby pre nový web",
    services: [
      { slug: "weby-a-eshopy", name: "Weby a e-shopy", desc: "Weby a e-shopy na mieru." },
      { slug: "branding", name: "Branding a kreatíva", desc: "Dizajn podľa vašej značky." },
      { slug: "copywriting", name: "Copywriting", desc: "Texty, ktoré predávajú." },
      { slug: "seo", name: "SEO a AI vyhľadávanie", desc: "Viditeľnosť v Googli aj v AI." },
      { slug: "analytika", name: "Analytika a meranie", desc: "Meranie prínosu webu." },
    ],
    faqTitle: "Časté otázky o tvorbe webových stránok a e-shopov",
    faq: [
      q("Koľko stojí web alebo e-shop?", "Podľa rozsahu a funkcií. Po konzultácii dostanete presnú ponuku."),
      q("Ako dlho trvá tvorba webu?", "Jednoduchý web niekoľko týždňov, e-shop alebo riešenie na mieru dlhšie."),
      q("Budem si web upravovať sám?", "Áno. Ukážeme vám, ako na to."),
      q("Robíte aj redizajn?", "Áno, so zachovaním pozícií v Googli a presmerovaním starých adries."),
    ],
    closing: { title: "Posuňte svoje podnikanie na novú digitálnu úroveň.", lead: closingLead },
  },
  "firma-s-ai": {
    eyebrow: "Umelá inteligencia a automatizácia firemných procesov",
    lines: ["Menej rutiny."],
    highlight: "Viac rastu.",
    lead: "AI a automatizácia, ktoré šetria čas vášho tímu a znižujú manuálnu prácu.",
    cta: "Bezplatný marketingový audit",
    intro: { title: "Technológie, ktoré pracujú za vás.", lead: "Nájdeme procesy, ktoré sa oplatí automatizovať, a nasadíme riešenia s merateľným prínosom." },
    benefits: [
      { icon: Clock, t: "Viac času pre tím", d: "Rutinné úlohy prevezme automatizácia." },
      { icon: Zap, t: "Rýchlejšie odpovede", d: "AI asistenti a CRM zrýchlia spracovanie dopytov." },
      { icon: ShieldCheck, t: "Bezpečné nasadenie", d: "Ochrana dát a kontrola výstupov od prvého dňa." },
    ],
    how: { title: "Od analýzy k automatizácii.", lead: "Začíname tam, kde AI ušetrí najviac času." },
    steps: [
      { t: "Nájdeme potenciál", d: "Procesy, ktoré stoja najviac času.", tag: "Procesná analýza · AI audit" },
      { t: "Overíme prínos", d: "Pilot ukáže úsporu ešte pred veľkou investíciou.", tag: "Pilotný projekt" },
      { t: "Nasadíme a prepojíme", d: "AI napojíme na CRM, web a vaše nástroje.", tag: "AI asistenti · API integrácie" },
      { t: "Zaškolíme tím", d: "Aby AI používali každý deň.", tag: "AI školenia" },
    ],
    refs: [],
    servicesTitle: "Služby pre firmu s AI",
    services: [
      { slug: "ai-riesenia", name: "AI a automatizácia", desc: "AI asistenti a automatizácia procesov." },
      { slug: "analytika", name: "Analytika a meranie", desc: "Automatické reporty a dáta." },
      { slug: "weby-a-eshopy", name: "Weby a e-shopy", desc: "AI na webe a napojenie na CRM." },
      { slug: "copywriting", name: "Copywriting", desc: "Obsah s AI a ľudskou kontrolou." },
    ],
    faqTitle: "Časté otázky o umelej inteligencii a automatizácii vo firme",
    faq: [
      q("Pre aké firmy je AI vhodná?", "Pre každú firmu s opakujúcimi sa úlohami. Veľkosť nerozhoduje."),
      q("Sú naše dáta v bezpečí?", "Pravidlá práce s dátami nastavíme ešte pred nasadením."),
      q("Nahradí AI zamestnancov?", "Nie. Prevezme rutinu, aby sa ľudia venovali dôležitejšej práci."),
      q("Kedy uvidím výsledky?", "Pri jednoduchých procesoch už o niekoľko týždňov."),
    ],
    closing: { title: "Využite potenciál umelej inteligencie naplno.", lead: closingLead },
  },
};

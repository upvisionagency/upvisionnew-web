import { clutchProfile } from "@/content/testimonials";
import type { Faq } from "@/content/faq";

/** Owner-written copy for the service area pages; wording must not be edited and no figures added. */
export type AreaPageContent = {
  seoTitle: string;
  seoDescription: string;
  title: string;
  lead: string;
  /** One client proof in the hero: `ref` is its case study, `href` an outside source. */
  proof: { v?: string; l: string; ref?: string; href?: string };
  /** Keyed by sub-service slug; each becomes the section its old address redirects to. */
  sections: Record<string, { text: string; links?: { label: string; to: "/sluzby/video-reklamy" | "/reklamy" }[] }>;
  proofs: { client: string; text?: string; ref?: string; href?: string; note?: string; figures?: { v: string; l: string }[] }[];
  steps: string[];
  faqTitle: string;
  faq: Faq[];
};

const faq = (q: string, a: string): Faq => ({ q, a: [a] });

export const areaPages: Record<string, AreaPageContent> = {
  seo: {
    seoTitle: "SEO a AI vyhľadávanie (GEO)",
    seoDescription: "SEO optimalizácia webu a príprava na odporúčania ChatGPT a Gemini. Technické a obsahové SEO, linkbuilding a lokálne SEO od online marketingovej agentúry UPVISION.",
    title: "SEO optimalizácia a AI vyhľadávanie",
    lead: "Zákazníci vás hľadajú na Googli aj v ChatGPT. Pripravíme web tak, aby ho vyhľadávače rozumeli, ľudia našli a AI asistenti odporúčali. Prvé miesto negarantujeme nikomu, ale ukážeme, čo vám brzdí pozície a čo s tým spravíme.",
    proof: { l: "Obsahová správa korporátneho webu pre Syngentu", ref: "obsahova-sprava-webu-pre-syngenta" },
    sections: {
      "seo-audit": { text: "Prejdeme technický stav webu, obsah, konkurenciu a kľúčové slová, ktoré vám môžu priniesť zákazníkov. Výsledkom je zoznam krokov zoradený podľa dopadu." },
      "technicke-seo": { text: "Rýchlosť, indexácia, štruktúra webu, presmerovania a štruktúrované dáta. Web, ktorému Google rozumie." },
      "obsahove-seo": { text: "Texty služieb, kategórií a článkov podľa toho, čo vaši zákazníci naozaj hľadajú, písané pre ľudí, nie pre roboty." },
      linkbuilding: { text: "Odkazy z relevantných slovenských a českých webov, ktoré posilnia dôveryhodnosť vašej domény." },
      "lokalne-seo": { text: "Profil firmy na Googli, recenzie a lokálne stránky, aby si vás ľudia z okolia našli ako prvých." },
      "ai-vyhladavanie": { text: "Jasný popis firmy, štruktúrované dáta a obsah, z ktorého ChatGPT, Gemini a Perplexity vedia citovať. Rovnaký prístup používame aj na vlastnom webe." },
    },
    proofs: [
      { client: "Syngenta", text: "Obsahová správa webu", ref: "obsahova-sprava-webu-pre-syngenta" },
      { client: "Komparz.tv", text: "Web pre platformu so 100 000+ registrovanými talentmi", ref: "webstranka-pre-najvacsiu-castingovu-firmu-na-trhu" },
      { client: "Proktovena", text: "Web pre chirurgické centrum", ref: "webova-stranka-pre-chirurgicke-centrum" },
    ],
    steps: ["Audit", "Plán kľúčových slov a obsahu", "Technické opravy a obsah", "Meranie pozícií a návštevnosti z vyhľadávania"],
    faqTitle: "Časté otázky o SEO",
    faq: [
      faq("Garantujete prvé miesto na Googli?", "Nie. Pozície závisia od konkurencie a Googlu. Garantujeme postup, ktorý vieme podložiť dátami, a pravidelný report."),
      faq("Za aký čas uvidím výsledky SEO?", "Prvé zmeny po technických opravách bývajú viditeľné do niekoľkých týždňov, obsah a odkazy pracujú dlhodobo. Odhad pre váš web povieme po audite."),
      faq("Čo je GEO?", "Optimalizácia pre generatívne AI vyhľadávače, teda aby vás ChatGPT či Gemini spomenuli pri otázkach z vášho odboru."),
    ],
  },
  "socialne-siete": {
    seoTitle: "Správa sociálnych sietí a video reklamy",
    seoDescription: "Správa sociálnych sietí, Reels a video reklamy, ktoré natočíme aj spustíme. Obsah, ktorý prináša dopyty, od online marketingovej agentúry UPVISION.",
    title: "Sociálne siete a video, ktoré prinášajú dopyty",
    lead: "Obsah plánujeme, natáčame, strihame aj spúšťame ako reklamu sami. Výsledky meriame v dopytoch a objednávkach, nie v lajkoch.",
    proof: { v: "160+", l: "dopytov mesačne pre SLNCO z Meta Ads", ref: "generovanie-leadov-pre-slnco-sk" },
    sections: {
      "sprava-socialnych-sieti": { text: "Obsahový plán, príspevky, komunita a reklama na Facebooku, Instagrame a LinkedIne." },
      "video-reklamy": { text: "Scenár, natáčanie, strih aj kampaň. Celkový dosah 12 videí: 1 136 834.", links: [{ label: "Video reklamy a Reels", to: "/sluzby/video-reklamy" }, { label: "Všetky video reklamy", to: "/reklamy" }] },
      "foto-a-video": { text: "Produktové a firemné fotky, videá a Reels vlastným tímom." },
      copywriting: { text: "Texty príspevkov, reklám a webu, ktoré vysvetlia a presvedčia." },
    },
    proofs: [
      { client: "SLNCO", ref: "generovanie-leadov-pre-slnco-sk", figures: [{ v: "160+", l: "dopytov mesačne" }] },
      { client: "ZIZA.sk", text: "Obsahový plán a lead formuláre v Meta Ads", ref: "lead-generation-kampane-pre-ziza-sk", figures: [{ v: "764", l: "dopytov za rok 2025" }] },
      { client: "OKMONT", ref: "online-reklama-na-socialnych-sietach", figures: [{ v: "150+", l: "kvalifikovaných leadov mesačne" }] },
      { client: "Syngenta", ref: "sprava-socials-pre-svetoveho-producenta-pripravkov-na-ochranu-rastlin", figures: [{ v: "6,5 mil.+", l: "impresií ročne" }] },
    ],
    steps: ["Audit profilov a reklám", "Obsahový plán a produkcia", "Spustenie reklám", "Report dopytov a predajov"],
    faqTitle: "Časté otázky o sociálnych sieťach a videu",
    faq: [
      faq("Natáčate aj priamo u nás vo firme?", "Áno, foto a video robí náš vlastný tím."),
      faq("Na ktorých sieťach pôsobíte?", "Facebook, Instagram a LinkedIn, video pripravujeme aj vo formáte Reels."),
      faq("Koľko príspevkov mesačne potrebujem?", "Záleží od cieľa a odvetvia. Frekvenciu navrhneme v obsahovom pláne po audite."),
    ],
  },
  branding: {
    seoTitle: "Branding, logo a reklamné kampane",
    seoDescription: "Stratégia značky, logo, vizuálna identita a kreatívne kampane. Branding, ktorý predáva, od online marketingovej agentúry UPVISION.",
    title: "Branding a kreatíva, ktorá predáva",
    lead: "Značka, ktorú si ľudia zapamätajú skôr, než budú nakupovať. Identitu a kampane navrhujeme tak, aby fungovali na webe, v reklame aj na obale.",
    proof: { l: "Súťažná kampaň na obale pre Schweppes", ref: "namiesali-sme-zazitok-pre-schweppes-behind-the-tma-campaign" },
    sections: {
      "strategia-znacky": { text: "Komu predávate, čím sa líšite a ako o sebe hovoríte." },
      "logo-a-identita": { text: "Logo, farby, písmo a pravidlá, ktoré držia značku pokope." },
      "graficky-dizajn": { text: "Vizuály pre web, sociálne siete, reklamu aj tlač." },
      "reklamne-kampane": { text: "Kreatívny nápad a kampaň vrátane spotrebiteľských súťaží na obale (TMA)." },
      "pos-a-tlacoviny": { text: "Materiály do predajne, letáky a firemné tlačoviny." },
    },
    proofs: [
      { client: "Solo Spirits", text: "Redizajn loga, web, SEO, sociálne siete a kampane", ref: "ecommerce-strategia-pre-solo-spirits" },
      { client: "Schweppes", text: "Súťažná kampaň TMA", ref: "namiesali-sme-zazitok-pre-schweppes-behind-the-tma-campaign" },
      { client: "Poctivá limonáda", text: "Letná súťažná kampaň", ref: "tma-campaign-pre-poctivu-limonadu" },
      { client: "Kancelaria-BA.sk", text: "Nová vizuálna identita a video obsah", ref: "socialne-siete-facebook-a-instagram-pre-kancelaria-ba-sk" },
    ],
    steps: ["Rozhovor a analýza", "Návrh stratégie a identity", "Dizajn a kampaň", "Nasadenie na web, reklamu a tlač"],
    faqTitle: "Časté otázky o brandingu",
    faq: [
      faq("Čo je kampaň TMA?", "Spotrebiteľská súťaž naviazaná na nákup produktu, napríklad kód na obale."),
      faq("Robíte aj redizajn existujúceho loga?", "Áno, napríklad pre Solo Spirits sme logo prepracovali a nasadili do webu aj kampaní."),
    ],
  },
  "ai-riesenia": {
    seoTitle: "AI riešenia a automatizácia pre firmy",
    seoDescription: "AI asistenti, automatizácia marketingu a AI školenia pre tímy. Zmapujeme procesy a nasadíme AI tam, kde ušetrí čas. Online marketingová a IT agentúra UPVISION.",
    title: "AI riešenia a automatizácia pre firmy",
    lead: "Marketing aj vývoj robí jeden tím, preto vieme AI nasadiť priamo do vašich procesov a systémov. Začíname analýzou, kde vám AI ušetrí najviac času.",
    proof: { l: "Vlastný nástroj na automatický preklad kampaní a grafík do maďarčiny pre agentúru Maslen", href: clutchProfile },
    sections: {
      "analyza-procesov": { text: "Zmapujeme, kde tím trávi čas opakovanou prácou a čo sa dá automatizovať." },
      "ai-asistenti": { text: "Asistenti pre zákazníkov aj interný tím, napojení na vaše dáta." },
      "automatizacia-marketingu": { text: "Prepojenie formulárov, CRM, e-mailov a reklám bez ručného prepisovania." },
      "ai-skolenia": { text: "Praktické školenia, po ktorých tím používa AI v bežnej práci." },
    },
    proofs: [
      { client: "Maslen", text: "Prekladový nástroj", href: clutchProfile, note: "Overená recenzia na Clutch" },
      { client: "Deutsche Telekom", text: "Prepojenie webu s HR systémom Datacruit cez API", ref: "webova-platforma-s-integraciou-hr-systemu-pre-dtse" },
      { client: "LUGERA", text: "Job portál napojený na HR systém", ref: "tvorba-webstranky-pre-lugera-chorvatsko-efektivny-job-portal" },
    ],
    steps: ["Analýza", "Návrh riešenia", "Nasadenie a prepojenie", "Školenie tímu"],
    faqTitle: "Časté otázky o AI a automatizácii",
    faq: [
      faq("Potrebujeme na AI vlastných programátorov?", "Nie. Návrh, vývoj aj prepojenie so systémami robí náš tím."),
      faq("Sú naše dáta v bezpečí?", "Riešenie navrhujeme tak, aby citlivé dáta neopustili vaše systémy bez vášho súhlasu."),
    ],
  },
  analytika: {
    seoTitle: "Analytika, GA4 a meranie konverzií",
    seoDescription: "Nastavenie GA4, server-side tracking a reporty v eurách, ktorým uverí aj vedenie. Meranie objednávok a dopytov od online marketingovej agentúry UPVISION.",
    title: "Analytika a meranie, ktorému uverí aj vedenie",
    lead: "Bez správneho merania sa reklama riadi odhadom. Nastavíme GA4 a reklamné účty tak, aby správne zapísali objednávky a dopyty, a pripravíme report v eurách.",
    proof: { v: "1,5 mil.+", l: "meraných udalostí ročne pre Komparz.tv", ref: "webstranka-pre-najvacsiu-castingovu-firmu-na-trhu" },
    sections: {
      ga4: { text: "Nastavenie GA4, Google Tag Manager a konverzií v Google Ads a Meta, vrátane režimu súhlasu." },
      "server-side-tracking": { text: "Spoľahlivejšie dáta aj pri blokovaní cookies, presnejšia optimalizácia kampaní." },
      reporting: { text: "Dashboard v Looker Studio s ROAS, PNO a tržbami na jednom mieste." },
    },
    proofs: [
      { client: "X-BIONIC", text: "Dashboard a kampane riadené podľa ROAS a PNO", ref: "ppc-reklamy-pre-x-bionic", figures: [{ v: "+440 %", l: "nákupov" }] },
      { client: "Annemarie Börlind", ref: "ppc-kampane-pre-eshop-s-prirodnou-kozmetikou", figures: [{ v: "1 166 %", l: "priemerný mesačný ROAS" }] },
      { client: "Komparz.tv", ref: "webstranka-pre-najvacsiu-castingovu-firmu-na-trhu", figures: [{ v: "1,5 mil.+", l: "meraných udalostí ročne" }] },
    ],
    steps: ["Audit merania", "Oprava a nastavenie", "Overenie dát", "Pravidelný report"],
    faqTitle: "Časté otázky o analytike a meraní",
    faq: [
      faq("Prečo sa čísla v GA4 a v reklamnom účte líšia?", "Každý nástroj počíta inak. V audite ukážeme rozdiely a nastavíme jeden zdroj pravdy pre rozhodovanie."),
      faq("Čo je server-side tracking?", "Meranie, pri ktorom dáta posiela váš server, nie len prehliadač, takže menej udalostí sa stratí."),
    ],
  },
};

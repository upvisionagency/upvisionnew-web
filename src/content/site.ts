import { Factory, ShoppingCart, Sparkles, Sun, Trees, UserPlus, type LucideIcon } from "lucide-react";
import { clutchReviews, type Testimonial } from "@/content/testimonials";

export const contact = {
  phone: "+421 918 995 516",
  phoneHref: "tel:+421918995516",
  email: "jan.majek@upvision.sk",
  office: ["upvision s.r.o.", "Hurbanova 40/2941", "905 01 Senica"],
  billing: ["upvision s.r.o.", "Šajdíkove Humence 844", "906 07 Šajdíkove Humence"],
  ico: "48067989",
  dic: "2120042111",
  icdph: "SK2120042111",
  mapsHref: "https://maps.google.com/?q=Hurbanova+40,+905+01+Senica",
  socials: [
    { name: "Instagram", href: "https://www.instagram.com/upvision.sk/" },
    { name: "Facebook", href: "https://www.facebook.com/upvision.sk.digital.Agency" },
    { name: "LinkedIn", href: "https://www.linkedin.com/company/upvision-sk/" },
  ],
};

export type ServiceItem = { slug: string; name: string; desc?: string; tags?: string; isNew?: boolean };
export type ServiceArea = { slug: string; name: string; short: string; proof: string; summary: string; items: ServiceItem[] };
export type ServiceGroup = { n: string; name: string; areas: ServiceArea[] };

export const serviceGroups: ServiceGroup[] = [
  {
    n: "01",
    name: "Získajte zákazníkov",
    areas: [
      {
        slug: "ppc-reklama",
        name: "PPC reklama",
        short: "Google Ads a Meta Ads riadené podľa marže a návratnosti, nie podľa klikov. Pripravujeme aj reklamu v ChatGPT, keď bude na Slovensku dostupná.",
        proof: "Priemerný mesačný ROAS 1 166 % pre Annemarie Börlind",
        summary: "Google Ads · Meta Ads · ChatGPT Ads",
        items: [
          { slug: "google-ads", name: "Google Ads", desc: "Vyhľadávanie, Shopping, Performance Max, YouTube" },
          { slug: "meta-ads", name: "Meta Ads", desc: "Facebook a Instagram: predaj aj lead generation" },
          { slug: "chatgpt-ads", name: "ChatGPT Ads", desc: "Reklama v odpovediach AI asistentov", isNew: true },
        ],
      },
      {
        slug: "seo",
        name: "SEO a AI vyhľadávanie",
        short: "Pozície na Googli aj odporúčania v ChatGPT a Gemini.",
        proof: "SEO a správa korporátneho webu pre Syngentu",
        summary: "SEO audit · Technické a obsahové SEO · Linkbuilding · GEO",
        items: [
          { slug: "seo-audit", name: "SEO audit a stratégia", desc: "Odhalíme, čo brzdí vaše pozície." },
          { slug: "technicke-seo", name: "Technické SEO", desc: "Rýchlosť, indexácia a zdravý web." },
          { slug: "obsahove-seo", name: "Obsahové SEO", desc: "Obsah podľa toho, čo zákazníci hľadajú." },
          { slug: "linkbuilding", name: "Linkbuilding", desc: "Relevantné odkazy pre silnejšie pozície." },
          { slug: "lokalne-seo", name: "Lokálne SEO", desc: "Buďte viditeľní vo svojom okolí." },
          { slug: "ai-vyhladavanie", name: "AI vyhľadávanie (GEO)", desc: "Pripravíme vás na odporúčania AI.", isNew: true },
        ],
      },
      {
        slug: "socialne-siete",
        name: "Sociálne siete a video",
        short: "Obsah, Reels a video reklamy, ktoré natočíme aj spustíme.",
        proof: "Celkový dosah 12 videí: 1 136 834",
        summary: "Správa sietí · Video reklamy a Reels · Foto a video · Copywriting",
        items: [
          { slug: "sprava-socialnych-sieti", name: "Správa sociálnych sietí", desc: "Pravidelný obsah a aktívna komunita." },
          { slug: "video-reklamy", name: "Video reklamy a Reels", desc: "Videá a Reels, ktoré zaujmú." },
          { slug: "foto-a-video", name: "Foto a video produkcia", desc: "Profesionálne zábery pre vašu značku." },
          { slug: "copywriting", name: "Copywriting", desc: "Texty, ktoré vysvetlia a presvedčia." },
        ],
      },
    ],
  },
  {
    n: "02",
    name: "Vybudujte základ",
    areas: [
      {
        slug: "weby-a-eshopy",
        name: "Weby a e-shopy",
        short: "Rýchle weby napojené na vaše systémy, pripravené na reklamu a meranie od prvého dňa.",
        proof: "53 295 reakcií kandidátov cez job portál LUGERA",
        summary: "Tvorba webov · E-shopy · UX/UI · Vstupné stránky · Integrácie a API",
        items: [
          { slug: "tvorba-webovych-stranok", name: "Tvorba webových stránok", desc: "Rýchly web pripravený na rast." },
          { slug: "eshopy", name: "E-shopy", desc: "Jednoduchý nákup od produktu po platbu." },
          { slug: "ux-ui-dizajn", name: "UX/UI dizajn", desc: "Prehľadný dizajn pre vašich zákazníkov." },
          { slug: "vstupne-stranky", name: "Vstupné stránky", desc: "Stránky, ktoré z návštevy spravia dopyt." },
          { slug: "integracie-a-api", name: "Integrácie a API", desc: "Prepojíme web s vašimi systémami." },
          { slug: "sprava-webu", name: "Správa a údržba webu", desc: "Aktualizácie, bezpečnosť a podpora." },
        ],
      },
      {
        slug: "branding",
        name: "Branding a kreatíva",
        short: "Značka, ktorú si ľudia zapamätajú skôr, než budú nakupovať.",
        proof: "Kampaň TMA pre Schweppes",
        summary: "Stratégia značky · Logo a identita · Grafický dizajn · Kampane",
        items: [
          { slug: "strategia-znacky", name: "Stratégia značky", desc: "Jasná pozícia a smer vašej značky." },
          { slug: "logo-a-identita", name: "Logo a vizuálna identita", desc: "Rozpoznateľná značka v každom detaile." },
          { slug: "graficky-dizajn", name: "Grafický dizajn", desc: "Vizuály pre web, reklamu aj tlač." },
          { slug: "reklamne-kampane", name: "Reklamné kampane", desc: "Kreatívny nápad pre správne publikum." },
          { slug: "pos-a-tlacoviny", name: "POS a tlačoviny", desc: "Vaša značka aj mimo obrazovky." },
        ],
      },
    ],
  },
  {
    n: "03",
    name: "Rastite efektívnejšie",
    areas: [
      {
        slug: "ai-riesenia",
        name: "AI a automatizácia",
        short: "AI asistenti, automatizácie a školenia, ktoré ušetria čas tímu.",
        proof: "Na bezplatnom audite ukážeme, kde AI ušetrí čas",
        summary: "Analýza procesov · AI asistenti · Automatizácia · AI školenia",
        items: [
          { slug: "analyza-procesov", name: "Analýza procesov", desc: "Nájdeme priestor na úsporu času." },
          { slug: "ai-asistenti", name: "AI asistenti a chatboty", desc: "AI podpora pre zákazníkov aj tím." },
          { slug: "automatizacia-marketingu", name: "Automatizácia marketingu", desc: "Menej ručnej práce, plynulejší marketing." },
          { slug: "ai-skolenia", name: "AI školenia pre tímy", desc: "Praktické AI zručnosti pre váš tím." },
        ],
      },
      {
        slug: "analytika",
        name: "Analytika a meranie",
        short: "GA4, server-side tracking a reporty, ktorým uverí aj vedenie.",
        proof: "1,5 mil.+ meraných udalostí ročne pre Komparz.tv",
        summary: "GA4 a konverzie · Server-side tracking · Reporting",
        items: [
          { slug: "ga4", name: "GA4 a meranie konverzií", desc: "Meranie návštev, dopytov a nákupov." },
          { slug: "server-side-tracking", name: "Server-side tracking", desc: "Spoľahlivejšie dáta pre vaše kampane." },
          { slug: "reporting", name: "Reporting a prehľady", desc: "Výsledky na jednom prehľadnom mieste." },
        ],
      },
    ],
  },
];

export const allAreas = serviceGroups.flatMap((g) => g.areas);
export function findService(slug: string) {
  for (const area of allAreas) {
    if (area.slug === slug) return { area, item: undefined };
    const item = area.items.find((i) => i.slug === slug);
    if (item) return { area, item };
  }
  return undefined;
}

/** Sub-services with a page of their own; every other sub-service is a section of its area page. */
export const subServicePages = new Set(["google-ads", "meta-ads", "video-reklamy"]);

/** Where a service slug leads: its own page, or its section on the area page. */
export function serviceLink(slug: string) {
  const found = findService(slug);
  if (!found?.item || subServicePages.has(slug)) return { to: "/sluzby/$slug" as const, params: { slug } };
  return { to: "/sluzby/$slug" as const, params: { slug: found.area.slug }, hash: slug };
}

export type Solution = { n: string; slug: string; want: string; short: string; lead: string; chain: string[]; stat: string; statLabel?: string; review?: Testimonial };
export const solutions: Solution[] = [
  { n: "01", slug: "viac-predajov-z-eshopu", want: "Chcem viac predajov z e-shopu", short: "Viac predajov z e-shopu", lead: "Produktové kampane riadime podľa marží a návratnosti a napojíme ich na rýchly e-shop, ktorý návštevu premení na nákup.", chain: ["Google Shopping", "Meta Ads", "Rýchly e-shop", "Objednávka"], stat: "1 166 %", statLabel: "priemerný mesačný ROAS pre Annemarie Börlind" },
  { n: "02", slug: "viac-dopytov", want: "Chcem viac dopytov od zákazníkov", short: "Viac dopytov od zákazníkov", lead: "Kampane na Googli a sociálnych sieťach privedú ľudí na vstupnú stránku, ktorá z návštevy spraví dopyt. Každý dopyt zmeriame.", chain: ["Google Ads", "Meta Ads", "Vstupná stránka", "Dopyt"], stat: "190+", statLabel: "dopytov mesačne pre Markízy" },
  { n: "03", slug: "prva-strana-na-googli", want: "Chcem byť na Googli na prvej strane", short: "Prvá strana na Googli", lead: "Spojíme SEO, obsah a Google Ads, aby vás zákazníci našli platene aj organicky, a pripravíme web aj na odporúčania AI asistentov.", chain: ["SEO audit", "Obsah", "Linkbuilding", "Top pozície"], stat: "SEO", statLabel: "a správa korporátneho webu pre Syngentu" },
  { n: "04", slug: "silna-znacka", want: "Chcem silnú a známu značku", short: "Silná a známa značka", lead: "Stratégia značky, identita a video kampane, vďaka ktorým si vás ľudia zapamätajú ešte predtým, než budú nakupovať.", chain: ["Stratégia", "Identita", "Video a Reels", "Povedomie"], stat: "1 136 834", statLabel: "celkový dosah 12 videí" },
  { n: "05", slug: "novy-web-alebo-eshop", want: "Chcem nový web alebo e-shop", short: "Nový web alebo e-shop", lead: "Navrhneme a postavíme rýchly web alebo e-shop napojený na vaše systémy, pripravený na reklamu, SEO aj meranie od prvého dňa.", chain: ["UX/UI", "Vývoj", "Integrácie", "Spustenie"], stat: "53 295", statLabel: "reakcií kandidátov cez job portál LUGERA" },
  { n: "06", slug: "firma-s-ai", want: "Chcem zefektívniť firmu s AI", short: "Firma s AI", lead: "Zmapujeme procesy, nasadíme AI asistentov a automatizácie a naučíme váš tím s nimi pracovať.", chain: ["Analýza procesov", "AI asistenti", "Automatizácia", "Úspora času"], stat: "AI", statLabel: "na bezplatnom audite ukážeme, kde AI ušetrí čas" },
  { n: "07", slug: "kompletny-marketing-na-kluc", want: "Chcem kompletný marketing na kľúč", short: "Kompletný marketing na kľúč", lead: "Prevezmeme stratégiu, výber kanálov, procesy medzi marketingom a obchodom, produkciu aj reklamy. Vy dostanete jeden report mesačne.", chain: ["Stratégia", "Kanály", "Procesy", "Produkcia a reklama"], stat: "1 dodávateľ", review: clutchReviews.range },
];

export type Industry = { n: string; name: string; long: string; desc: string; icon: LucideIcon };

export const industries: Industry[] = [
  { n: "01", name: "Fotovoltika", long: "Fotovoltika a solárne riešenia", desc: "Kampane cielené na ľudí, ktorí naozaj plánujú inštaláciu, a meranie, ktoré ukáže, čo prináša zákazky.", icon: Sun },
  { n: "02", name: "Zimné záhrady a pergoly", long: "Zimné záhrady, pergoly a tienenie", desc: "Kampane pripravíme vopred a rozpočet presúvame podľa sezóny, aby ste boli vidieť práve vtedy, keď ľudia vyberajú.", icon: Trees },
  { n: "03", name: "E-shopy", long: "E-shopy a online predaj", desc: "Produktové kampane riadime podľa marží a návratnosti a e-shop upravíme tak, aby lepšie predával.", icon: ShoppingCart },
  { n: "04", name: "Salóny a kliniky", long: "Salóny, kliniky a služby vo vašom meste", desc: "Lokálne kampane na Googli a Instagrame a profil, vďaka ktorému si vás ľudia z okolia vyberú.", icon: Sparkles },
  { n: "05", name: "Výrobné a B2B firmy", long: "Výrobné a B2B firmy", desc: "Oslovíme ľudí, ktorí o nákupe rozhodujú, a postupne v nich budujeme dôveru až po dopyt.", icon: Factory },
  { n: "06", name: "Nábor zamestnancov", long: "Veľké firmy a nábor zamestnancov", desc: "Kariérny web a náborové kampane na sociálnych sieťach, ktoré oslovia aj ľudí, čo prácu aktívne nehľadajú.", icon: UserPlus },
];

export const processSteps = [
  { title: "Pomenujeme ciele", text: "Prejdeme spolu vaše predstavy a ukážeme vám, aké možnosti máte." },
  { title: "Navrhneme riešenie", text: "Nezáväznú cenovú ponuku pripravíme až vtedy, keď ste presvedčení o navrhnutom riešení." },
  { title: "Naplánujeme detaily", text: "Zostavíme tím špecialistov, termíny a rozpočet." },
  { title: "Spustíme projekt", text: "Spustíme kampane, web či iné riešenie a sledujeme prvé výsledky." },
  { title: "Podporujeme vás", text: "Odovzdaním naša práca nekončí. Za kvalitu ručíme aj po spustení." },
];

export const team = [
  { name: "Ján Májek", role: "Zakladateľ a majiteľ, stratégia a obchod", file: "jan-majek-portrait.png" },
  { name: "Natália", role: "Výkonná riaditeľka", file: "1c090b31ad92bfae29644de1b862715b.webp" },
  { name: "Sophia", role: "Sociálne siete a redakcia", file: "82ec59e8549f6c9f3e7e42019ca94c46.webp" },
  { name: "Alenka", role: "Sociálne siete a reklamy", file: "1629eb0f523d7a608d216c0d213488a6.webp" },
  { name: "Michal", role: "Grafický dizajnér", file: "a105f457222a2f58de6106b7d41d36b0.webp" },
  { name: "Marek", role: "Foto a video", file: "53c388914a5784ea83cb341ed4738f83.webp" },
  { name: "Matúš", role: "Programátor", file: "5adf9396fb33862f68eff15f38ef0678.webp" },
  { name: "Martin", role: "Programátor", file: "86ede6435fa3c2de1e343ad53d64adc7.webp" },
];

/** Solution addresses used before a rename; the old address redirects permanently. */
export const formerSolutionSlugs: Record<string, string> = {
  "marketing-vyrieseny-cely": "kompletny-marketing-na-kluc",
};

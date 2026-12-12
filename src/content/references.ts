import { media, refMedia, videoMedia } from "@/lib/media";
import type { ArticleBlock } from "@/content/articles";

export type ReferenceStory = {
  stats: { v: string; l: string }[];
  body: ArticleBlock[];
  quote?: { text: string; name?: string; role?: string };
};

export type Reference = {
  slug: string;
  /** The case study's original headline, kept for search results. */
  title: string;
  n: string;
  client: string;
  category: string;
  filters: string[];
  tag: string;
  summary: string;
  stat?: string;
  statLabel?: string;
  image: string;
  logo?: string;
};

export const referenceFilters = ["Všetko", "PPC reklama", "E-shopy", "Získavanie dopytov", "Weby", "Sociálne siete", "Kampane"];

/** Slugs match the original upvision.sk case-study addresses, so existing links keep working; cases written after the import follow the same naming. */
const referenceDetails: Omit<Reference, "n">[] = [
  { slug: "generovanie-leadov-pre-slnco-sk", title: "Ako SLNCO.sk získava 160+ záujemcov o fotovoltiku každý mesiac", client: "SLNCO", category: "Získavanie dopytov", filters: ["PPC reklama", "Sociálne siete", "Získavanie dopytov"], tag: "Lead generation · Meta Ads", summary: "Prémiová fotovoltika si zaslúži prémiový marketing. Pre SLNCO sme vybudovali lead generation, ktorý hovorí jazykom regiónu. Doslova.", stat: "160+", statLabel: "leadov mesačne", image: refMedia("ref-slnco-wide-16x9.webp") },
  { slug: "ppc-reklamy-pre-x-bionic", title: "PPC reklamy pre X-BIONIC", client: "X-BIONIC", category: "PPC reklama", filters: ["PPC reklama", "E-shopy"], tag: "Meta Ads · Google Ads", summary: "PPC reklamy pre X-BIONIC riadime ako výkonnostný systém postavený na dátach, presnej segmentácii a dôslednom reporte. Meta Ads a Google Ads kampane optimalizujeme podľa ROAS, PNO a reálnej návratnosti investície.", stat: "440 %", statLabel: "nárast nákupov", image: media("reference_xbionic_wide.webp"), logo: media("717313afecd1179ce056b408e5dd0b40.png") },
  { slug: "ppc-kampane-pre-eshop-s-prirodnou-kozmetikou", title: "PPC kampane pre eshop s prírodnou kozmetikou", client: "Annemarie Börlind", category: "PPC pre e-shop", filters: ["PPC reklama", "Sociálne siete", "E-shopy"], tag: "Kampane pre e-shopy", summary: "E-shop s prírodnou kozmetikou s priemernou mesačnou návratnosťou reklamy 1 166 % a ročným rastom výnosov o 42 %.", stat: "+42 %", statLabel: "ročné výnosy", image: media("reference_borlind_finished.webp"), logo: media("9e44d4e2b688cd074ab8f79fa99703df.svg") },
  { slug: "webova-platforma-s-integraciou-hr-systemu-pre-dtse", title: "Webová platforma s integráciou HR systému pre DTSE", client: "Deutsche Telekom", category: "Web a integrácia", filters: ["Weby"], tag: "Kariérny web · API", summary: "Komplexné online riešenie prepája vizuálne príťažlivý web s HR CRM systémom Datacruit – od štruktúry a dizajnu cez WordPress až po API integráciu.", image: media("reference_telekom_wide.webp"), logo: media("d7fb948b12cd124fda019c1aafd61cd2.svg") },
  { slug: "namiesali-sme-zazitok-pre-schweppes-behind-the-tma-campaign", title: "Namiešali sme zážitok pre SCHWEPPES. Behind the TMA campaign.", client: "Schweppes", category: "Kampaň a web", filters: ["Kampane"], tag: "Súťažná kampaň", summary: "Sezónna TMA kampaň prepája nákup produktov Schweppes s letnou súťažou, hudobným zážitkom a gastro prevádzkami.", image: media("reference_schweppes_wide.webp"), logo: media("6dc94dbd924adba0d9ecf12697f09d68.png") },
  { slug: "webstranka-pre-najvacsiu-castingovu-firmu-na-trhu", title: "Webstránka pre najväčšiu castingovú firmu na trhu", client: "Komparz.tv", category: "Webstránka", filters: ["Weby"], tag: "Platforma", summary: "Najväčšia castingová platforma v Česko-slovenskom priestore prepája cez 100 000 registrovaných hercov, modelov a komparzistov.", stat: "100 000+", statLabel: "registrovaných talentov", image: media("b83ecb8c6da14d3578e4f481b951c593.webp") },
  { slug: "lead-generation-kampane-pre-ziza-sk", title: "Lead generation kampane pre ZIZA.sk", client: "ZIZA.sk", category: "Získavanie dopytov", filters: ["PPC reklama", "Sociálne siete", "Získavanie dopytov"], tag: "Obsah · Meta Ads", summary: "Ako systematický content a Meta Ads prinášajú stovky B2B leadov ročne.", image: media("96d66efa112fd362ba1bed2f2daacd68.webp") },
  { slug: "generovanie-leadov-pre-markizy-sk", title: "Generovanie leadov pre Markízy", client: "Markízy", category: "Získavanie dopytov", filters: ["PPC reklama", "Sociálne siete", "Získavanie dopytov"], tag: "Leady · Meta Ads · Google Ads", summary: "Ako systematický marketing vytvára stabilný zdroj nových dopytov?", stat: "190+", statLabel: "leadov mesačne", image: refMedia("ref-0f51fd3d99-wide.webp") },
  { slug: "ecommerce-strategia-pre-solo-spirits", title: "Ecommerce stratégia pre SOLO SPIRITS", client: "Solo Spirits", category: "E-commerce", filters: ["Sociálne siete", "Weby", "E-shopy"], tag: "E-commerce stratégia", summary: "Ecommerce vyžaduje jasnú stratégiu, silnú značku a prepojenie všetkých marketingových kanálov do jedného funkčného systému. Tento projekt sme zastrešili komplexne, od redizajnu loga a návrhu novej web stránky až po SEO obsah, správu sociálnych sietí, výkonnostné kampane a podporu eventov. Výsledkom je prepracovaný ecommerce ekosystém, ktorý systematicky zvyšuje predaj a dlhodobo buduje hodnotu značky.", image: refMedia("ref-a757b9c602-wide.webp") },
  { slug: "webova-stranka-pre-personalnu-agenturu-talent-solutions", title: "Webová stránka pre personálnu agentúru Talent Solutions", client: "Talent Solutions", category: "Webstránka", filters: ["Weby"], tag: "Web pre personálnu agentúru", summary: "Webová stránka pre personálnu agentúru Talent Solutions (bývalé Adecco) vznikla ako moderná platforma, ktorá spája prehľadný dizajn, automatizované HR procesy a intuitívne ovládanie pre uchádzačov aj náborové tímy.", image: refMedia("ref-0df09db63e-wide.webp") },
  { slug: "ppc-reklamy-pre-kozmeticky-salon", title: "PPC reklamy pre kozmetický salón", client: "Henima", category: "PPC reklama", filters: ["PPC reklama"], tag: "Meta Ads · Google Ads", summary: "Pre salón Henima sme nastavili PPC reklamy na Meta a Google tak, aby systematicky generovali online rezervácie a budovali silnú značku v beauty segmente.", image: refMedia("ref-e64087cab7-wide.webp") },
  { slug: "tma-campaign-pre-poctivu-limonadu", title: "TMA campaign pre Poctivú limonádu", client: "Poctivá limonáda", category: "Kampaň", filters: ["Kampane"], tag: "Súťažná kampaň", summary: "TMA campaign pre Poctivú limonádu spojila chuť leta s možnosťou vyhrať. Cieľom bolo priblížiť limonádu zákazníkom v správny čas a premeniť bežný nákup na príjemný letný moment.", image: refMedia("ref-4e5546ed99-wide.webp") },
  { slug: "vytvorenie-webovej-stranky", title: "Vytvorenie webovej stránky pre Windowglass", client: "Windowglass", category: "Webstránka", filters: ["Weby"], tag: "Prezentačný web", summary: "Vytvorenie webovej stránky pre Windowglass prepojilo vizuálnu čistotu skla s funkčným dizajnom a technickým riešením na mieru. Moderný prezentačný web s vlastným grafickým vizuálom, jazykovými mutáciami a správou obsahu cez WordPress.", image: refMedia("ref-b763f73711-wide.webp") },
  { slug: "tvorba-webstranky-pre-lugera-chorvatsko-efektivny-job-portal", title: "Tvorba webstránky pre LUGERA Chorvátsko – efektívny job portál", client: "LUGERA", category: "Webstránka", filters: ["Weby"], tag: "Job portál", summary: "Pre medzinárodnú personálnu agentúru LUGERA sme realizovali tvorbu webstránky, ktorá prepojila HR systém s moderným job portálom. Cieľom bolo automatizovať náborové procesy a uľahčiť uchádzačom cestu k novému zamestnaniu.", stat: "53 295", statLabel: "reakcií od kandidátov", image: refMedia("ref-7eb0e48d39-wide.webp") },
  { slug: "sprava-socials-pre-svetoveho-producenta-pripravkov-na-ochranu-rastlin", title: "Social media marketing pre svetového producenta prípravkov na ochranu rastlín", client: "Syngenta", category: "Sociálne siete", filters: ["PPC reklama", "Sociálne siete"], tag: "Social media marketing", summary: "Social media marketing pre popredného svetového producenta prípravkov na ochranu rastlín a osív. Syngenta potrebovala posilniť svoju online komunikáciu na českom a slovenskom trhu. Cieľom bolo zvýšiť povedomie o značke, zlepšiť interakciu so zákazníkmi a efektívne propagovať dôležité kampane prostredníctvom Facebook reklám a optimalizovaného obsahu.", stat: "6,5 mil.+", statLabel: "impresií ročne", image: refMedia("ref-c9ab6fbb03-wide.webp") },
  { slug: "digitalny-marketing-pre-realitnu-kancelariu-re-max-vista", title: "Digitálny marketing pre realitnú kanceláriu RE/MAX Vista", client: "RE/MAX Vista", category: "Sociálne siete", filters: ["PPC reklama", "Sociálne siete"], tag: "Sociálne siete · Meta Ads", summary: "Ako systematická správa sociálnych sietí a Meta Ads kampane podporujú predaj nehnuteľností", image: refMedia("ref-ea4d578d37-wide.webp") },
  { slug: "webova-stranka-pre-chirurgicke-centrum", title: "Webová stránka pre chirurgické centrum proktovena", client: "Proktovena", category: "Webstránka", filters: ["Weby"], tag: "Web s rezervačným systémom", summary: "Pre Proktovena by Dr.Ištok sme naprogramovali web podľa dodanej grafiky. Platforma je prehľadná, automatizovaná a intuitívna pre pacientov aj administrátorov.", image: refMedia("ref-20881d2519.webp") },
  { slug: "ppc-reklama-google-ads-pre-stylovy-akupiercing", title: "PPC reklama Google Ads pre štýlový Akupiercing", client: "Akupiercing", category: "PPC reklama", filters: ["PPC reklama", "Sociálne siete"], tag: "Google Ads", summary: "PPC reklama Google Ads priniesla vyššiu návštevnosť webu, lepšiu relevanciu používateľov a efektívnejšie konverzie.", image: refMedia("ref-e1108fbfaf.webp") },
  { slug: "webova-stranka-pre-advokatsku-kancelariu-devens", title: "Webová stránka pre advokátsku kanceláriu DEVENS", client: "DEVENS", category: "Webstránka", filters: ["Weby"], tag: "Web pre advokátsku kanceláriu", summary: "Webová stránka pre advokátsku kanceláriu DEVENS vznikla ako výsledok našej komplexnej práce. Od návrhu dizajnu vo Figme, cez front-end a back-end programovanie, až po implementáciu jazykovej mutácie.", image: refMedia("ref-562be1e596-wide.webp") },
  { slug: "adwords-reklama", title: "Adwords reklama pre výrobcu hliníkových systémov", client: "OKMONT", category: "PPC reklama", filters: ["PPC reklama", "Získavanie dopytov"], tag: "Google Ads", summary: "Spoločnosť OKMONT, výrobca zimných záhrad a hliníkových systémov, potrebovala získať nových zákazníkov prostredníctvom Google Ads. Hlavným cieľom bolo efektívne osloviť potenciálnych klientov vo fáze aktívneho vyhľadávania a zároveň ich udržať v kontakte s firmou cez remarketing a display reklamy.", stat: "30+", statLabel: "kontaktov mesačne", image: refMedia("ref-59d593ed8d-wide.webp") },
  { slug: "webova-stranka-pre-personalnu-agenturu-storadis-hr", title: "Webová stránka pre personálnu agentúru Štoradis.hr", client: "Štoradis.hr", category: "Webstránka", filters: ["Weby"], tag: "Web pre personálnu agentúru", summary: "Webová stránka pre personálnu agentúru Štoradis.hr prepája kandidátov s pracovnými príležitosťami efektívne a digitálne.", image: refMedia("ref-b601efddb8-wide.webp") },
  { slug: "online-reklama-na-socialnych-sietach", title: "Online reklama na sociálnych sieťach segment zasklenie", client: "OKMONT", category: "PPC reklama", filters: ["PPC reklama", "Sociálne siete", "Získavanie dopytov"], tag: "Reklama na sociálnych sieťach", summary: "Spoločnosť OKMONT, výrobca zimných záhrad a hliníkových systémov, potrebovala efektívne osloviť nových zákazníkov a generovať relevantné kontakty na potenciálnych klientov. Hlavným cieľom bolo nastaviť výkonnostné kampane na Facebooku a Instagrame, ktoré by stabilne prinášali kvalitné leady na mesačnej báze.", stat: "150+", statLabel: "kvalifikovaných leadov mesačne", image: refMedia("ref-305776622c-wide.webp") },
  { slug: "webova-stranka-pre-uctovnu-firmu-bps-group", title: "Webová stránka pre účtovnú firmu BPS Group", client: "BPS Group", category: "Webstránka", filters: ["Weby"], tag: "Web pre účtovnú firmu", summary: "Webová stránka pre účtovnú firmu znikla ako riešenie na mieru od dizajnu vo Figme cez front-end a back-end programovanie až po implementáciu jazykovej mutácie do angličtiny.", image: refMedia("ref-29b38f84b8-wide.webp") },
  { slug: "rezervacny-system-webova-stranka-pre-storange-sk", title: "Rezervačný systém webová stránka pre Storange.sk", client: "Storange", category: "Webstránka", filters: ["Weby"], tag: "Web a rezervačný systém", summary: "Rezervačný systém webová stránka pre Storange prináša digitálny komfort do sveta samoobslužného skladovania. Intuitívne ovládanie, automatizované procesy a prehľadná ponuka skladov", image: refMedia("ref-2318dbc29a-wide.webp") },
  { slug: "google-ads-pre-gepard-finance", title: "Google Ads pre Gepard Finance", client: "Gepard Finance", category: "PPC reklama", filters: ["PPC reklama"], tag: "Google Ads", summary: "Google Ads pre Gepard Finance sme premenili na výkonný nástroj rastu od prvého kliknutia, s nastavením účtu, prepojením analytiky a spustením cielenej kampane.", image: refMedia("ref-161e298f33-wide.webp") },
  { slug: "webova-stranka-pre-firmu-ok-mont", title: "Webová stránka pre firmu OKMONT", client: "OKMONT", category: "Webstránka", filters: ["Weby"], tag: "Prezentačný web", summary: "Webová stránka pre firmu OKMONT posilňuje online prítomnosť a zrozumiteľne komunikuje kľúčové služby v oblasti zasklenia a zimných záhrad. Moderný dizajn, prehľadné portfólio a praktické funkcie.", image: refMedia("ref-be50a30ca4-wide.webp") },
  { slug: "webova-aplikacia-epodpis-pre-finanzpartner", title: "Webová aplikácia ePodpis pre Finanzpartner", client: "Finanzpartner", category: "Webstránka", filters: ["Weby"], tag: "Webová aplikácia ePodpis", summary: "Webová aplikácia ePodpis pre Finanzpartner zjednodušuje a digitalizuje celý proces uzatvárania zmlúv vo finančnom sprostredkovaní.", image: refMedia("ref-4406858c99-wide.webp") },
  { slug: "prezentacny-web-pre-fintech-platformu-digfin", title: "Prezentačný web pre fintech platformu DigFin", client: "DigFin", category: "Webstránka", filters: ["Weby"], tag: "Web pre fintech platformu", summary: "Prezentačný web pre DigFin stavia značku na pevných digitálnych základoch. Vstupná brána do sveta inovácií v oblasti hypoték", image: refMedia("ref-3142c7f4d9-wide.webp") },
  { slug: "webova-stranka-segment-hotelierstvo", title: "Webová stránka segment hoteliérstvo", client: "Grand Castle", category: "Webstránka", filters: ["Weby"], tag: "Web pre hotel", summary: "Webová stránka segment hoteliérstvo pre Grandcastle, ktorá spája čaro histórie s komfortom moderného používateľa. Grandcastle získal nový digitálny priestor s elegantným dizajnom, napojením na rezervačný systém a prepojením s internými procesmi kaštieľa.", image: refMedia("ref-hotelcover-wide.webp") },
  { slug: "webova-stranka-fintech-startup-pre-hypoteka-z-mobilu", title: "Webová stránka fintech startup pre Hypotekazmobilu", client: "Hypotéka z mobilu", category: "Webstránka", filters: ["Weby"], tag: "Web pre fintech startup", summary: "Webová stránka fintech startup, ktorá mení pohľad na hypotéky. Digitálny zážitok, kde si výpočet, porovnanie aj prvý krok k vlastnému bývaniu vybavíte rýchlo, jednoducho a z mobilu.", image: refMedia("ref-b02d9321ab-wide.webp") },
  { slug: "inzertny-portal-web-pre-bridee-sk", title: "Inzertný portál web pre Bridee.sk", client: "Bridee.sk", category: "Webstránka", filters: ["Weby"], tag: "Inzertný portál", summary: "Inzertný portál web, ktorý spája nevesty a dodávateľov na jednom mieste. Bridee.sk ponúka plánovanie svadby, prehľadnú databázu služieb a intuitívne rozhranie v modernom dizajne.", image: refMedia("ref-913439f4d9-wide.webp") },
  { slug: "obsahova-sprava-webu-pre-syngenta", title: "Obsahová správa webu pre Syngenta", client: "Syngenta", category: "Webstránka", filters: ["Weby"], tag: "Obsahová správa webu", summary: "Obsahová správa webu pre Syngenta je dôkazom, že aj korporátne digitálne prostredie môže byť rýchle, aktuálne a plne funkčné.", image: refMedia("ref-6dafcf029d-wide.webp") },
  { slug: "instagram-reklama-a-sprava-social-media", title: "Instagram reklama a správa social media", client: "Akupiercing", category: "Sociálne siete", filters: ["Sociálne siete"], tag: "Instagram · správa sociálnych sietí", summary: "Budovanie silnej značky akupiercingu cez Instagram reklamu a efektívny social media marketing. Edukatívne príspevky, Reels, súťaže a cielené kampane, ktoré zvyšujú povedomie, angažovanosť a počet rezervácií.", image: refMedia("ref-e1108fbfaf.webp") },
  { slug: "sprava-socialnych-sieti-facebook-a-instagram", title: "Správa social media Facebook a Instagram", client: "S.R. – Weldingsteel", category: "Sociálne siete", filters: ["Sociálne siete"], tag: "Facebook a Instagram", summary: "Konzistentná správa sociálnych sietí a výkonnostné kampane posilnili online prítomnosť S.R. – WELDINGSTEEL! Premyslený obsah na Facebooku a Instagrame zvýšil povedomie o značke, zlepšil interakciu s publikom a pomohol efektívne osloviť nových zákazníkov aj kvalifikovaných odborníkov.", image: refMedia("ref-147dc46c3a-wide.webp") },
  { slug: "ppc-reklama-pre-chirurgicke-centrum", title: "PPC reklama pre chirurgické centrum Proktovena", client: "Proktovena", category: "PPC reklama", filters: ["PPC reklama"], tag: "PPC reklama", summary: "Medziročný nárast návštevnosti až o 45 %. Zistite, ako sa podarilo zvýšiť počet nových používateľov až o 50%.", stat: "+50 %", statLabel: "nových používateľov", image: refMedia("ref-501e5cc9ef-wide.webp") },
  { slug: "facebook-a-instagram-reklama-pre-ambulanciu", title: "Reklama na ambulanciu Proktovena.sk", client: "Proktovena", category: "PPC reklama", filters: ["PPC reklama"], tag: "Facebook a Instagram reklama", summary: "Reklama pre ambulanciu dosiahla vyše 1 200 000 impresií a priniesla výrazný nárast návštevnosti webu. Kampane zamerané na Facebook a Instagram oslovili nových ľudí a podporili záujem o obsah.", image: refMedia("ref-c1ba88c620-wide.webp") },
  { slug: "socialne-siete-facebook-a-instagram-pre-kancelaria-ba-sk", title: "Sociálne siete Facebook a Instagram pre kancelaria-ba.sk", client: "Kancelaria-BA.sk", category: "Sociálne siete", filters: ["Sociálne siete"], tag: "Facebook a Instagram", summary: "Sociálne siete Facebook a Instagram sme pre kancelaria-ba.sk rozbehli s novou vizuálnou identitou a autentickým video obsahom. Moderný štýl komunikácie zvýšil interakcie a podporil návštevnosť e-shopu aj kamennej prevádzky.", image: refMedia("ref-b603c94a38-wide.webp") },
  { slug: "sprava-social-media-pre-self-storage-sklady", title: "Správa sociálnych sietí pre self storage sklady", client: "Storange", category: "Sociálne siete", filters: ["Sociálne siete"], tag: "Správa sociálnych sietí", summary: "Správa sociálnych sietí pre Storange.sk, poskytovateľa samoobslužných self-storage skladov s nepretržitým prístupom 24/7, mala za cieľ posilniť digitálnu prítomnosť a efektívne osloviť nových zákazníkov. Zamerala sa na zvýšenie návštevnosti webu a podporu rezervácií skladových priestorov cez cielené reklamné kampane.", image: refMedia("ref-e541e33633-wide.webp") },
];

export const references: Reference[] = referenceDetails.map((reference, index) => ({ ...reference, n: String(index + 1).padStart(2, "0") }));

// Curated independently of catalog order, following the opening order of the client logo strip.
const homeReferenceSlugs = [
  "webova-platforma-s-integraciou-hr-systemu-pre-dtse",
  "webova-aplikacia-epodpis-pre-finanzpartner",
  "generovanie-leadov-pre-slnco-sk",
  "sprava-socials-pre-svetoveho-producenta-pripravkov-na-ochranu-rastlin",
  "namiesali-sme-zazitok-pre-schweppes-behind-the-tma-campaign",
];

export const homeReferences: Reference[] = homeReferenceSlugs.flatMap((slug) => {
  const reference = references.find((item) => item.slug === slug);
  return reference ? [reference] : [];
});

/** Addresses used before the original upvision.sk slugs were adopted. */
export const formerReferenceSlugs: Record<string, string> = {
  "x-bionic": "ppc-reklamy-pre-x-bionic",
  "annemarie-borlind": "ppc-kampane-pre-eshop-s-prirodnou-kozmetikou",
  "deutsche-telekom": "webova-platforma-s-integraciou-hr-systemu-pre-dtse",
  "schweppes": "namiesali-sme-zazitok-pre-schweppes-behind-the-tma-campaign",
  "komparz-tv": "webstranka-pre-najvacsiu-castingovu-firmu-na-trhu",
  "ziza": "lead-generation-kampane-pre-ziza-sk",
};

// Stories load one at a time, so the catalog stays light on pages that only list references.
const storyFiles = import.meta.glob<ReferenceStory>("./reference-stories/*.json", { import: "default" });

/** True when the case study has its own page at /referencia/<slug>. */
export function hasReferenceStory(slug: string): boolean {
  return `./reference-stories/${slug}.json` in storyFiles;
}

export async function loadReferenceStory(slug: string): Promise<ReferenceStory | undefined> {
  const story = await storyFiles[`./reference-stories/${slug}.json`]?.();
  if (!story) return undefined;
  return { ...story, body: story.body.map((block) => block.t === "image" && !block.src.includes("/") ? { ...block, src: refMedia(block.src) } : block) };
}

/** `src` is the ad itself; without it the card shows only its poster. */
export type Video = { client: string; reach: string; impressions: string; cover: string; src?: string };
const v = (client: string, reach: string, impressions: string, file: string, video: string): Video => {
  const src = videoMedia(video);
  return { client, reach, impressions, cover: media(file), ...(src ? { src } : {}) };
};
export const reels: Video[] = [
  v("OKMONT", "214 624", "333 293", "2197531189f6f451c9fff2c0542d15e3.jpg", "reklama-okmont-vyska"),
  v("Solo Spirits", "84 352", "42 142", "5d2ba8a2a154b2eb66518a507712aba2.jpg", "reklama-solo-spirits"),
  v("Proktovena", "112 689", "232 986", "612e9b984c8ea37b33d97aca81e5c152.jpg", "reklama-proktovena-1"),
  v("Akupiercing", "187 122", "409 873", "a1b7ae87b54e2b3135ef5b39cb99fffe.jpg", "reklama-akupiercing"),
  v("OKMONT Morava", "26 089", "44 484", "2818b143e6870fd5fcfb7fc27383b7fa.jpg", "reklama-okmont-morava"),
  v("Henima", "98 431", "254 012", "eccd6492f4efb31054061c6c251b9347.jpg", "reklama-henima"),
];
export const moreVideos: Video[] = [
  v("Annemarie Börlind", "102 400", "306 402", "8cf9cbf9338cd1ee9943236fd5756a34.jpg", "reklama-annemarie-borlind-makeup"),
  v("NS-PRO", "28 006", "66 464", "43f9c1c2bc82d847d2a115d565e10045.jpg", "reklama-ns-pro"),
  v("ZIZA", "51 879", "93 456", "0faad2027fe040bbfd035c44a45f6054.jpg", "reklama-ziza"),
  v("Annemarie Börlind", "89 761", "210 244", "24b77671a1327b236734cbce272867d3.jpg", "reklama-annemarie-borlind-telove-maslo"),
  v("Markízy", "46 161", "164 071", "5310822e2d4b77f1dac9897051025c65.jpg", "reklama-markizy"),
  v("Proktovena", "95 320", "265 209", "1b6d78f34d350861363ac27ac4ace1cf.jpg", "reklama-proktovena-2"),
];
export const homeVideos: Video[] = [reels[0], moreVideos[0], reels[3], moreVideos[2], reels[2]].filter((video): video is Video => video !== undefined);

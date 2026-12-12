import data from "./faq-data.json";

export type Faq = { q: string; a: string[] };
type Raw = { c: string; q: string; p: string[] };

export const faqTopics = [
  { k: "ppc", l: "PPC reklama" }, { k: "strat", l: "PPC stratégie" }, { k: "google", l: "Google reklama" },
  { k: "fb", l: "Facebook reklama" }, { k: "ig", l: "Reklama na Instagrame" }, { k: "lead", l: "Lead generation" },
  { k: "rm", l: "Remarketing" }, { k: "ga", l: "Webová analytika" },
];
export const faqAll = (data as Raw[]).map((r) => ({ topic: r.c, q: r.q, a: r.p }));

export const googleAdsFaq: Faq[] = [
  { q: "Aký rozpočet potrebujem na Google Ads?", a: ["Závisí od konkurencie a toho, koľko stojí kliknutie vo vašom odbore. Po úvodnej analýze vám odporučíme rozpočet, pri ktorom má reklama šancu sa vrátiť."] },
  { q: "Za ako dlho uvidím výsledky?", a: ["Prvé návštevy a dopyty prichádzajú hneď po spustení. Kampane sa ďalej zlepšujú s každým týždňom, ako pribúdajú dáta."] },
  { q: "Prevezmete aj existujúci účet?", a: ["Áno. Najprv urobíme audit, zachováme to, čo funguje, a postupne opravíme to, čo míňa peniaze zbytočne."] },
  { q: "Komu patrí reklamný účet?", a: ["Vám. Účet je vedený na vašu firmu a prístup k nemu máte kedykoľvek."] },
];
export const ppcFaq: Faq[] = [
  { q: "Koľko stojí správa PPC kampaní?", a: ["Cena závisí od počtu kanálov a rozsahu kampaní. Presnú ponuku dostanete po úvodnej konzultácii. Rozpočet na reklamu platíte priamo Googlu či Mete, my si účtujeme len správu."] },
  { q: "Aký rozpočet na reklamu potrebujem?", a: ["Odporúčaný rozpočet nastavíme podľa vašich cieľov, marží a konkurencie v obore. Začať sa dá aj s menším rozpočtom a postupne ho navyšovať tam, kde sa reklama vracia."] },
  { q: "Za ako dlho uvidím výsledky?", a: ["Prvé dáta a konverzie vidíte už v prvých dňoch po spustení. Plne vyladené kampane sú zvyčajne po niekoľkých mesiacoch, keď majú systémy dosť dát."] },
  { q: "Čo je ChatGPT Ads a oplatí sa mi?", a: ["Je to nový formát reklamy, ktorá sa zobrazuje ľuďom pri rozhovoroch s AI asistentom. Je vhodný najmä pre značky, ktoré chcú byť medzi prvými v novom kanáli, kde ešte nie je veľká konkurencia."] },
  { q: "Ako vyzerá reporting?", a: ["Pravidelne dostanete zrozumiteľný report: čo sme urobili, aké to malo výsledky v objednávkach a dopytoch a čo plánujeme ďalej."] },
];
export const eshopFaq: Faq[] = [
  { q: "Pre aké e-shopy je riešenie vhodné?", a: ["Pre e-shopy, ktoré už predávajú a chcú rásť rýchlejšie, aj pre tie, ktorým reklama zatiaľ nenesie dosť. Odporúčaný mesačný rozpočet na reklamu vám povieme po úvodnej konzultácii."] },
  { q: "Za ako dlho uvidím výsledky?", a: ["Prvé zmeny vidíte v priebehu niekoľkých týždňov. Kampane potrebujú dáta, plne vyladené sú zvyčajne po dvoch až troch mesiacoch."] },
  { q: "Budem vidieť, čo moje peniaze prinášajú?", a: ["Áno. Dostanete vlastný online prehľad s tržbami, návratnosťou reklamy a nákladmi pre každú kampaň."] },
  { q: "Musím mať e-shop na konkrétnej platforme?", a: ["Nie. Pracujeme s Shoptetom, WooCommerce, Shopify aj e-shopmi na mieru."] },
];
export const videoFaq: Faq[] = [
  { q: "Koľko stojí video reklama?", a: ["Cena závisí od počtu videí, spôsobu natáčania, strihu a titulkov a od rozpočtu na samotnú reklamu. Po krátkom stretnutí vám pripravíme ponuku na mieru."] },
  { q: "Aký formát videa funguje na Reels najlepšie?", a: ["Video na výšku v pomere 9 : 16, krátke a s titulkami, pretože veľa ľudí pozerá bez zvuku. Najdôležitejšie sú prvé sekundy, preto hlavnú myšlienku ukážeme hneď na začiatku."] },
  { q: "Kde video reklamy spúšťate?", a: ["Na Instagrame a Facebooku cez Meta Ads. Formát a dĺžku videa prispôsobíme každej platforme."] },
  { q: "Ako meriate výsledky video reklamy?", a: ["Sledujeme dosah, zobrazenia, dĺžku pozerania aj to, koľko ľudí po videu navštívi web alebo pošle dopyt. Najlepšie videá potom podporíme vyšším rozpočtom."] },
];

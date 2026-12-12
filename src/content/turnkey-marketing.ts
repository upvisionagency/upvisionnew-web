import { clutchReviews } from "@/content/testimonials";
import type { Faq } from "@/content/faq";

/** Owner-written copy for the flagship solution page; wording must not be edited. */
export const turnkey = {
  slug: "kompletny-marketing-na-kluc",
  seoTitle: "Kompletný marketing na kľúč pre majiteľov firiem",
  description: "Online marketingová agentúra UPVISION prevezme celý marketing vašej firmy: stratégiu, kanály, procesy, produkciu aj reklamy. Bezplatný audit, ozveme sa do 24 hodín.",
  title: "Kompletný marketing na kľúč",
  lead: "Prevezmeme celý marketing vašej firmy: stratégiu, výber kanálov, procesy medzi marketingom a obchodom, produkciu aj reklamy. Vy sledujete jedno číslo: koľko objednávok a dopytov marketing priniesol.",
  audience: {
    title: "Pre majiteľov a konateľov, ktorí nechcú riadiť päť dodávateľov",
    items: [
      "Nemáte marketingové oddelenie alebo marketing robí jeden človek popri inej práci.",
      "Platíte viacerým dodávateľom a za výsledok nezodpovedá nikto.",
      "Neviete, ktorá reklama zarába a ktorá len míňa.",
      "Chcete marketing riadiť podľa objednávok a dopytov, nie podľa klikov.",
    ],
  },
  /** `area` is the service area page the card links to, where one matches. */
  takeover: [
    { t: "Stratégia", d: "Komu predávate, s akým odkazom, aký rozpočet a aké ciele v objednávkach a dopytoch." },
    { t: "Kanály", d: "Google Ads, Meta Ads, SEO, sociálne siete aj video. Vyberieme tie, ktoré sa vám oplatia.", area: "ppc-reklama" },
    { t: "Procesy", d: "Kam padajú dopyty, ako rýchlo sa ozve obchod a ako sa výsledky dostanú do CRM." },
    { t: "Produkcia", d: "Foto, video, Reels, texty a grafiku robí náš vlastný tím.", area: "socialne-siete" },
    { t: "Reklamy a meranie", d: "Kampane, GA4 a report v eurách, ktorému rozumie aj vedenie.", area: "analytika" },
  ] as { t: string; d: string; area?: string }[],
  steps: [
    { title: "Bezplatný audit", text: "Prejdeme vaše reklamné účty, web, meranie aj to, čo sa deje s dopytmi." },
    { title: "Stratégia a plán", text: "Ciele v objednávkach a dopytoch, rozpočet, kanály a harmonogram. Opravíme meranie, aby čísla sedeli." },
    { title: "Spustenie", text: "Kampane, obsah a produkcia, úpravy webu a vstupných stránok." },
    { title: "Optimalizácia", text: "Rozpočet presúvame tam, kde zarába, a nastavíme pravidelný report." },
  ],
  monthly: [
    "Report v eurách: koľko objednávok a dopytov marketing priniesol a za akú cenu.",
    "Plán na ďalší mesiac s konkrétnymi krokmi.",
    "Jeden kontakt a priamu linku na zakladateľa Jána Májeka.",
    "Účty a dáta sú vaše od prvého dňa.",
  ],
  /** `ref` is the case study each card opens; figures come from that case. */
  proofs: [
    { client: "Annemarie Börlind", text: "PPC, sociálne siete a newsletter v jednom pláne", ref: "ppc-kampane-pre-eshop-s-prirodnou-kozmetikou", figures: [{ v: "21 500+", l: "objednávok" }, { v: "1 166 %", l: "priemerný mesačný ROAS" }, { v: "+42 %", l: "ročné výnosy" }] },
    { client: "Solo Spirits", text: "Logo, web, SEO, sociálne siete, kampane aj eventy od jedného tímu", ref: "ecommerce-strategia-pre-solo-spirits", figures: [] },
    { client: "SLNCO", text: "Meta Ads v troch regiónoch, na juhu po maďarsky", ref: "generovanie-leadov-pre-slnco-sk", figures: [{ v: "160+", l: "dopytov mesačne" }] },
  ] as { client: string; text: string; ref: string; figures: { v: string; l: string }[] }[],
  review: clutchReviews.range,
  faq: [
    { q: "Koľko to stojí?", a: ["Cenu navrhneme po audite podľa rozsahu práce a rozpočtu na reklamu. Ponuku pošleme až vtedy, keď je jasné, čo vám prinesie."] },
    { q: "Musím zrušiť súčasných dodávateľov?", a: ["Nie nevyhnutne. Na audite spolu určíme, čo prevezmeme my a čo ostane vo firme."] },
    { q: "Kedy uvidím výsledky?", a: ["Prvé čísla z kampaní uvidíte v reporte po prvom mesiaci. Ako rýchlo prídu objednávky a dopyty, závisí od odvetvia a rozpočtu. Otvorene to povieme už na audite."] },
  ] as Faq[],
  closing: { title: "Začnime bezplatným auditom", lead: "Prejdeme váš marketing od stratégie po poslednú reklamu a ukážeme, kde strácate peniaze a dopyty. Ozveme sa do 24 hodín." },
};

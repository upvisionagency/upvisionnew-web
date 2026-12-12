import { clutchReviews, type Testimonial } from "@/content/testimonials";

/** Owner-written pages for individual service slugs; every other slug keeps the generic template in routes/sluzby/$slug.tsx. */
export type ServicePageContent = {
  seoTitle: string;
  seoDescription: string;
  lines: string[];
  highlight: string;
  lead: string;
  cta: string;
  ctaNote: string;
  stats: { v: string; l: string }[];
  /** A case told in one paragraph, linked to its case study by slug. */
  practice?: { title: string; text: string; ref: string };
  quote?: Testimonial;
  closing: { title: string; cta: string };
};

export const servicePages: Record<string, ServicePageContent> = {
  "meta-ads": {
    seoTitle: "Reklama na Facebooku a Instagrame",
    seoDescription: "Reklama na Facebooku a Instagrame, ktorá prináša dopyty a predaje. 160+ dopytov mesačne pre SLNCO. Bezplatný audit Meta Ads.",
    lines: ["Reklama na Facebooku a Instagrame,"],
    highlight: "ktorá prináša dopyty",
    lead: "Reklamu na Facebooku a Instagrame staviame ako akvizičný systém: obsah, video, lead formuláre a remarketing pracujú spolu. Váš obchod dostane dopyty, s ktorými vie hneď pracovať.",
    cta: "Bezplatný audit Meta Ads",
    ctaNote: "Ozveme sa do 24 hodín.",
    stats: [
      { v: "160+", l: "kvalifikovaných dopytov mesačne (SLNCO)" },
      { v: "150", l: "dopytov mesačne (OKMONT)" },
      { v: "764", l: "B2B dopytov za rok 2025 (ZIZA)" },
    ],
    practice: {
      title: "Ako to vyzerá v praxi",
      text: "SLNCO, fotovoltika: Meta Ads účet sme rozdelili na tri regióny s vlastným rozpočtom a odkazom. Na juhu Slovenska komunikujeme po maďarsky. Výsledok: 160+ kvalifikovaných dopytov mesačne a 1 340+ od začiatku spolupráce.",
      ref: "generovanie-leadov-pre-slnco-sk",
    },
    closing: { title: "Chcete stabilný prísun dopytov zo sociálnych sietí?", cta: "Bezplatný marketingový audit" },
  },
  "weby-a-eshopy": {
    seoTitle: "Tvorba webových stránok a e-shopov",
    seoDescription: "Tvorba webových stránok a e-shopov napojených na vaše systémy. Weby pre Deutsche Telekom, LUGERA a Komparz.tv. Pripravené na reklamu a meranie.",
    lines: ["Weby a e-shopy,"],
    highlight: "ktoré z návštevy spravia objednávku",
    lead: "Tvorba webových stránok u nás nekončí spustením. Web navrhneme pre reklamu, SEO a meranie od prvého dňa a prepojíme ho s vaším CRM, HR alebo skladovým systémom.",
    cta: "Nezáväzný návrh webu",
    ctaNote: "Ozveme sa do 24 hodín.",
    stats: [
      { v: "53 295", l: "reakcií kandidátov cez job portál (LUGERA)" },
      { v: "100 000+", l: "registrovaných používateľov (Komparz.tv)" },
      { v: "API", l: "prepojenie s HR systémom (Deutsche Telekom)" },
    ],
    quote: clutchReviews.design,
    closing: { title: "Potrebujete web, ktorý predáva a nielen vyzerá?", cta: "Chcem návrh webu" },
  },
};

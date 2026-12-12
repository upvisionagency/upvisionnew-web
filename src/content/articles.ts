export const topics = ["Všetko", "Marketing", "Výkonnostná reklama", "Sociálne siete", "Web a IT", "AI", "Case studies"];

/** `html` carries the same text with bold, italics and links; it is produced by the importer and limited to those tags. */
export type ArticleBlock =
  | { t: "p"; text: string; html?: string }
  | { t: "h2" | "h3"; text: string }
  | { t: "ul" | "ol"; items: string[]; html?: string[] }
  | { t: "quote"; text: string }
  | { t: "image"; src: string; alt: string }
  | { t: "table"; head: string[]; rows: string[][] }
  | { t: "dl"; items: { term: string; text: string }[] };

/** What a card or teaser needs; the article text is loaded only on the article page. */
export type ArticleSummary = {
  slug: string;
  title: string;
  topics: string[];
  date: string;
  minutes: number;
  image: string;
  excerpt: string;
};

export type Article = ArticleSummary & { author: string; body: ArticleBlock[] };

export const ARTICLES_PER_PAGE = 12;
export const articleAuthor = "Alena Šimeková";

const months = ["januára", "februára", "marca", "apríla", "mája", "júna", "júla", "augusta", "septembra", "októbra", "novembra", "decembra"];

/** "2026-12-08T10:20:50Z" becomes "8. decembra 2026", in Slovak time so late-evening posts keep their day. */
export function formatArticleDate(iso: string): string {
  const parts = new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/Bratislava", year: "numeric", month: "numeric", day: "numeric" }).formatToParts(new Date(iso));
  const get = (type: string) => Number(parts.find((part) => part.type === type)?.value);
  return `${get("day")}. ${months[get("month") - 1]} ${get("year")}`;
}

/** Slovak plural: 1 článok, 2–4 články, otherwise článkov. */
export function articleCount(n: number): string {
  return `${n} ${n === 1 ? "článok" : n >= 2 && n <= 4 ? "články" : "článkov"}`;
}

/** Short addresses used before the original upvision.sk ones were restored. */
export const formerArticleSlugs: Record<string, string> = {
  "see-think-do-care": "see-think-do-care-strategia-ktora-premeni-navstevnikov-na-vernych-klientov",
  "reklama-v-chatgpt": "reklama-v-chatgpt-ako-funguje-kolko-stoji-a-ako-ju-merat",
  "facebook-profil-nastavenie": "facebook-profil-ako-ho-nastavit-a-vyuzivat-pre-podnikanie-efektivne",
  "co-je-reels": "co-je-to-reels-rychly-sposob-ako-zaujat-publikum-za-par-sekund",
  "pay-per-click-vysvetlene": "pay-per-click-vysvetlene-jednoducho-ziskajte-maximum-z-kazdeho-kliknutia",
  "sprava-webovych-stranok": "sprava-webovych-stranok-udrzujte-svoj-web-rychly-moderny-a-aktualny",
  "ai-nastroje": "ai-revolucia-najlepsie-ai-nastroje-ktore-menia-svet-prace-a-tvorby",
  "facebook-profil-viac-nez-vizitka": "vas-facebook-profil-moze-byt-viac-nez-vizitka-tu-je-navod",
  "linkbuilding": "linkbuilding-firma-ako-dokaze-vystrelit-vas-web-na-prvu-stranku-google",
  "branding-za-fasadou-loga": "za-fasadou-loga-ako-silny-branding-formuje-uspesnu-znacku",
  "preco-marketingova-agentura": "preco-spolupraca-s-online-marketingovou-agenturou-setri-cas-aj-peniaze-vasej-firmy",
  "sila-platenej-reklamy-na-socialnych-sietach": "chcete-viac-zakaznikov-toto-je-sila-platenej-reklamy-na-socialnych-sietach",
};

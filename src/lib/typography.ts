/**
 * Typesetting rule applied to every rendered text: a preposition never ends a
 * line, regardless of its length. One-letter conjunctions remain covered too.
 * The space after the word becomes non-breaking, moving both words together.
 */
export type TypesettingLanguage = "SK" | "CZ" | "EN" | "UA";

/** Multi-letter prepositions; the expression below also covers every one-letter word. */
const PREPOSITIONS: Record<TypesettingLanguage, string[]> = {
  SK: [
    "bez", "cez", "do", "ku", "kvôli", "medzi", "mimo", "na", "nad", "namiesto", "napriek", "naprieč",
    "okolo", "okrem", "oproti", "od", "po", "pod", "podľa", "pomocou", "popri", "pozdĺž", "počas",
    "pred", "pre", "pri", "prostredníctvom", "proti", "skrz", "so", "spod", "spomedzi", "spoza", "vedľa",
    "vo", "vrátane", "vďaka", "za", "zo", "znad",
  ],
  CZ: [
    "bez", "beze", "během", "díky", "dle", "do", "ke", "krom", "kromě", "kolem", "kvůli", "mezi", "mimo",
    "místo", "na", "nad", "nade", "namísto", "naproti", "napříč", "okolo", "oproti", "od", "ode", "po",
    "pod", "pode", "podél", "podle", "pomocí", "prostřednictvím", "pro", "proti", "před", "přede", "přes",
    "přese", "při", "se", "skrz", "skrze", "spod", "vedle", "ve", "včetně", "vůči", "vyjma", "vzhledem",
    "za", "ze", "zeza", "znad", "zpod", "zpoza", "zza",
  ],
  EN: [
    "aboard", "about", "above", "across", "after", "against", "along", "amid", "among", "around", "as", "at",
    "before", "behind", "below", "beneath", "beside", "besides", "between", "beyond", "by", "concerning",
    "considering", "despite", "down", "during", "except", "excepting", "excluding", "following", "for", "from",
    "in", "including", "inside", "into", "like", "minus", "near", "of", "off", "on", "onto", "opposite",
    "outside", "over", "past", "per", "plus", "regarding", "round", "since", "through", "throughout", "till",
    "to", "toward", "towards", "under", "underneath", "unlike", "until", "up", "upon", "versus", "via", "with",
    "within", "without",
  ],
  UA: [
    "без", "біля", "вздовж", "від", "всередині", "всупереч", "для", "до", "завдяки", "замість", "заради", "зі",
    "із", "за", "коло", "крім", "між", "на", "навколо", "навпроти", "над", "об", "окрім", "перед", "по",
    "поблизу", "поза", "поміж", "попри", "при", "про", "проти", "протягом", "після", "серед", "через", "шляхом",
  ],
};

const patterns = new Map<TypesettingLanguage, RegExp>();
function wordPattern(language: TypesettingLanguage): RegExp {
  const cached = patterns.get(language);
  if (cached) return cached;
  const words = [...PREPOSITIONS[language]].sort((a, b) => b.length - a.length);
  // The repeated pass handles chains such as "do v meste", including spaces
  // already made non-breaking by the previous pass.
  const pattern = new RegExp(`(^|[^\\p{L}\\p{N}])(${words.join("|")}|\\p{L}) `, "giu");
  patterns.set(language, pattern);
  return pattern;
}

export function bindShortWords(text: string, language: TypesettingLanguage = "SK"): string {
  // Keep e-shop and its inflected forms together at the hyphen too.
  let out = text.replace(/\be-(?=shop\p{L}*\b)/giu, (prefix) => `${prefix.slice(0, -1)}‑`);
  if (!out.includes(" ")) return out;
  // Thousands groups such as "1 136 834" stay on one line.
  out = out.replace(/(\d) (?=\d{3}(?!\d))/g, "$1 ");
  const pattern = wordPattern(language);
  for (let previous = ""; previous !== out; ) {
    previous = out;
    out = out.replace(pattern, "$1$2 ");
  }
  return out;
}

/** The same rule for an HTML fragment: only text between tags changes, never markup or attributes. */
export function bindShortWordsInHtml(html: string, language: TypesettingLanguage = "SK"): string {
  return html.replace(/(^|>)([^<]+)/g, (_, open: string, text: string) => open + bindShortWords(text, language));
}

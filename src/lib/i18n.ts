import { useSyncExternalStore } from "react";
import { bindShortWords } from "./typography";

/**
 * Site-wide language switch. Slovak is the source copy; other languages are
 * applied by translating rendered text through per-language dictionaries
 * (src/content/i18n/*.json, keyed by the Slovak text), loaded on demand.
 */
export type Lang = "SK" | "CZ" | "EN" | "UA";
const KEY = "upvision-lang";
const htmlLang: Record<Lang, string> = { SK: "sk", CZ: "cs", EN: "en", UA: "uk" };
const loaders: Record<Exclude<Lang, "SK">, () => Promise<{ default: Record<string, string> }>> = {
  CZ: () => import("@/content/i18n/cs.json"),
  EN: () => import("@/content/i18n/en.json"),
  UA: () => import("@/content/i18n/uk.json"),
};
const listeners = new Set<() => void>();
let current: Lang = "SK";
let started = false;

export function getLang(): Lang { return current; }
export function setLang(lang: Lang) {
  current = lang;
  try { localStorage.setItem(KEY, lang); } catch { /* storage blocked */ }
  listeners.forEach((l) => l());
  void apply();
}
export function useLang(): Lang {
  return useSyncExternalStore((cb) => { listeners.add(cb); return () => listeners.delete(cb); }, getLang, () => "SK");
}

// ---- DOM translation (browser only) ----
const ATTRS = ["alt", "aria-label", "placeholder", "title"] as const;
const textSource = new WeakMap<Text, { src: string; out: string }>();
const attrSource = new WeakMap<Element, Record<string, { src: string; out: string }>>();
let dict: Record<string, string> = {};
let titleSource = "";
let observer: MutationObserver | null = null;

function tr(raw: string): string {
  const t = raw.trim();
  if (!t) return raw;
  // Rendered text carries non-breaking spaces and e-shop hyphens; keys use plain characters.
  const hit = dict[t] ?? dict[t.replace(/ /g, " ").replace(/‑/g, "-")];
  return hit ? raw.replace(t, hit) : raw;
}
function doText(n: Text) {
  const known = textSource.get(n);
  const src = known && n.nodeValue === known.out ? known.src : n.nodeValue ?? "";
  // Slovak arrives typeset from rendering; translations use their own preposition list here.
  const tag = n.parentElement?.tagName;
  const out = current === "SK" ? src : tag === "TEXTAREA" || tag === "TITLE" ? tr(src) : bindShortWords(tr(src), current);
  textSource.set(n, { src, out });
  if (n.nodeValue !== out) n.nodeValue = out;
}
function doEl(el: Element) {
  const rec = attrSource.get(el) ?? {};
  for (const a of ATTRS) {
    const v = el.getAttribute(a);
    if (v == null) continue;
    const src = rec[a] && v === rec[a].out ? rec[a].src : v;
    const out = current === "SK" ? src : tr(src);
    rec[a] = { src, out };
    if (v !== out) el.setAttribute(a, out);
  }
  attrSource.set(el, rec);
}
function walk(root: Node) {
  if (root.nodeType === 3) return doText(root as Text);
  if (root.nodeType !== 1) return;
  const el = root as Element;
  if (el.tagName === "SCRIPT" || el.tagName === "STYLE") return;
  doEl(el);
  const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT);
  let n: Node | null;
  while ((n = w.nextNode())) {
    if (n.nodeType === 3) { const p = n.parentElement?.tagName; if (p !== "SCRIPT" && p !== "STYLE") doText(n as Text); }
    else doEl(n as Element);
  }
}
let titleOut = "";
function doTitle() {
  if (document.title !== titleOut) titleSource = document.title;
  titleOut = current === "SK" ? titleSource : tr(titleSource);
  if (document.title !== titleOut) document.title = titleOut;
}

async function apply() {
  if (typeof document === "undefined") return;
  const lang = current;
  dict = lang === "SK" ? {} : (await loaders[lang]()).default;
  if (lang !== current) return;
  document.documentElement.lang = htmlLang[lang];
  observer?.disconnect();
  walk(document.body);
  doTitle();
  observer = new MutationObserver((muts) => {
    observer?.disconnect();
    for (const m of muts) {
      if (m.type === "characterData") doText(m.target as Text);
      else if (m.type === "attributes") doEl(m.target as Element);
      else m.addedNodes.forEach(walk);
    }
    doTitle();
    observe();
  });
  const observe = () => {
    observer?.observe(document.body, { subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: [...ATTRS] });
    const head = document.querySelector("title");
    if (head) observer?.observe(head, { childList: true, characterData: true, subtree: true });
  };
  observe();
}

/** Call once on the client after hydration. */
export function startI18n() {
  if (started || typeof window === "undefined") return;
  started = true;
  let saved: string | null = null;
  try { saved = localStorage.getItem(KEY); } catch { /* storage blocked */ }
  if (saved === "RU") setLang("UA");
  else if (saved === "CZ" || saved === "EN" || saved === "UA") setLang(saved);
}

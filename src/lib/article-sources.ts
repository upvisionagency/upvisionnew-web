import type { ArticleBlock } from "@/content/articles";

export type ArticleSource = { url: string; site: string; note?: string };

const heading = /^zdroje:?$/i;
const link = /https?:\/\/\S+/;

/** Separates the trailing "Zdroje" list of an imported article from its text, so sources can be shown as their own block. */
export function splitSources(blocks: ArticleBlock[]): { body: ArticleBlock[]; sources: ArticleSource[] } {
  const start = blocks.findIndex((block) => block.t === "p" && heading.test(block.text.trim()));
  if (start < 0) return { body: blocks, sources: [] };
  const sources: ArticleSource[] = [];
  for (const block of blocks.slice(start + 1)) {
    const url = block.t === "p" ? link.exec(block.text)?.[0].replace(/[.,;)]+$/, "") : undefined;
    // Anything after the heading that is not a link is still article text: leave the article untouched.
    if (block.t !== "p" || !url) return { body: blocks, sources: [] };
    const note = block.text.replace(link, "").trim();
    let site = url;
    try { site = new URL(url).hostname.replace(/^www\./, ""); } catch { /* keep the raw address */ }
    sources.push({ url, site, ...(note ? { note } : {}) });
  }
  return sources.length ? { body: blocks.slice(0, start), sources } : { body: blocks, sources: [] };
}

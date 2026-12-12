import { allAreas, contact, solutions } from "@/content/site";
import { areaPages } from "@/content/service-area-pages";
import { servicePages } from "@/content/service-pages";
import { hasReferenceStory, references } from "@/content/references";
import { turnkey } from "@/content/turnkey-marketing";
import { COMPANY_DESCRIPTION, SITE_URL, canonicalUrl } from "@/lib/seo";

export type IndexedPage = { path: string; title: string; note?: string; priority: number; changefreq: "daily" | "weekly" | "monthly" | "yearly"; lastmod?: string };

/** Pages with their own content (redirects and noindex pages are left out). */
export function staticPages(): IndexedPage[] {
  // Area pages first, in menu order, each followed by its sub-services that have their own page.
  const dedicated = new Set(["ppc-reklama", "google-ads", "video-reklamy"]);
  const hasPage = (slug: string) => dedicated.has(slug) || Boolean(areaPages[slug] ?? servicePages[slug]);
  const services = new Map<string, string>();
  for (const area of allAreas) {
    if (hasPage(area.slug)) services.set(area.slug, area.name);
    for (const item of area.items) if (hasPage(item.slug)) services.set(item.slug, item.name);
  }
  return [
    { path: "/", title: "Online marketingová agentúra UPVISION", priority: 1, changefreq: "weekly" },
    { path: "/sluzby", title: "Služby", priority: 0.9, changefreq: "monthly" },
    ...[...services].map(([slug, name]) => ({ path: `/sluzby/${slug}`, title: name, priority: 0.8, changefreq: "monthly" as const })),
    { path: "/riesenia", title: "Riešenia", priority: 0.9, changefreq: "monthly" },
    { path: `/riesenia/${turnkey.slug}`, title: "Kompletný marketing na kľúč", priority: 0.9, changefreq: "monthly" },
    ...solutions.map((s) => ({ path: `/riesenia/${s.slug}`, title: s.short, note: s.lead, priority: 0.8, changefreq: "monthly" as const })),
    { path: "/referencie", title: "Referencie", priority: 0.8, changefreq: "monthly" },
    ...references.filter((r) => hasReferenceStory(r.slug)).map((r) => ({ path: `/referencia/${r.slug}`, title: r.title, note: r.summary, priority: 0.6, changefreq: "yearly" as const })),
    { path: "/reklamy", title: "Ukážky reklám", priority: 0.6, changefreq: "monthly" },
    { path: "/pre-marketingovych-riaditelov", title: "Pre marketingových riaditeľov", priority: 0.7, changefreq: "monthly" },
    { path: "/tipy", title: "Tipy a články", priority: 0.7, changefreq: "weekly" },
    { path: "/tipy/caste-otazky", title: "Časté otázky o online marketingu", priority: 0.6, changefreq: "monthly" },
    { path: "/o-nas", title: "O nás", priority: 0.7, changefreq: "monthly" },
    { path: "/kontakt", title: "Kontakt", priority: 0.8, changefreq: "yearly" },
    { path: "/informacna-povinnost-gdpr", title: "Zásady ochrany osobných údajov", priority: 0.2, changefreq: "yearly" },
    { path: "/cookies", title: "Cookies", priority: 0.2, changefreq: "yearly" },
  ];
}

const escapeXml = (value: string) => value.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

export function sitemapXml(pages: IndexedPage[]): string {
  const seen = new Set<string>();
  const urls = pages.filter((page) => !seen.has(page.path) && seen.add(page.path)).map((page) => [
    "  <url>",
    `    <loc>${escapeXml(canonicalUrl(page.path))}</loc>`,
    page.lastmod ? `    <lastmod>${page.lastmod}</lastmod>` : "",
    `    <changefreq>${page.changefreq}</changefreq>`,
    `    <priority>${page.priority.toFixed(1)}</priority>`,
    "  </url>",
  ].filter(Boolean).join("\n"));
  return `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.join("\n")}\n</urlset>\n`;
}

/** /llms.txt (llmstxt.org): a short Markdown map of the site for AI assistants. */
export function llmsTxt(pages: IndexedPage[], articles: IndexedPage[], full = false): string {
  const link = (page: IndexedPage) => `- [${page.title}](${canonicalUrl(page.path)})${page.note ? `: ${page.note}` : ""}`;
  const pick = (prefix: string) => pages.filter((page) => page.path.startsWith(prefix));
  const sections: [string, IndexedPage[]][] = [
    ["Služby", pick("/sluzby/")],
    ["Riešenia", pick("/riesenia/")],
    ["Referencie", full ? pick("/referencia/") : pick("/referencia/").slice(0, 12)],
    ["Články", full ? articles : articles.slice(0, 20)],
    ["O firme a kontakt", pages.filter((page) => ["/o-nas", "/kontakt", "/pre-marketingovych-riaditelov", "/tipy/caste-otazky", "/reklamy"].includes(page.path))],
  ];
  return [
    "# UPVISION – online marketingová agentúra",
    "",
    `> ${COMPANY_DESCRIPTION}`,
    "",
    `Kontakt: ${contact.phone} · ${contact.email} · ${contact.office.join(", ")} · IČO ${contact.ico}`,
    "",
    `Web: ${SITE_URL}/ · Hlavná ponuka: Kompletný marketing na kľúč (${canonicalUrl(`/riesenia/${turnkey.slug}`)}) · Bezplatný marketingový audit: ${canonicalUrl("/kontakt")}`,
    "",
    ...sections.flatMap(([title, items]) => (items.length ? [`## ${title}`, "", ...items.map(link), ""] : [])),
    full ? "" : `Úplný zoznam: ${SITE_URL}/llms-full.txt`,
    "",
  ].join("\n");
}

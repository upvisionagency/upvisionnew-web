import { contact } from "@/content/site";
import { imageUrl } from "@/lib/image";

/** Production domain for canonical URLs, og:url and the sitemap (brief: SITE_URL). */
export const SITE_URL = (import.meta.env["VITE_SITE_URL"] || "https://www.upvision.sk").replace(/\/+$/, "");
export const SITE_NAME = "UPVISION";
/** Jan's canonical company description (GEO): keep it word for word wherever the company is described. */
export const COMPANY_DESCRIPTION =
  "UPVISION je online marketingová a IT agentúra z Bratislavy a Senice, ktorá funguje od roku 2015. Firmám na Slovensku, v Česku a Chorvátsku spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e‑shopy, robíme SEO a nasadzujeme AI riešenia. Marketing aj vývoj robí jeden tím, takže reklama, web a dáta fungujú ako jeden systém.";
/** Default share image, 1200×630 (public/og-image.jpg). */
export const DEFAULT_OG_IMAGE = { url: `${SITE_URL}/og-image.jpg`, width: 1200, height: 630, alt: "UPVISION – online marketingová agentúra" };
export const INDEX_ROBOTS = "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1";

/** Absolute self URL: SITE_URL + path, no query or hash, no trailing slash except the home page. */
export function canonicalUrl(pathname: string): string {
  const path = pathname.split(/[?#]/)[0]?.replace(/\/+$/, "") ?? "";
  return `${SITE_URL}${path || "/"}`;
}

/** An image fit for og:image: absolute, and resized on Vercel. */
export function shareImage(url: string | undefined): string | undefined {
  if (!url) return undefined;
  if (/^https?:\/\//.test(url)) return url;
  return `${SITE_URL}${imageUrl(url, 1280)}`;
}

type SeoOptions = {
  image?: string;
  type?: "website" | "article";
  publishedTime?: string;
  modifiedTime?: string;
  author?: string;
  noindex?: boolean;
  /** Extra JSON-LD objects for this page (Article, BreadcrumbList, FAQPage, ...). */
  schema?: unknown[];
};

type MetaTag = Record<string, string>;

/** A JSON-LD <script> for a route's head().scripts. */
export function jsonLd(data: unknown) {
  return { type: "application/ld+json", children: JSON.stringify(data).replace(/</g, "\\u003c") };
}

export function seo(title: string, description: string, options: SeoOptions = {}) {
  const full = `${title} | UPVISION`;
  const meta: MetaTag[] = [
    { title: full },
    { name: "description", content: description },
    { property: "og:title", content: full },
    { property: "og:description", content: description },
    { property: "og:type", content: options.type ?? "website" },
    { name: "twitter:card", content: "summary_large_image" },
    { name: "twitter:title", content: full },
    { name: "twitter:description", content: description },
  ];
  const image = shareImage(options.image);
  if (image) {
    meta.push({ property: "og:image", content: image }, { property: "og:image:alt", content: title }, { name: "twitter:image", content: image });
  }
  if (options.publishedTime) meta.push({ property: "article:published_time", content: options.publishedTime });
  if (options.modifiedTime) meta.push({ property: "article:modified_time", content: options.modifiedTime });
  if (options.author) meta.push({ property: "article:author", content: options.author }, { name: "author", content: options.author });
  if (options.noindex) meta.push({ name: "robots", content: "noindex, follow" });
  return { meta, scripts: (options.schema ?? []).map(jsonLd) };
}

/** Tags every page gets from the root route; a page's own seo() tags take precedence. */
export function siteHead(pathname: string) {
  const url = canonicalUrl(pathname);
  return {
    meta: [
      { name: "robots", content: INDEX_ROBOTS },
      { property: "og:site_name", content: SITE_NAME },
      { property: "og:locale", content: "sk_SK" },
      { property: "og:url", content: url },
      { property: "og:image", content: DEFAULT_OG_IMAGE.url },
      { property: "og:image:width", content: String(DEFAULT_OG_IMAGE.width) },
      { property: "og:image:height", content: String(DEFAULT_OG_IMAGE.height) },
      { property: "og:image:alt", content: DEFAULT_OG_IMAGE.alt },
      { name: "twitter:image", content: DEFAULT_OG_IMAGE.url },
    ],
    scripts: [jsonLd(organizationSchema())],
    links: [
      { rel: "canonical", href: url },
      { rel: "alternate", hrefLang: "sk", href: url },
      { rel: "alternate", hrefLang: "x-default", href: url },
    ],
  };
}

const ORG_ID = `${SITE_URL}/#organization`;

/** Organization + ProfessionalService and WebSite, from facts already on the site (Kontakt, footer). */
export function organizationSchema() {
  const [, street, cityLine = ""] = contact.office;
  const [, postalCode = "", locality = cityLine] = /^(\d{3}\s?\d{2})\s+(.+)$/.exec(cityLine) ?? [];
  return {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": ["Organization", "ProfessionalService"],
        "@id": ORG_ID,
        name: SITE_NAME,
        legalName: "upvision s.r.o.",
        alternateName: "UPVISION – online marketingová agentúra",
        description: COMPANY_DESCRIPTION,
        url: `${SITE_URL}/`,
        logo: `${SITE_URL}/favicon.svg`,
        image: DEFAULT_OG_IMAGE.url,
        foundingDate: "2015",
        email: contact.email,
        telephone: contact.phone.replace(/\s+/g, ""),
        vatID: contact.icdph,
        taxID: contact.dic,
        identifier: { "@type": "PropertyValue", propertyID: "IČO", value: contact.ico },
        address: {
          "@type": "PostalAddress",
          streetAddress: street,
          postalCode,
          addressLocality: locality,
          addressCountry: "SK",
        },
        areaServed: [
          { "@type": "Country", name: "Slovensko" },
          { "@type": "Country", name: "Česko" },
          { "@type": "Country", name: "Chorvátsko" },
        ],
        knowsAbout: ["Online marketing", "Google Ads", "Meta Ads", "Sociálne siete", "Tvorba webov", "E-shopy", "SEO", "AI riešenia"],
        sameAs: contact.socials.map((social) => social.href),
      },
      {
        "@type": "WebSite",
        "@id": `${SITE_URL}/#website`,
        url: `${SITE_URL}/`,
        name: SITE_NAME,
        inLanguage: "sk-SK",
        publisher: { "@id": ORG_ID },
      },
    ],
  };
}

export function faqSchema(items: { q: string; a: string[] }[]) {
  return {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    mainEntity: items.map((item) => ({
      "@type": "Question",
      name: item.q,
      acceptedAnswer: { "@type": "Answer", text: item.a.join(" ") },
    })),
  };
}

export function breadcrumbSchema(items: { name: string; path: string }[]) {
  return {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: items.map((item, index) => ({ "@type": "ListItem", position: index + 1, name: item.name, item: canonicalUrl(item.path) })),
  };
}

export function articleSchema(article: { title: string; excerpt: string; date: string; image?: string; author: string; slug: string }, path: string) {
  return {
    "@context": "https://schema.org",
    "@type": "BlogPosting",
    headline: article.title,
    description: article.excerpt,
    datePublished: article.date,
    image: shareImage(article.image),
    inLanguage: "sk-SK",
    mainEntityOfPage: canonicalUrl(path),
    author: { "@type": "Person", name: article.author },
    publisher: { "@id": ORG_ID },
  };
}

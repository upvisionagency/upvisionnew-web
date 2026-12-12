import { createFileRoute } from "@tanstack/react-router";
import { sitemapXml, staticPages } from "@/lib/site-index";

/** XML sitemap of every indexable page, articles included (brief: /sitemap.xml with lastmod). */
export const Route = createFileRoute("/sitemap.xml")({
  server: {
    handlers: {
      GET: async () => {
        const { fetchArticleIndex } = await import("@/lib/articles.server");
        const articles = (await fetchArticleIndex()).map((a) => ({ path: `/${a.slug}`, title: a.title, priority: 0.6, changefreq: "yearly" as const, lastmod: a.publishedAt.slice(0, 10) }));
        return new Response(sitemapXml([...staticPages(), ...articles]), {
          headers: { "content-type": "application/xml; charset=utf-8", "cache-control": "public, max-age=0, s-maxage=3600, stale-while-revalidate=86400" },
        });
      },
    },
  },
});

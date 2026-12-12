import { createFileRoute } from "@tanstack/react-router";
import { llmsTxt, staticPages } from "@/lib/site-index";

/** /llms-full.txt for AI assistants (GEO), generated from the site's own content. */
export const Route = createFileRoute("/llms-full.txt")({
  server: {
    handlers: {
      GET: async () => {
        const { fetchArticleIndex } = await import("@/lib/articles.server");
        const articles = (await fetchArticleIndex()).map((a) => ({ path: `/${a.slug}`, title: a.title, note: a.excerpt, priority: 0.6, changefreq: "yearly" as const }));
        return new Response(llmsTxt(staticPages(), articles, true), {
          headers: { "content-type": "text/plain; charset=utf-8", "cache-control": "public, max-age=0, s-maxage=3600, stale-while-revalidate=86400" },
        });
      },
    },
  },
});

import { createClient } from "@supabase/supabase-js";
import type { Database } from "@/integrations/supabase/types";
import { ARTICLES_PER_PAGE, articleAuthor, formatArticleDate, type Article, type ArticleBlock, type ArticleSummary } from "@/content/articles";

const summaryColumns = "slug,title,excerpt,topics,published_at,minutes,image" as const;
type SummaryRow = Pick<Database["public"]["Tables"]["articles"]["Row"], "slug" | "title" | "excerpt" | "topics" | "published_at" | "minutes" | "image">;

/** Public read-only client: articles are readable by anyone, so no visitor session is involved. */
function db() {
  // Fall back to the build-time public values when the host sets no runtime env (e.g. Vercel).
  const key = (process.env["SUPABASE_PUBLISHABLE_KEY"] || import.meta.env["VITE_SUPABASE_PUBLISHABLE_KEY"])!;
  const url = (process.env["SUPABASE_URL"] || import.meta.env["VITE_SUPABASE_URL"])!;
  return createClient<Database>(url, key, {
    auth: { storage: undefined, persistSession: false, autoRefreshToken: false },
    global: {
      fetch: (input, init) => {
        const headers = new Headers(init?.headers);
        if (key.startsWith("sb_") && headers.get("Authorization") === `Bearer ${key}`) headers.delete("Authorization");
        headers.set("apikey", key);
        return fetch(input, { ...init, headers });
      },
    },
  });
}

const toSummary = (row: SummaryRow): ArticleSummary => ({
  slug: row.slug,
  title: row.title,
  excerpt: row.excerpt,
  topics: row.topics,
  date: formatArticleDate(row.published_at),
  minutes: row.minutes,
  image: row.image,
});

/** Every article for the sitemap and llms.txt, newest first. */
export async function fetchArticleIndex(): Promise<{ slug: string; title: string; excerpt: string; publishedAt: string }[]> {
  const { data, error } = await db().from("articles").select("slug,title,excerpt,published_at").order("published_at", { ascending: false }).limit(2000);
  if (error) { console.error("article index", error.message); return []; }
  return (data ?? []).map((row) => ({ slug: row.slug, title: row.title, excerpt: row.excerpt, publishedAt: row.published_at }));
}

export async function fetchLatestArticle(): Promise<ArticleSummary | null> {
  const { data, error } = await db().from("articles").select(summaryColumns).order("published_at", { ascending: false }).limit(1).maybeSingle();
  if (error) { console.error("latest article", error.message); return null; }
  return data ? toSummary(data) : null;
}

/** The newest article is shown separately as the feature, so the grid lists everything after it. */
export async function fetchArticlePage(topic: string | undefined, requested: number) {
  const featured = await fetchLatestArticle();
  const base = () => {
    let query = db().from("articles").select(summaryColumns, { count: "exact" });
    if (featured) query = query.neq("slug", featured.slug);
    if (topic) query = query.contains("topics", [topic]);
    return query.order("published_at", { ascending: false });
  };
  const page = Math.max(1, Math.trunc(requested) || 1);
  let { data, count, error } = await base().range((page - 1) * ARTICLES_PER_PAGE, page * ARTICLES_PER_PAGE - 1);
  // PostgREST answers a page past the end with an error instead of an empty list.
  if (error && page > 1) ({ data, count, error } = await base().range(0, ARTICLES_PER_PAGE - 1));
  if (error) throw new Error(`Articles could not be loaded: ${error.message}`);
  const total = count ?? 0;
  const pages = Math.max(1, Math.ceil(total / ARTICLES_PER_PAGE));
  const current = Math.min(page, pages);
  if (current !== page && current > 1) {
    const last = await base().range((current - 1) * ARTICLES_PER_PAGE, current * ARTICLES_PER_PAGE - 1);
    data = last.data;
  }
  return { featured, items: (data ?? []).map(toSummary), total, page: current, pages };
}

export async function fetchArticle(slug: string): Promise<{ article: Article; related: ArticleSummary[] } | null> {
  const { data, error } = await db().from("articles").select(`${summaryColumns},body`).eq("slug", slug).maybeSingle();
  if (error) throw new Error(`Article could not be loaded: ${error.message}`);
  if (!data) return null;
  // Related: the newest other articles sharing the first topic, topped up with the newest overall.
  const pick = async (topic?: string) => {
    let query = db().from("articles").select(summaryColumns).neq("slug", slug);
    if (topic) query = query.contains("topics", [topic]);
    const result = await query.order("published_at", { ascending: false }).limit(3);
    return result.data ?? [];
  };
  let related = await pick(data.topics[0]);
  if (related.length < 3) related = await pick();
  return {
    article: { ...toSummary(data), author: articleAuthor, body: data.body as ArticleBlock[] },
    related: related.map(toSummary),
  };
}

import { createFileRoute, notFound } from "@tanstack/react-router";
import { articleSchema, breadcrumbSchema, seo } from "@/lib/seo";
import { getArticle } from "@/lib/articles.functions";
import { ArrowUpRight } from "lucide-react";
import { Container, DisplayTitle, Section, SectionHeading } from "@/components/site/ui";
import { splitSources } from "@/lib/article-sources";
import { Breadcrumbs } from "@/components/site/PageHero";
import { ArticleCard } from "@/components/site/ArticleCard";
import { CtaBand } from "@/components/site/blocks";
import { LongformBody } from "@/components/site/LongformBody";
import { responsive } from "@/lib/image";

export const Route = createFileRoute("/$slug")({
  loader: async ({ params }) => {
    // Articles keep their original upvision.sk addresses directly under the domain.
    if (!/^[a-z0-9-]{1,200}$/.test(params.slug)) throw notFound();
    const found = await getArticle({ data: { slug: params.slug } });
    if (!found) throw notFound();
    return found;
  },
  head: ({ loaderData }) => loaderData ? seo(loaderData.article.title, loaderData.article.excerpt, {
    type: "article",
    image: loaderData.article.image,
    publishedTime: loaderData.article.date,
    author: loaderData.article.author,
    schema: [
      articleSchema(loaderData.article, `/${loaderData.article.slug}`),
      breadcrumbSchema([{ name: "Úvod", path: "/" }, { name: "Tipy", path: "/tipy" }, { name: loaderData.article.title, path: `/${loaderData.article.slug}` }]),
    ],
  }) : { meta: [{ title: "Článok | UPVISION" }, { name: "robots", content: "noindex" }] },
  component: ArticlePage,
  notFoundComponent: () => <CtaBand title="Článok sme nenašli" />,
  errorComponent: () => <CtaBand title="Stránka sa nenačítala" />,
});

function ArticlePage() {
  const { article, related } = Route.useLoaderData();
  const { body, sources } = splitSources(article.body);
  const initials = article.author.split(" ").map((part) => part[0]).join("");
  return (
    <>
      <article>
        <header className="bg-background pt-10">
          <Container className="max-w-4xl">
            <Breadcrumbs items={[{ label: "Tipy", to: "/tipy" }, { label: article.topics[0] ?? "Článok" }]} />
            <p className="text-sm font-medium text-primary">{article.topics.join(" · ")}</p>
            <DisplayTitle lines={[article.title]} className="mt-4 text-balance" />
            <div className="mt-8 flex items-center gap-4 border-y border-border py-5 text-sm">
              <span aria-hidden="true" className="flex size-11 items-center justify-center bg-muted font-semibold text-muted-foreground">{initials}</span>
              <div><p className="font-semibold">{article.author}</p><p className="text-muted-foreground">Publikované {article.date} · {article.minutes} min čítania</p></div>
            </div>
          </Container>
          <Container className="mt-10 max-w-5xl">{article.image ? <img {...responsive(article.image, "(min-width: 1024px) 1024px, 100vw")} alt="" fetchPriority="high" className="aspect-[16/8] w-full object-cover" /> : null}</Container>
        </header>
        <Section className="pt-14 sm:pt-16">
          <div className="mx-auto max-w-3xl">
            <LongformBody blocks={body} />
            {sources.length ? (
              <aside aria-labelledby="zdroje" className="mt-16 border-t border-border pt-10">
                <div className="flex items-baseline justify-between gap-4">
                  <h2 id="zdroje" className="text-xl font-semibold">Zdroje</h2>
                  <p className="tabular text-sm text-muted-foreground">{sources.length}</p>
                </div>
                <ol className="mt-6 grid gap-2 sm:grid-cols-2">
                  {sources.map((source, i) => (
                    <li key={source.url} className="min-w-0">
                      <a href={source.url} target="_blank" rel="noopener noreferrer nofollow" className="group flex h-full min-w-0 items-start gap-4 bg-card p-5 transition-colors hover:bg-muted focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring">
                        <span aria-hidden="true" className="tabular text-sm font-semibold text-primary">{String(i + 1).padStart(2, "0")}</span>
                        <span className="min-w-0 flex-1">
                          <span className="block truncate text-sm font-semibold" translate="no">{source.site}</span>
                          {source.note ? <span className="mt-1 line-clamp-2 block text-sm leading-relaxed text-muted-foreground">{source.note}</span> : null}
                        </span>
                        <ArrowUpRight aria-hidden="true" className="mt-0.5 size-4 shrink-0 text-muted-foreground transition-colors group-hover:text-primary" />
                      </a>
                    </li>
                  ))}
                </ol>
              </aside>
            ) : null}
          </div>
        </Section>
      </article>
      <Section tone="white" className="border-t border-border">
        <SectionHeading className="mb-10">Mohlo by vás zaujímať</SectionHeading>
        <div className="grid gap-8 md:grid-cols-3">{related.map((item) => <ArticleCard key={item.slug} a={item} />)}</div>
      </Section>
      <CtaBand title="Chcete, aby sme sa pozreli na vaše kampane?" lead="Povedzte nám, čo chcete dosiahnuť, a navrhneme vám konkrétny postup." />
    </>
  );
}

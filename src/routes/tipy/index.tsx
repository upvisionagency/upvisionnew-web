import { createFileRoute, Link } from "@tanstack/react-router";
import { z } from "zod";
import { ArrowUpRight, ChevronLeft, ChevronRight } from "lucide-react";
import { cn } from "@/lib/utils";
import { seo } from "@/lib/seo";
import { articleCount, topics } from "@/content/articles";
import { getArticlePage } from "@/lib/articles.functions";
import { CtaBand } from "@/components/site/blocks";
import { cardArrow, cardInteraction, Section, SectionHeading } from "@/components/site/ui";
import { PageHero } from "@/components/site/PageHero";
import { ArticleCard } from "@/components/site/ArticleCard";
import { ArticleByline } from "@/components/site/ArticleByline";
import { NewsletterBanner } from "@/components/site/NewsletterBanner";
import { responsive } from "@/lib/image";

const listId = "clanky";

export const Route = createFileRoute("/tipy/")({
  validateSearch: z.object({ tema: z.string().optional(), strana: z.number().int().optional().catch(undefined) }),
  loaderDeps: ({ search }) => ({ tema: search.tema, strana: search.strana }),
  loader: ({ deps }) => getArticlePage({ data: { topic: topics.includes(deps.tema ?? "") && deps.tema !== "Všetko" ? deps.tema : undefined, page: deps.strana ?? 1 } }),
  head: () => seo("Tipy na online marketing", "Praktické rady a novinky z online marketingu: PPC reklama, SEO, sociálne siete aj weby."),
  component: Tips,
  errorComponent: () => <CtaBand title="Stránka sa nenačítala" />,
  notFoundComponent: () => <CtaBand title="Stránku sme nenašli" />,
});

function Tips() {
  const { tema } = Route.useSearch();
  const { featured, items, total, page, pages } = Route.useLoaderData();
  const t = topics.find((x) => x === tema) ?? "Všetko";
  const showFeatured = featured && t === "Všetko" && page === 1;
  const pageLink = (target: number) => ({ to: "/tipy" as const, hash: listId, search: { ...(t === "Všetko" ? {} : { tema: t }), ...(target > 1 ? { strana: target } : {}) } });
  const step = "inline-flex size-11 items-center justify-center text-sm font-medium transition-colors hover:bg-muted focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring";
  // Long catalogs show the first, last and the pages around the current one.
  const numbers = Array.from({ length: pages }, (_, i) => i + 1).filter((n) => n === 1 || n === pages || Math.abs(n - page) <= 2);
  return (
    <>
      <PageHero crumbs={[{ label: "Tipy" }]} lines={["Tipy na online marketing"]} highlight="z našej praxe" lead="Praktické rady a novinky z online marketingu: PPC reklama, SEO, sociálne siete aj weby. Pomôžu vám rozhodovať sa rýchlejšie a investovať rozumnejšie." />
      {showFeatured ? (
      <Section className="pb-0 sm:pb-0">
        <Link to="/$slug" params={{ slug: featured.slug }} className={cn(cardInteraction, "grid overflow-hidden bg-card lg:grid-cols-[minmax(0,1.3fr)_minmax(0,1fr)]")}>
          <div className="overflow-hidden"><img {...responsive(featured.image, "(min-width: 1024px) 50vw, 100vw")} alt="" className="aspect-[16/10] size-full object-cover transition-transform duration-700 group-hover:scale-105" /></div>
          <div className="flex flex-col justify-center p-8 sm:p-12">
            <p className="text-sm font-medium text-primary">Najnovší článok · {featured.topics[0] ?? "Tipy"} · {featured.minutes} min</p>
            <SectionHeading className="mt-3">{featured.title}</SectionHeading>
            <p className="mt-4 text-muted-foreground">{featured.excerpt}</p>
            <div className="mt-5 flex items-center justify-between gap-4 border-t border-border pt-4">
              <ArticleByline date={featured.date} className="border-0 pt-0" />
              <ArrowUpRight aria-hidden="true" className={cn(cardArrow, "size-5")} />
            </div>
          </div>
        </Link>
      </Section>
      ) : null}
      <Section>
        <div id={listId} className="mb-12 flex scroll-mt-32 flex-wrap items-center gap-2">
          <span className="mr-2 text-sm text-muted-foreground">Téma:</span>
          {topics.map((x) => (
            <Link key={x} to="/tipy" search={x === "Všetko" ? {} : { tema: x }} resetScroll={false} aria-current={t === x ? "true" : undefined} className={cn(" border px-4 py-2 text-sm font-medium transition-colors", t === x ? "border-foreground bg-foreground text-background" : "border-border hover:border-foreground/40")}>{x}</Link>
          ))}
          <p className="ml-auto text-sm text-muted-foreground">{articleCount(total)}</p>
        </div>
        <div className="grid gap-x-8 gap-y-14 md:grid-cols-2 lg:grid-cols-3">{items.map((a) => <ArticleCard key={a.slug} a={a} />)}</div>
        {pages > 1 ? (
          <nav aria-label="Stránkovanie" className="mt-14 flex flex-wrap items-center justify-center gap-1">
            {page > 1 ? <Link {...pageLink(page - 1)} aria-label="Predchádzajúca strana" className={step}><ChevronLeft aria-hidden="true" className="size-5" /></Link> : null}
            {numbers.map((n, i) => (
              <span key={n} className="contents">
                {i > 0 && n - (numbers[i - 1] ?? n) > 1 ? <span aria-hidden="true" className="inline-flex size-11 items-center justify-center text-sm text-muted-foreground">…</span> : null}
                <Link {...pageLink(n)} activeOptions={{ exact: true, includeSearch: true }} aria-current={n === page ? "page" : undefined} className={cn(step, "tabular", n === page && "bg-primary text-primary-foreground hover:bg-primary")}>{n}</Link>
              </span>
            ))}
            {page < pages ? <Link {...pageLink(page + 1)} aria-label="Ďalšia strana" className={step}><ChevronRight aria-hidden="true" className="size-5" /></Link> : null}
          </nav>
        ) : null}
      </Section>
      <NewsletterBanner />
      <Section className="py-16 sm:py-20">
        <div className="grid gap-4">
          <Link to="/tipy/caste-otazky" className={cn(cardInteraction, "flex items-center justify-between gap-6 border border-border bg-card p-8")}><span><span className="block text-2xl font-semibold">Časté otázky</span><span className="text-muted-foreground">PPC reklama, Google, sociálne siete, remarketing a meranie výsledkov</span></span><ArrowUpRight aria-hidden="true" className={cn(cardArrow, "size-6")} /></Link>
        </div>
      </Section>
    </>
  );
}

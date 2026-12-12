import { createFileRoute, Link } from "@tanstack/react-router";
import { clutchReviews } from "@/content/testimonials";
import { ChevronLeft, ChevronRight } from "lucide-react";
import { z } from "zod";
import { cn } from "@/lib/utils";
import { seo } from "@/lib/seo";
import { referenceFilters } from "@/content/references";
import { paginate } from "@/lib/paginate";
import { catalogReferences, REFERENCE_PAGE_SIZE } from "@/lib/reference-catalog";
import { Section } from "@/components/site/ui";
import { PageHero } from "@/components/site/PageHero";
import { CtaBand, LogoMarquee, QuoteBlock } from "@/components/site/blocks";
import { StaticReferenceCard } from "@/components/site/ReferenceShowcase";
import { Button } from "@/components/ui/button";

const listId = "projekty";
const heroFacts = ["1 166 % ROAS (Annemarie Börlind)", "1 340+ dopytov pre SLNCO", "+440 % nákupov pre X-BIONIC", "Clutch 4,8 / 5"];
const quotes = [clutchReviews.leads, clutchReviews.demand, clutchReviews.promises, clutchReviews.design, clutchReviews.tasks, clutchReviews.communication];

export const Route = createFileRoute("/referencie/")({
  validateSearch: z.object({ kategoria: z.string().optional(), strana: z.number().int().optional().catch(undefined) }),
  head: () => seo("Referencie a výsledky klientov", "Referencie marketingovej agentúry UPVISION: prípadové štúdie s číslami. Deutsche Telekom, Syngenta, Schweppes, X-BIONIC, Annemarie Börlind."),
  component: Refs,
});

function Refs() {
  const { kategoria, strana } = Route.useSearch();
  const f = referenceFilters.find((x) => x === kategoria) ?? "Všetko";
  const list = f === "Všetko" ? catalogReferences : catalogReferences.filter((r) => r.filters.includes(f));
  const { items, page, pages } = paginate(list, strana ?? 1, REFERENCE_PAGE_SIZE);
  const pageLink = (target: number) => ({ to: "/referencie" as const, hash: listId, search: { ...(f === "Všetko" ? {} : { kategoria: f }), ...(target > 1 ? { strana: target } : {}) } });
  const step = "inline-flex size-11 items-center justify-center text-sm font-medium transition-colors hover:bg-muted focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring";
  return (
    <>
      <PageHero crumbs={[{ label: "Referencie" }]} lines={["Príbehy klientov."]} highlight="Každý s výsledkom." lead="Referencie marketingovej agentúry by mali ukázať výsledok, nie len logo. Preto pri každom projekte uvádzame, čo presne sme robili a čo to klientovi prinieslo.">
        <ul className="flex flex-wrap gap-x-3 gap-y-2 text-sm text-muted-foreground">
          {heroFacts.map((fact, i) => <li key={fact} className="flex items-center gap-3">{i > 0 && <span aria-hidden="true">·</span>}<span>{fact}</span></li>)}
        </ul>
      </PageHero>
      <LogoMarquee />
      <Section>
        <div id={listId} className="mb-12 flex scroll-mt-32 flex-wrap items-center justify-between gap-4">
          <div className="flex flex-wrap gap-2" role="group" aria-label="Filter">
            {referenceFilters.map((x) => (
              <Button key={x} asChild variant="ghost" className={cn("h-auto px-4 py-3 text-sm font-medium hover:bg-muted", f === x && "bg-muted")}>
                <Link to="/referencie" search={x === "Všetko" ? {} : { kategoria: x }} resetScroll={false} aria-current={f === x ? "true" : undefined}>{x}</Link>
              </Button>
            ))}
          </div>
        </div>
        <div className="grid gap-6 md:grid-cols-2">{items.map((r) => <StaticReferenceCard key={r.slug} r={r} />)}</div>
        {pages > 1 ? (
          <nav aria-label="Stránkovanie" className="mt-12 flex flex-wrap items-center justify-center gap-1">
            {page > 1 ? <Link {...pageLink(page - 1)} aria-label="Predchádzajúca strana" className={step}><ChevronLeft aria-hidden="true" className="size-5" /></Link> : null}
            {Array.from({ length: pages }, (_, i) => i + 1).map((n) => (
              <Link key={n} {...pageLink(n)} aria-current={n === page ? "page" : undefined} className={cn(step, "tabular", n === page && "bg-primary text-primary-foreground hover:bg-primary")}>{n}</Link>
            ))}
            {page < pages ? <Link {...pageLink(page + 1)} aria-label="Ďalšia strana" className={step}><ChevronRight aria-hidden="true" className="size-5" /></Link> : null}
          </nav>
        ) : null}
      </Section>
      <QuoteBlock quotes={quotes} clutchSummary />
      <CtaBand title="Chcete byť ďalší príbeh s číslami?" lead="Na bezplatnom audite vám ukážeme, aký výsledok je reálny pre vašu firmu a rozpočet. Ozveme sa do 24 hodín." />
    </>
  );
}

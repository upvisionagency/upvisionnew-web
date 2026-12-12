import { createFileRoute, notFound } from "@tanstack/react-router";
import { BarChart3, Eye, Megaphone, MousePointerClick, Radio, ShoppingCart, TrendingUp, Users, type LucideIcon } from "lucide-react";
import { seo } from "@/lib/seo";
import { loadReferenceStory, references } from "@/content/references";
import { Section, SectionHeader, TextLink } from "@/components/site/ui";
import { cn } from "@/lib/utils";
import { PageHero } from "@/components/site/PageHero";
import { CtaBand, StatsRow } from "@/components/site/blocks";
import { CaseStudyBody } from "@/components/site/CaseStudyBody";
import { ReferenceShowcase } from "@/components/site/ReferenceShowcase";
import { relatedShowcaseReferences } from "@/lib/reference-catalog";
import { responsive } from "@/lib/image";

export const Route = createFileRoute("/referencia/$slug")({
  loader: async ({ params }) => {
    const r = references.find((reference) => reference.slug === params.slug);
    if (!r) throw notFound();
    const story = await loadReferenceStory(params.slug);
    if (!story) throw notFound();
    return { r, story };
  },
  head: ({ loaderData }) => loaderData ? seo(loaderData.r.title, loaderData.r.summary, { image: loaderData.r.image }) : { meta: [{ title: "Referencia | UPVISION" }, { name: "robots", content: "noindex" }] },
  component: RefDetail,
  notFoundComponent: () => <CtaBand title="Referenciu sme nenašli" />,
  errorComponent: () => <CtaBand title="Stránka sa nenačítala" />,
});

/** Picks an icon from what a result measures, so imported statistics need no hand-kept icon list. */
const statIcons: [RegExp, LucideIcon][] = [
  [/nárast|ROAS/i, TrendingUp],
  [/nákup|objednáv/i, ShoppingCart],
  [/reklám|kampan/i, Megaphone],
  [/registrovan|užívateľ|leadov/i, Users],
  [/zobrazen|impresi/i, Eye],
  [/udalost/i, MousePointerClick],
  [/dosah/i, Radio],
];
const statIcon = (label: string) => statIcons.find(([pattern]) => pattern.test(label))?.[1] ?? BarChart3;

function RefDetail() {
  const { r, story } = Route.useLoaderData();
  const more = relatedShowcaseReferences(r.slug);
  const full = r.slug === "ppc-reklamy-pre-x-bionic";
  const { stats, body, quote } = story;
  return (
    <>
      <PageHero
        crumbs={[{ label: "Referencie", to: "/referencie" }, { label: r.client }]}
        eyebrow={`Referencia · ${r.category}`}
        lines={full ? ["X-BIONIC:"] : [r.client]}
        {...(full ? { highlight: "Výkon bez kompromisov" } : {})}
        lead={full ? "Ako sme pre prémiovú športovú značku postavili výkonnostný systém na Meta Ads a Google Ads, riadený podľa reálnej návratnosti investície." : r.summary}
      >
        <div className="mb-7 flex flex-wrap items-center gap-x-8 gap-y-3 text-sm text-muted-foreground"><span className="font-medium text-foreground">{r.category}</span><span>{r.tag}</span></div>
        <img {...responsive(r.image, "(min-width: 1280px) 1280px, 100vw")} alt={r.title} fetchPriority="high" className="aspect-[16/10] w-full object-cover sm:aspect-[16/8]" />
        {stats.length ? <StatsRow cursorGlow className={cn("mt-3", stats.length >= 3 ? "sm:grid-cols-3" : "sm:grid-cols-2")} stats={stats.map((stat) => ({ ...stat, icon: statIcon(stat.l) }))} /> : null}
      </PageHero>
      <CaseStudyBody blocks={body} openingTitle={r.category} />
      {quote ? <Section tone="soft">
        <figure className="max-w-5xl">
          <blockquote className="text-2xl font-medium leading-snug sm:text-3xl">„{quote.text}“</blockquote>
          {quote.name ? <figcaption className="mt-8"><p className="font-semibold">{quote.name}</p>{quote.role ? <p className="text-sm text-muted-foreground">{quote.role}</p> : null}</figcaption> : null}
        </figure>
      </Section> : null}
      <Section tone="dark">
        <SectionHeader title="Ďalšie referencie" action={<TextLink to="/referencie">Všetky referencie</TextLink>} />
        <ReferenceShowcase items={more} />
      </Section>
      <CtaBand title="Chcete podobné výsledky?" />
    </>
  );
}

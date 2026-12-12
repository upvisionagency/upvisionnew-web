import { createFileRoute, Link, notFound, redirect } from "@tanstack/react-router";
import { seo } from "@/lib/seo";
import { findService, serviceLink } from "@/content/site";
import { areaPages } from "@/content/service-area-pages";
import { ServiceAreaPage } from "@/components/site/ServiceAreaPage";
import { servicePages } from "@/content/service-pages";
import { ButtonLink, Section, SectionHeader } from "@/components/site/ui";
import { PageHero } from "@/components/site/PageHero";
import { CtaBand, QuoteBlock, ServicesEcosystem, ServiceTile, StatsRow } from "@/components/site/blocks";

export const Route = createFileRoute("/sluzby/$slug")({
  // A sub-service without its own page lives as a section of its area page.
  beforeLoad: ({ params }) => {
    const link = serviceLink(params.slug);
    if ("hash" in link) throw redirect({ ...link, statusCode: 301 });
  },
  loader: ({ params }) => {
    const found = findService(params.slug);
    if (!found || !(areaPages[params.slug] ?? servicePages[params.slug])) throw notFound();
    return { ...found, slug: params.slug };
  },
  head: ({ loaderData }) => loaderData
    ? seo((areaPages[loaderData.slug] ?? servicePages[loaderData.slug])?.seoTitle ?? loaderData.area.name, (areaPages[loaderData.slug] ?? servicePages[loaderData.slug])?.seoDescription ?? loaderData.area.short)
    : { meta: [{ title: "Služba | UPVISION" }, { name: "robots", content: "noindex" }] },
  component: ServicePage,
  notFoundComponent: () => <CtaBand title="Túto službu sme nenašli" lead="Pozrite si prehľad služieb alebo nám rovno napíšte." />,
  errorComponent: () => <CtaBand title="Stránka sa nenačítala" lead="Skúste to znova alebo nám napíšte." />,
});

function ServicePage() {
  const { area, item, slug } = Route.useLoaderData();
  const crumbs = item ? [{ label: "Služby", to: "/sluzby" as const }, { label: area.name }, { label: item.name }] : [{ label: "Služby", to: "/sluzby" as const }, { label: area.name }];
  const areaPage = areaPages[slug];
  if (areaPage) return <ServiceAreaPage area={area} page={areaPage} />;
  const page = servicePages[slug];
  if (!page) return null;
  return (
    <>
      <PageHero
        crumbs={crumbs}
        eyebrow={item ? area.name : "Služby"}
        lines={page.lines}
        highlight={page.highlight}
        lead={page.lead}
        actions={<><ButtonLink to="/kontakt" size="lg">{page.cta}</ButtonLink><p className="basis-full text-sm text-muted-foreground">{page.ctaNote}</p></>}
      >
        <StatsRow cursorGlow stats={page.stats} />
      </PageHero>
      {page.practice && (
        <Section tone="white">
          <SectionHeader title={page.practice.title} />
          <div className="grid items-center gap-8 border border-border bg-background p-8 sm:p-12 lg:grid-cols-[minmax(0,1fr)_auto] lg:gap-12">
            <p className="max-w-3xl text-lg leading-relaxed">{page.practice.text}</p>
            <Link to="/referencia/$slug" params={{ slug: page.practice.ref }} className="font-semibold text-primary">Celá referencia →</Link>
          </div>
        </Section>
      )}
      {!item && (
        <Section>
          <SectionHeader eyebrow={area.name} title="Čo v tejto oblasti robíme" lead={area.summary} />
          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">{area.items.map((i) => <ServiceTile key={i.slug} item={i} />)}</div>
        </Section>
      )}
      {page.quote && <QuoteBlock quotes={[page.quote]} />}
      <Section tone="white">
        <SectionHeader eyebrow="Celý ekosystém" title="Služby najlepšie fungujú v tíme" />
        <ServicesEcosystem current={area.slug} tone="light" />
      </Section>
      <CtaBand title={page.closing.title} cta={page.closing.cta} />
    </>
  );
}

import { createFileRoute, notFound, redirect } from "@tanstack/react-router";
import { seo } from "@/lib/seo";
import { formerSolutionSlugs, solutions } from "@/content/site";
import { solutionPages } from "@/content/solutions";
import { ButtonLink, Section, SectionHeader } from "@/components/site/ui";
import { PageHero } from "@/components/site/PageHero";
import { CtaBand, ServicesEcosystem, SolutionStatLabel } from "@/components/site/blocks";
import { SolutionPage } from "@/components/site/SolutionPage";

export const Route = createFileRoute("/riesenia/$slug")({
  beforeLoad: ({ params }) => {
    const renamed = formerSolutionSlugs[params.slug];
    if (renamed) throw redirect({ to: "/riesenia/$slug", params: { slug: renamed }, statusCode: 301 });
  },
  loader: ({ params }) => {
    const s = solutions.find((x) => x.slug === params.slug);
    if (!s) throw notFound();
    return { slug: s.slug, short: s.short, lead: s.lead };
  },
  head: ({ loaderData }) => loaderData ? seo(loaderData.short, solutionPages[loaderData.slug]?.lead ?? loaderData.lead) : { meta: [{ title: "Riešenie | UPVISION" }, { name: "robots", content: "noindex" }] },
  component: SolutionRoute,
  notFoundComponent: () => <CtaBand title="Toto riešenie sme nenašli" />,
  errorComponent: () => <CtaBand title="Stránka sa nenačítala" />,
});

function SolutionRoute() {
  const { slug } = Route.useLoaderData();
  const page = solutionPages[slug];
  const s = solutions.find((x) => x.slug === slug);
  if (!s) return null;
  if (page) return <SolutionPage crumb={s.short} page={page} />;
  // A solution without written page content falls back to this general template built from its catalog entry.
  return (
    <>
      <PageHero
        crumbs={[{ label: "Riešenia", to: "/riesenia" }, { label: s.short }]}
        eyebrow={s.want}
        lines={[s.short]}
        lead={s.lead}
        actions={<ButtonLink to="/kontakt" size="lg">Bezplatný marketingový audit</ButtonLink>}
      />
      <Section tone="surface">
        <SectionHeader eyebrow="Ako to riešime" title="Ako to spojíme" />
        <div className="grid gap-3 lg:grid-cols-[minmax(0,1.4fr)_minmax(0,1fr)]">
          <ol className="grid gap-3 sm:grid-cols-2">
            {s.chain.map((step, i) => (
              <li key={step} className="bg-card p-7">
                <span aria-hidden="true" className="tabular text-sm font-medium text-primary">{String(i + 1).padStart(2, "0")}</span>
                <p className="mt-4 text-xl font-semibold">{step}</p>
              </li>
            ))}
          </ol>
          <div className="dark flex flex-col justify-center bg-background p-7 text-foreground sm:p-10">
            <p className="tabular text-5xl font-semibold leading-none">{s.stat}</p>
            <SolutionStatLabel s={s} className="mt-4 text-muted-foreground" />
          </div>
        </div>
      </Section>
      <Section tone="white">
        <SectionHeader eyebrow="Celý ekosystém" title="Služby najlepšie fungujú v tíme" />
        <ServicesEcosystem tone="light" />
      </Section>
      <CtaBand title="Chcete to prejsť s nami?" />
    </>
  );
}

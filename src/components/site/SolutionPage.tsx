import type { CSSProperties } from "react";
import { cn } from "@/lib/utils";
import { references } from "@/content/references";
import type { SolutionPageContent } from "@/content/solutions";
import { ButtonLink, Section, SectionHeader, TextLink } from "./ui";
import { PageHero } from "./PageHero";
import { CtaBand, FaqSection, ReferenceCard, RelatedCards } from "./blocks";
import { NewsletterBanner } from "./NewsletterBanner";

/** Funnel bars narrow and fade from the first step to the last. */
const stepBars = ["bg-primary text-primary-foreground", "bg-primary/75 text-primary-foreground", "bg-accent", "bg-muted"];

/** The one layout behind every individual solution page; content comes from src/content/solutions.ts. */
export function SolutionPage({ crumb, page }: { crumb: string; page: SolutionPageContent }) {
  const refs = page.refs.flatMap((slug) => references.find((r) => r.slug === slug) ?? []);
  return (
    <>
      <PageHero
        crumbs={[{ label: "Riešenia", to: "/riesenia" }, { label: crumb }]}
        eyebrow={page.eyebrow}
        lines={[page.lines.join(" ")]}
        highlight={page.highlight}
        lead={page.lead}
        actions={<ButtonLink to="/kontakt" size="lg">{page.cta}</ButtonLink>}
      />
      <Section tone="surface">
        <SectionHeader eyebrow="Čo pre vás urobíme?" title={page.intro.accent ? <>{page.intro.title} <span className="text-primary">{page.intro.accent}</span></> : page.intro.title} lead={page.intro.lead} />
        <div className="grid gap-3 md:grid-cols-3">
          {page.benefits.map(({ icon: Icon, t, d }) => (
            <div key={t} className="bg-card p-7">
              <span aria-hidden="true" className="inline-flex size-11 items-center justify-center bg-primary text-primary-foreground"><Icon className="size-5" strokeWidth={2} /></span>
              <h3 className="mt-6 text-xl font-semibold">{t}</h3>
              <p className="mt-3 text-sm leading-relaxed text-muted-foreground">{d}</p>
            </div>
          ))}
        </div>
      </Section>
      <Section tone="dark">
        <SectionHeader eyebrow="Ako to riešime" title={page.how.title} lead={page.how.lead} />
        <ol className="grid gap-3">
          {page.steps.map((s, i) => (
            <li key={s.t} className="grid gap-x-10 gap-y-3 lg:grid-cols-[minmax(0,1.15fr)_minmax(0,1fr)] lg:items-center">
              <div className={cn("flex items-center justify-between gap-6 px-6 py-5 lg:w-(--bar)", stepBars[i] ?? "bg-muted")} style={{ "--bar": `${100 - i * 12}%` } as CSSProperties}>
                <h3 className="text-lg font-semibold sm:text-xl">{s.t}</h3>
                <span aria-hidden="true" className="tabular shrink-0 text-xs font-medium opacity-70">{String(i + 1).padStart(2, "0")}</span>
              </div>
              <div className="pb-4 lg:pb-0">
                <p>{s.d}</p>
                <p className="mt-1 text-xs font-medium text-muted-foreground">{s.tag}</p>
              </div>
            </li>
          ))}
        </ol>
      </Section>
      {page.refsTitle && (refs.length > 0 || page.extraRef) && (
        <Section>
          <SectionHeader eyebrow="Z praxe" title={page.refsTitle} action={<TextLink to="/referencie">Všetky referencie</TextLink>} />
          <div className="grid gap-5 md:grid-cols-2">
            {refs.map((r) => <ReferenceCard key={r.slug} r={r} />)}
            {page.extraRef && <ReferenceCard r={page.extraRef.card} to={page.extraRef.to} />}
          </div>
        </Section>
      )}
      <RelatedCards title={page.servicesTitle} items={page.services} />
      {page.newsletter && <NewsletterBanner />}
      <FaqSection title={page.faqTitle} items={page.faq} />
      <CtaBand title={page.closing.title} lead={page.closing.lead} />
    </>
  );
}

import { createFileRoute, Link } from "@tanstack/react-router";
import { ArrowUpRight } from "lucide-react";
import { cn } from "@/lib/utils";
import { seo } from "@/lib/seo";
import { turnkey } from "@/content/turnkey-marketing";
import { ButtonLink, Section, SectionHeader, cardArrow, cardInteraction } from "@/components/site/ui";
import { PageHero } from "@/components/site/PageHero";
import { CheckList, CtaBand, FaqSection, ProcessSteps, ProofCards, QuoteCard } from "@/components/site/blocks";

const url = `https://upvisionnew.lovable.app/riesenia/${turnkey.slug}`;

export const Route = createFileRoute("/riesenia/kompletny-marketing-na-kluc")({
  head: () => {
    const head = seo(turnkey.seoTitle, turnkey.description);
    return { meta: [...head.meta, { property: "og:url", content: url }], links: [{ rel: "canonical", href: url }] };
  },
  component: TurnkeyMarketing,
});

function TurnkeyMarketing() {
  return (
    <>
      <PageHero
        crumbs={[{ label: "Riešenia", to: "/riesenia" }, { label: turnkey.title }]}
        lines={[turnkey.title]}
        lead={turnkey.lead}
        actions={<><ButtonLink to="/kontakt" size="lg">Bezplatný marketingový audit</ButtonLink><p className="basis-full text-sm text-muted-foreground">Ozveme sa do 24 hodín. Bez záväzkov.</p></>}
      />

      <Section tone="white">
        <SectionHeader eyebrow="Pre koho to je" title={turnkey.audience.title} />
        <ul className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
          {turnkey.audience.items.map((item) => (
            <li key={item} className="bg-muted/50 p-7 text-pretty text-xl font-semibold leading-snug">{item}</li>
          ))}
        </ul>
      </Section>

      <Section tone="surface">
        <SectionHeader title="Čo prevezmeme" />
        <ul className="grid gap-3 sm:grid-cols-2 lg:grid-cols-5">
          {turnkey.takeover.map(({ t, d, area }, i) => {
            const body = <>
              <span className="flex items-start justify-between gap-4">
                <span aria-hidden="true" className="tabular text-sm font-medium text-primary">{String(i + 1).padStart(2, "0")}</span>
                {area ? <ArrowUpRight aria-hidden="true" className={cn(cardArrow, "size-5")} /> : null}
              </span>
              <h3 className="mt-4 text-xl font-semibold leading-snug">{t}</h3>
              <p className="mt-3 text-sm leading-relaxed text-muted-foreground">{d}</p>
            </>;
            return (
              <li key={t} className="flex last:sm:col-span-2 last:lg:col-span-1">
                {area
                  ? <Link to="/sluzby/$slug" params={{ slug: area }} className={cn(cardInteraction, "flex-1 bg-card p-6")}>{body}</Link>
                  : <div className="flex-1 bg-card p-6">{body}</div>}
              </li>
            );
          })}
        </ul>
      </Section>

      <Section tone="dark">
        <SectionHeader title="Prvých 90 dní" />
        <ProcessSteps tone="dark" steps={turnkey.steps} />
      </Section>

      <Section tone="white">
        <SectionHeader title="Čo dostanete každý mesiac" />
        <CheckList items={turnkey.monthly} className="max-w-3xl text-lg leading-relaxed" />
      </Section>

      <Section tone="soft">
        <SectionHeader title="Ako to vyzerá u klientov" />
        <ProofCards proofs={turnkey.proofs} />
        <QuoteCard q={turnkey.review} className="mt-3" />
      </Section>

      <FaqSection title="Časté otázky o marketingu na kľúč" items={turnkey.faq} />
      <CtaBand title={turnkey.closing.title} lead={turnkey.closing.lead} />
    </>
  );
}

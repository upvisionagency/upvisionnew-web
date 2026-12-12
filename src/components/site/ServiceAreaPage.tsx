import { Link } from "@tanstack/react-router";
import { cn } from "@/lib/utils";
import { cursorGlowHandlers } from "@/lib/cursor-glow";
import type { ServiceArea } from "@/content/site";
import type { AreaPageContent } from "@/content/service-area-pages";
import { AnimatedNumber, anchorTarget, ButtonLink, Section, SectionHeader, TextLink } from "./ui";
import { PageHero } from "./PageHero";
import { CtaBand, FaqSection, NewBadgeTitle, ProcessSteps, ProofCards, ServicesEcosystem, TrustBadges } from "./blocks";

const proofLink = "underline decoration-border underline-offset-4 transition-colors hover:text-foreground";

/** The hero's single client proof: a figure with its label, or a plain statement, linked to its source. */
function HeroProof({ proof }: { proof: AreaPageContent["proof"] }) {
  const label = proof.ref ? <Link to="/referencia/$slug" params={{ slug: proof.ref }} className={proofLink}>{proof.l}</Link>
    : proof.href ? <a href={proof.href} target="_blank" rel="noopener" className={proofLink}>{proof.l}</a>
    : proof.l;
  return (
    <div className="cursor-follow-glow relative isolate max-w-xl overflow-hidden bg-muted/75 p-6 backdrop-blur-md sm:p-8" {...cursorGlowHandlers}>
      {proof.v ? <p className="tabular font-display text-4xl font-bold tracking-normal sm:text-5xl"><AnimatedNumber value={proof.v} /></p> : null}
      <p className={proof.v ? "mt-2 text-sm text-muted-foreground" : "text-pretty text-xl font-semibold leading-snug"}>{label}</p>
    </div>
  );
}

/** Shared template for the service area pages; every sub-service is a card whose id is its former address. */
export function ServiceAreaPage({ area, page }: { area: ServiceArea; page: AreaPageContent }) {
  return (
    <>
      <PageHero
        crumbs={[{ label: "Služby", to: "/sluzby" }, { label: area.name }]}
        eyebrow={area.name}
        lines={[page.title]}
        lead={page.lead}
        actions={<><ButtonLink to="/kontakt" size="lg">Bezplatný marketingový audit</ButtonLink><p className="basis-full text-sm text-muted-foreground">Ozveme sa do 24 hodín.</p></>}
        aside={<TrustBadges cursorGlow />}
      >
        <HeroProof proof={page.proof} />
      </PageHero>

      <Section>
        <SectionHeader eyebrow={area.name} title="Čo v tejto oblasti robíme" lead={area.summary} />
        <ul className={cn("grid gap-4 sm:grid-cols-2", area.items.length !== 4 && "lg:grid-cols-3")}>
          {area.items.map((item, i) => {
            const section = page.sections[item.slug];
            return (
              <li key={item.slug} id={item.slug} className={cn(anchorTarget, "flex flex-col border border-border bg-card p-7")}>
                <span aria-hidden="true" className="tabular text-sm font-medium text-primary">{String(i + 1).padStart(2, "0")}</span>
                <h3 className="mt-4 text-xl font-semibold leading-snug"><NewBadgeTitle item={item} /></h3>
                {section ? <p className="mt-3 leading-relaxed text-muted-foreground">{section.text}</p> : null}
                {section?.links ? (
                  <p className="mt-auto flex flex-wrap gap-x-6 gap-y-2 pt-6">
                    {section.links.map((link) => <TextLink key={link.to} to={link.to}>{link.label}</TextLink>)}
                  </p>
                ) : null}
              </li>
            );
          })}
        </ul>
      </Section>

      <Section tone="white" className="border-t border-border">
        <SectionHeader title="Ako to vyzerá u klientov" action={<TextLink to="/referencie">Všetky prípadové štúdie</TextLink>} />
        <ProofCards proofs={page.proofs} cardClassName="bg-muted/50" />
      </Section>

      <Section tone="dark">
        <SectionHeader title="Ako spolupracujeme" />
        <ProcessSteps tone="dark" steps={page.steps.map((title) => ({ title }))} />
      </Section>

      <Section tone="white">
        <SectionHeader eyebrow="Celý ekosystém" title="Služby najlepšie fungujú v tíme" />
        <ServicesEcosystem current={area.slug} tone="light" />
      </Section>

      <FaqSection title={page.faqTitle} items={page.faq} />
      <CtaBand title="Začnime bezplatným auditom" lead="Ozveme sa do 24 hodín." />
    </>
  );
}

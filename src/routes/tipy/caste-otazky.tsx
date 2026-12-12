import { createFileRoute } from "@tanstack/react-router";
import { faqSchema, seo } from "@/lib/seo";
import { contact } from "@/content/site";
import { faqAll, faqTopics } from "@/content/faq";
import { ButtonLink, Section, SectionHeading } from "@/components/site/ui";
import { PageHero } from "@/components/site/PageHero";
import { FaqList } from "@/components/site/blocks";

export const Route = createFileRoute("/tipy/caste-otazky")({
  head: () => seo("Časté otázky o online marketingu", "Prehľadne a zrozumiteľne o PPC reklame, Googli, sociálnych sieťach, remarketingu aj meraní výsledkov.", { schema: [faqSchema(faqAll)] }),
  component: FaqPage,
});

function FaqPage() {
  return (
    <>
      <PageHero crumbs={[{ label: "Tipy", to: "/tipy" }, { label: "Časté otázky" }]} lines={["Časté otázky"]} highlight="o online marketingu" lead="Prehľadne a zrozumiteľne o PPC reklame, Googli, sociálnych sieťach, remarketingu aj meraní výsledkov. Ak tu odpoveď nenájdete, radi vám ju povieme osobne." />
      <Section>
        <div className="grid gap-12 lg:grid-cols-[260px_minmax(0,1fr)]">
          <nav aria-label="Témy" className="lg:sticky lg:top-28 lg:self-start">
            <p className="mb-4 text-sm font-semibold text-muted-foreground">Témy</p>
            <ul className="space-y-1">
              {faqTopics.map((t) => (
                <li key={t.k}><a href={`#${t.k}`} className="flex justify-between px-3 py-2 text-sm font-medium hover:bg-accent">{t.l}<span className="text-muted-foreground">{faqAll.filter((f) => f.topic === t.k).length}</span></a></li>
              ))}
            </ul>
          </nav>
          <div className="space-y-20">
            {faqTopics.map((t) => (
              <section key={t.k} id={t.k} className="scroll-mt-28">
                <SectionHeading className="mb-4">{t.l}</SectionHeading>
                <FaqList items={faqAll.filter((f) => f.topic === t.k)} defaultOpen={-1} />
              </section>
            ))}
          </div>
        </div>
      </Section>
      <Section tone="dark">
        <div className="flex flex-col gap-6 lg:flex-row lg:items-center lg:justify-between">
          <div><SectionHeading>Nenašli ste odpoveď?</SectionHeading><p className="mt-2 text-muted-foreground">Zavolajte nám alebo napíšte. Odpovieme vám do 24 hodín.</p></div>
          <div className="flex flex-wrap items-center gap-4"><a href={contact.phoneHref} className="text-xl font-semibold">{contact.phone}</a><ButtonLink to="/kontakt">Napíšte nám</ButtonLink></div>
        </div>
      </Section>
    </>
  );
}

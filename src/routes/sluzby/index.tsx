import { createFileRoute } from "@tanstack/react-router";
import { seo } from "@/lib/seo";
import { ButtonLink, Section, SectionHeader, SectionHeading } from "@/components/site/ui";
import { PageHero } from "@/components/site/PageHero";
import { CtaBand, QuoteCard, ServicesEcosystem } from "@/components/site/blocks";
import { clutchReviews } from "@/content/testimonials";

export const Route = createFileRoute("/sluzby/")({
  head: () => seo("Marketingové služby od stratégie po reklamu", "Marketingové služby v jednom tíme: stratégia, PPC reklama, video, weby, SEO a meranie. Ku každej službe výsledok konkrétneho klienta. Bezplatný audit."),
  component: () => (
    <>
      <PageHero
        crumbs={[{ label: "Služby" }]}
        lines={["Marketingové služby,"]}
        highlight="ktoré do seba zapadajú"
        lead="Naše marketingové služby nepredávame ako balíčky. Najprv pomenujeme, čo má marketing vašej firme priniesť, potom vyberieme kanály a zostavíme tím. Stratégiu, produkciu, reklamu aj meranie máte pod jednou strechou."
        actions={<><ButtonLink to="/kontakt" size="lg">Bezplatný marketingový audit</ButtonLink><p className="basis-full text-sm text-muted-foreground">Ozveme sa do 24 hodín.</p></>}
      />
      <Section tone="white">
        <SectionHeader eyebrow="Všetky služby" title="7 oblastí v 3 skupinách" />
        <ServicesEcosystem tone="light" detailed />
      </Section>
      <Section tone="soft">
        <div className="grid gap-12 lg:grid-cols-2 lg:items-center lg:gap-16">
          <div>
            <SectionHeading>Jeden tím namiesto piatich dodávateľov</SectionHeading>
            <p className="mt-5 max-w-xl text-pretty text-lg leading-relaxed text-muted-foreground">Keď reklamu robí jedna agentúra, web druhá a meranie nikto, výsledky sa strácajú medzi nimi. U nás kampaň, vstupnú stránku, video aj meranie robí jeden tím s jedným cieľom.</p>
          </div>
          <QuoteCard q={clutchReviews.range} className="sm:p-10 [&>blockquote]:text-2xl [&>blockquote]:leading-snug" />
        </div>
      </Section>
      <CtaBand title="Neviete, ktorú službu potrebujete?" lead="To je v poriadku. Na bezplatnom audite zistíme, kde vás marketing dnes brzdí, a navrhneme kombináciu, ktorá dáva zmysel pre váš rozpočet." />
    </>
  ),
});

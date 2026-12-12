import { createFileRoute, Link } from "@tanstack/react-router";
import { ArrowUpRight } from "lucide-react";
import { seo } from "@/lib/seo";
import { getLatestArticle } from "@/lib/articles.functions";
import { allAreas } from "@/content/site";
import { references } from "@/content/references";
import { ppcFaq } from "@/content/faq";
import { ButtonLink, Section, SectionHeader, TextLink } from "@/components/site/ui";
import { PageHero } from "@/components/site/PageHero";
import { CheckList, FaqSection, IndustriesGrid, ProcessSteps, ReferenceCard, ServicesEcosystem, ServiceTile, SolutionsExplorer, StatsRow, TipsTeaser, TrustBadges } from "@/components/site/blocks";
import { PpcCalculator } from "@/components/site/PpcCalculator";
import { ContactSection } from "@/components/site/ContactSection";

export const Route = createFileRoute("/sluzby/ppc-reklama")({
  head: () => seo("PPC reklama, ktorá sa vám vráti", "PPC reklama na Googli, Facebooku a Instagrame riadená podľa ROAS a reálnych objednávok. 1 166 % ROAS pre Annemarie Börlind. Bezplatný audit účtu."),
  loader: () => getLatestArticle(),
  component: Ppc,
});

const pains = [
  { q: "Reklama míňa peniaze, ale nepredáva", a: "Kampane nastavíme podľa marží a cieľovej návratnosti, nie podľa počtu kliknutí." },
  { q: "Neviem, ktorý kanál mi zarába", a: "Nastavíme presné meranie konverzií, takže uvidíte výsledok každého kanála." },
  { q: "Agentúra mi posiela len impresie a kliky", a: "Reportujeme objednávky, dopyty a tržby. Čísla, ktorým rozumie aj vedenie." },
  { q: "Reklamu riešim sám po večeroch", a: "Prevezmeme ju celú a vy dostanete jeden report mesačne." },
];
/** Chosen by slug so catalog reordering never changes which results this page shows. */
const ppcReferenceSlugs = ["ppc-reklamy-pre-x-bionic", "ppc-kampane-pre-eshop-s-prirodnou-kozmetikou", "generovanie-leadov-pre-markizy-sk"];
const tags: Record<string, string> = {
  "google-ads": "Vyhľadávanie · Shopping · Performance Max · YouTube",
  "meta-ads": "Kampane na predaj · Získavanie dopytov · Remarketing · Reels",
  "chatgpt-ads": "Nový reklamný kanál",
};
const descs: Record<string, string> = {
  "google-ads": "Buďte na prvých miestach, keď vás zákazníci hľadajú.",
  "meta-ads": "Oslovte správnych ľudí na Facebooku a Instagrame a získajte predaje aj nové dopyty.",
  "chatgpt-ads": "Pripravujeme aj reklamu v ChatGPT, keď bude na Slovensku dostupná.",
};

function Ppc() {
  const latestArticle = Route.useLoaderData();
  const area = allAreas.find((a) => a.slug === "ppc-reklama")!;
  const refs = ppcReferenceSlugs.flatMap((slug) => references.filter((r) => r.slug === slug));
  return (
    <>
      <PageHero
        crumbs={[{ label: "Služby", to: "/sluzby" }, { label: "PPC reklama" }]}
        eyebrow="PPC reklama"
        lines={["PPC reklama,"]}
        highlight="ktorá sa vám vráti"
        lead="PPC reklamu na Googli, Facebooku a Instagrame riadime podľa marže, ROAS a počtu dopytov. Každý mesiac uvidíte, koľko objednávok priniesla každá investovaná suma. Pripravujeme aj reklamu v ChatGPT, keď bude na Slovensku dostupná."
        actions={<><ButtonLink to="/kontakt" size="lg">Bezplatný audit PPC kampaní</ButtonLink><span className="text-sm text-muted-foreground">Ozveme sa do 24 hodín · Google Partner · 4,8 na Clutch</span></>}
        aside={<TrustBadges cursorGlow />}
      >
        <StatsRow cursorGlow stats={[
          { v: "1 166 %", l: "priemerný mesačný ROAS (Annemarie Börlind)" },
          { v: "+440 %", l: "nákupov z PPC (X-BIONIC)" },
          { v: "190+", l: "dopytov mesačne (Markízy)" },
        ]} />
      </PageHero>

      <Section>
        <SectionHeader eyebrow="Čo pre vás spravujeme" title="PPC reklama na Googli, sociálnych sieťach aj v AI" lead="Kanály plánujeme spolu, aby sa navzájom posilňovali a rozpočet išiel tam, kde prináša najviac." />
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {area.items.map((i) => <ServiceTile key={i.slug} item={{ ...i, desc: descs[i.slug] ?? i.desc ?? "", tags: tags[i.slug] ?? "" }} />)}
        </div>
      </Section>

      <SolutionsExplorer title="Čo chcete dosiahnuť?" lead="PPC reklama je väčšinou jedna časť riešenia. Vyberte svoj cieľ a ukážeme vám, ako ho spojíme s ďalšími službami." />

      <Section tone="surface">
        <SectionHeader eyebrow="Odvetvia" title="Riešenia podľa odvetvia" />
        <IndustriesGrid compact />
      </Section>

      <Section tone="dark">
        <SectionHeader eyebrow="Poznáte to?" title="Platíte za reklamu, ale nevidíte výsledky" lead="S týmito situáciami k nám klienti prichádzajú najčastejšie. Všetky sa dajú vyriešiť." />
        <div className="grid gap-4 md:grid-cols-2">
          {pains.map((p) => (
            <div key={p.q} className="border border-border bg-card/50 p-7">
              <p className="text-xl font-semibold">„{p.q}“</p>
              <p className="mt-4 flex gap-3 text-muted-foreground"><span className="mt-2.5 h-px w-5 shrink-0 bg-primary" />{p.a}</p>
            </div>
          ))}
        </div>
      </Section>

      <Section>
        <SectionHeader eyebrow="Ako spolupracujeme" title="Ako prebieha správa PPC kampaní" />
        <ProcessSteps steps={[
          { title: "Audit a ciele", text: "Prejdeme vaše účty, web a konkurenciu. Pomenujeme ciele a KPI." },
          { title: "Stratégia a meranie", text: "Navrhneme kanály, rozpočty a nastavíme presné meranie konverzií." },
          { title: "Spustenie kampaní", text: "Pripravíme reklamy, publiká a kreatívy a kampane spustíme." },
          { title: "Optimalizácia a reporting", text: "Kampane priebežne ladíme a pravidelne vám reportujeme výsledky." },
        ]} />
      </Section>

      <Section tone="white" className="border-t border-border">
        <SectionHeader eyebrow="Referencie z PPC" title="Výsledky PPC reklamy pre našich klientov" action={<TextLink to="/referencie">Všetky PPC referencie</TextLink>} />
        <div className="grid gap-6 md:grid-cols-3">{refs.map((r) => <ReferenceCard key={r.slug} r={r} />)}</div>
      </Section>

      <Section>
        <SectionHeader eyebrow="Kalkulačka" title="Koľko stojí PPC reklama a čo vám prinesie?" className="mb-10 sm:mb-10" />
        <div className="grid items-stretch gap-6 lg:grid-cols-[minmax(0,1fr)_380px]">
          <PpcCalculator />
          <div className="flex flex-col bg-muted/50 p-8 text-foreground sm:p-10 lg:p-8">
            <p className="eyebrow text-muted-foreground">Cena</p>
            <p className="mt-3 text-2xl font-semibold">Správa PPC kampaní</p>
            <p className="mt-2 leading-relaxed text-muted-foreground">Cenu pripravíme na mieru po bezplatnom audite.</p>
            <CheckList className="mt-8 flex-1 text-sm" items={["Úvodný audit účtov zdarma", "Nastavenie presného merania konverzií", "Pravidelný report s tržbami", "Jeden špecialista pre váš účet", "Účty a dáta zostávajú vaše"]} />
            <ButtonLink to="/kontakt" className="mt-8 w-full">Bezplatný marketingový audit</ButtonLink>
          </div>
        </div>
      </Section>

      <Section tone="white">
        <SectionHeader eyebrow="Celý ekosystém" title="Reklama najlepšie funguje v tíme" />
        <ServicesEcosystem current="ppc-reklama" tone="light" />
      </Section>

      <TipsTeaser title="Tipy a návody k PPC reklame" article={latestArticle} />
      <FaqSection title="Časté otázky o PPC reklame" items={ppcFaq} />
      <ContactSection title="Pozrieme sa na vaše kampane zadarmo" lead="Pošlite adresu webu a do 24 hodín sa ozveme s termínom auditu." variant="short" />
    </>
  );
}

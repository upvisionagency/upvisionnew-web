import { createFileRoute } from "@tanstack/react-router";
import { seo } from "@/lib/seo";
import { ButtonLink, Section, SectionHeader } from "@/components/site/ui";
import { PageHero } from "@/components/site/PageHero";
import { CtaBand, IndustriesGrid, SolutionsExplorer } from "@/components/site/blocks";

export const Route = createFileRoute("/riesenia/")({
  head: () => seo("Online marketingová stratégia podľa vášho cieľa", "Online marketingová stratégia podľa toho, čo potrebujete: viac predajov, viac dopytov, silnejšia značka. Výsledky klientov a bezplatný audit."),
  component: () => (
    <>
      <PageHero crumbs={[{ label: "Riešenia" }]} lines={["Vy poviete cieľ,"]} highlight="my postavíme cestu" lead="Online marketingová stratégia u nás začína otázkou, čo má marketing vašej firme priniesť. Podľa toho vyberieme kanály, nastavíme procesy a zostavíme tím. Žiadne univerzálne balíčky." actions={<ButtonLink to="/kontakt" size="lg">Bezplatný marketingový audit</ButtonLink>} />
      <SolutionsExplorer showAllLink={false} eyebrow="Podľa cieľa" title="Čo chcete dosiahnuť?" lead="Vyberte cieľ a ukážeme vám, ako ho spojíme so službami." />
      <Section tone="surface">
        <SectionHeader eyebrow="Podľa odvetvia" title="Vaše odvetvie poznáme zvnútra" />
        <IndustriesGrid compact />
      </Section>
      <CtaBand title="Váš cieľ tu nie je?" lead="Napíšte nám, čo má marketing priniesť. Do 24 hodín sa ozveme a na bezplatnom audite navrhneme cestu." />
    </>
  ),
});

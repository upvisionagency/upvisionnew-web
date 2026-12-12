import { createFileRoute } from "@tanstack/react-router";
import { seo } from "@/lib/seo";
import { media } from "@/lib/media";
import { team } from "@/content/site";
import { ButtonLink, Eyebrow, Section, SectionHeader, SectionHeading } from "@/components/site/ui";
import { PageHero } from "@/components/site/PageHero";
import { CtaBand, StatsRow, TrustBadges } from "@/components/site/blocks";
import { responsive } from "@/lib/image";

export const Route = createFileRoute("/o-nas")({
  head: () => seo("Marketingová agentúra Senica a Bratislava", "Marketingová agentúra zo Senice a Bratislavy, na trhu od roku 2015. Google Partner, klienti ako Deutsche Telekom a Syngenta. Priamy kontakt so zakladateľom."),
  component: About,
});

const principles = [
  { t: "Začíname cieľom, nie službou.", d: "Najprv pomenujeme, čo má marketing priniesť." },
  { t: "Meriame v eurách.", d: "Objednávky, dopyty a tržby, nie impresie." },
  { t: "Účty a dáta sú vaše.", d: "Reklamné účty, GA4 aj web zostávajú na vašej firme." },
  { t: "Jeden tím na všetko.", d: "Marketing aj vývoj robí jeden tím, takže reklama, web a dáta fungujú ako jeden systém." },
];

function About() {
  return (
    <>
      <PageHero
        crumbs={[{ label: "O nás" }]}
        lines={["Veľké značky, malý tím,"]}
        highlight="priamy kontakt"
        lead="UPVISION je online marketingová a IT agentúra z Bratislavy a Senice, ktorá funguje od roku 2015. Firmám na Slovensku, v Česku a Chorvátsku spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e-shopy, robíme SEO a nasadzujeme AI riešenia. Marketing aj vývoj robí jeden tím, takže reklama, web a dáta fungujú ako jeden systém."
        actions={<><ButtonLink to="/kontakt" size="lg">Bezplatný marketingový audit</ButtonLink><ButtonLink to="/o-nas" hash="tim" variant="outline" size="lg" icon={false}>Spoznajte náš tím</ButtonLink></>}
        aside={<TrustBadges cursorGlow />}
      >
        <StatsRow cursorGlow stats={[
          { v: "2015", l: "na trhu od roku" },
          { v: "SK · CZ · HR", l: "klienti v troch krajinách" },
          { v: "1 166 %", l: "priemerný mesačný ROAS pre Annemarie Börlind" },
          { v: "4,8", l: "hodnotenie na Clutch" },
        ]} />
      </PageHero>
      <Section tone="dark" id="tim">
        <SectionHeader eyebrow="Tím" title="Ľudia, ktorí stoja za výsledkami" lead="Marketingoví špecialisti, PPC špecialisti, grafik, kameraman a programátori pod jednou strechou. Každý projekt má tím zostavený podľa toho, čo potrebuje, a jedného človeka, ktorý zaň zodpovedá." />
        <div className="grid grid-cols-2 gap-x-5 gap-y-10 md:grid-cols-4">
          {team.map((t) => (
            <figure key={t.name} className="group">
              <div className="overflow-hidden bg-card"><img {...responsive(media(t.file), "(min-width: 1024px) 33vw, (min-width: 640px) 50vw, 100vw", 828)} alt={t.name} decoding="async" loading="lazy" className="aspect-[4/5] w-full object-cover grayscale transition-all duration-500 group-hover:scale-105 group-hover:grayscale-0" /></div>
              <figcaption className="mt-4"><p className="font-semibold">{t.name}</p><p className="text-sm text-muted-foreground">{t.role}</p></figcaption>
            </figure>
          ))}
        </div>
      </Section>
      <Section>
        <SectionHeader eyebrow="Náš príbeh" title="Za každým projektom stojí zakladateľ" className="mb-6 sm:mb-6" />
        <div className="grid gap-8 lg:grid-cols-2 lg:gap-14">
          <p className="text-lg leading-relaxed text-muted-foreground">Ján Májek založil UPVISION v roku 2015 a dodnes osobne vedie stratégiu pre klientov. Online marketingu sa venujeme od roku 2015 a máme za sebou projekty pre X-BIONIC, Schweppes a Deutsche Telekom Services Europe Slovakia. Keď s nami začnete spolupracovať, máte na neho priamy kontakt.</p>
          <figure className="bg-card p-6 sm:p-8">
            <blockquote className="text-xl font-medium leading-snug sm:text-2xl">„Staráme sa o projekty klientov s rovnakou vášňou ako o vlastnú firmu. Nech ide o jednorazovú kampaň alebo dlhodobú spoluprácu, každý projekt má jasné a merateľné ciele.“</blockquote>
            <figcaption className="mt-4 text-sm text-muted-foreground">Ján Májek, zakladateľ UPVISION</figcaption>
          </figure>
        </div>
      </Section>
      <Section tone="white">
        <SectionHeader title="Ako pracujeme" />
        <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
          {principles.map((p) => (
            <div key={p.t} className="bg-muted/50 p-7">
              <h3 className="text-xl font-semibold leading-snug">{p.t}</h3>
              <p className="mt-3 leading-relaxed text-muted-foreground">{p.d}</p>
            </div>
          ))}
        </div>
      </Section>
      <Section tone="surface" id="kariera">
        <div className="grid items-center gap-8 lg:grid-cols-[minmax(0,1fr)_auto]">
          <div>
            <Eyebrow>Kariéra</Eyebrow>
            <SectionHeading className="mt-2">Chcete robiť marketing, ktorý má výsledky?</SectionHeading>
            <p className="mt-3 text-muted-foreground">Hľadáme ľudí, ktorí sa nevzdávajú pri prvom probléme a radi sa učia nové veci.</p>
          </div>
          <ButtonLink to="/kontakt" className="justify-self-start shadow-none hover:shadow-none lg:justify-self-end">Napíšte nám</ButtonLink>
        </div>
      </Section>
      <CtaBand title="Spoznajme sa osobne" lead="Kancelária Hurbanova 40, Senica, alebo online. Prvé stretnutie je bezplatný audit vášho marketingu." />
    </>
  );
}

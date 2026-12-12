import { ArrowUpRight, Clapperboard, Handshake, Inbox, Layers, ShoppingCart, TrendingUp, Users } from "lucide-react";
import { clutchReviews } from "@/content/testimonials";
import { createFileRoute, Link } from "@tanstack/react-router";
import { seo } from "@/lib/seo";
import { getLatestArticle } from "@/lib/articles.functions";
import { homeReferences, homeVideos } from "@/content/references";
import { AnimatedNumber, ButtonLink, Container, DisplayTitle, Eyebrow, QuietLink, Section, SectionHeader, SectionHeading, TextLink } from "@/components/site/ui";
import { IndustriesGrid, LogoMarquee, ProcessSteps, QuoteBlock, ServicesEcosystem, SolutionsExplorer, StatsRow, TipsTeaser, TrustBadges, VideoGrid } from "@/components/site/blocks";
import { ReferenceShowcase } from "@/components/site/ReferenceShowcase";
import { LeadForm } from "@/components/site/forms";
import { HomeHeroVideo } from "@/components/site/HomeHeroVideo";
import { OfficeMap } from "@/components/site/OfficeMap";

export const Route = createFileRoute("/")({
  head: () => seo("Online marketingová agentúra s výsledkami", "Online marketingová agentúra UPVISION: stratégia, reklamy, video a meranie v jednom tíme. ROAS 1 166 % pre e-shop. Bezplatný audit, ozveme sa do 24 hodín."),
  loader: () => getLatestArticle(),
  component: Home,
});

const reasons = [
  { icon: TrendingUp, title: "Výsledky v objednávkach, nie v klikoch", text: "Kampane riadime podľa ROAS, PNO a počtu dopytov. V reporte vidíte, čo vám priniesla každá investovaná suma." },
  { icon: Clapperboard, title: "Video, ktoré si ľudia pozrú", text: "Reels a video reklamy natáčame a strihame sami. Celkový dosah 12 videí: 1 136 834." },
  { icon: Handshake, title: "Korporátna skúsenosť, priamy kontakt", text: "Robili sme pre Deutsche Telekom aj Syngentu, no s vaším projektom hovoríte priamo so zakladateľom Jánom Májekom." },
  { icon: Layers, title: "Marketing aj vývoj v jednom tíme", text: "Reklamu, web aj meranie robí ten istý tím, takže reklama, web a dáta fungujú ako jeden systém." },
];

const auditPoints = [
  { lead: "Stratégia:", text: "komu predávate, s akým odkazom a ako sa odlišujete" },
  { lead: "Kanály a rozpočet:", text: "Google Ads, Meta, SEO, video. Ktoré zarábajú a ktoré len míňajú" },
  { lead: "Meranie:", text: "či GA4 a reklamné účty správne zapíšu objednávky a dopyty" },
  { lead: "Proces od dopytu k obchodu:", text: "kam dopyty padajú a ako rýchlo sa obchod ozve" },
  { lead: "Web:", text: "či z návštevy spraví objednávku alebo dopyt" },
];

const homeSteps = [
  { title: "Do 24 hodín sa ozveme", text: "a dohodneme krátky hovor." },
  { title: "Pozrieme sa na vaše čísla", text: "Účty, web a meranie." },
  { title: "Navrhneme riešenie a cenu", text: "Ponuku pošleme až keď je jasné, čo vám prinesie." },
  { title: "Spustíme a meriame", text: "Výsledky vám pravidelne reportujeme v eurách." },
];

const testimonials = [clutchReviews.leads, clutchReviews.demand, clutchReviews.promises];

function Home() {
  const latestArticle = Route.useLoaderData();
  return (
    <>
      <section className="dark relative isolate overflow-hidden bg-background text-foreground">
        <HomeHeroVideo />
        <Container className="relative pb-16 pt-12 sm:pt-16">
          <DisplayTitle animated lines={["Online marketingová agentúra,"]} highlight="ktorá predáva." className="animate-rise" />
          <div className="mt-10 grid gap-10 lg:grid-cols-[minmax(0,1.15fr)_minmax(0,1fr)] lg:gap-20">
            <div className="animate-rise [animation-delay:100ms]">
              <p className="text-pretty text-lg leading-relaxed text-muted-foreground lg:text-xl">
                UPVISION je online marketingová a IT agentúra z Bratislavy a Senice, ktorá funguje od roku 2015. Firmám na Slovensku, v Česku a Chorvátsku spravujeme Google Ads a Meta Ads, sociálne siete, tvoríme weby a e-shopy, robíme SEO a nasadzujeme AI riešenia. <span className="text-foreground">Marketing aj vývoj robí jeden tím</span>, takže reklama, web a dáta fungujú ako jeden systém.
              </p>
              <div className="mt-10 flex flex-wrap items-center gap-x-6 gap-y-4">
                <ButtonLink to="/" hash="audit" size="lg">Bezplatný marketingový audit</ButtonLink>
                <QuietLink to="/referencie">Pozrieť výsledky klientov</QuietLink>
              </div>
              <p className="mt-4 text-sm text-muted-foreground">Ozveme sa do 24 hodín. Bez záväzkov.</p>
            </div>
            <TrustBadges cursorGlow className="animate-rise self-end [animation-delay:200ms]" />
          </div>
          <StatsRow cursorGlow className="mt-20" stats={[
            { v: "1 166 %", l: "priemerný mesačný ROAS pre e-shop Annemarie Börlind", icon: TrendingUp },
            { v: "190+", l: "dopytov mesačne pre Markízy", icon: Inbox },
            { v: "440 %", l: "nárast nákupov z PPC pre X-BIONIC", icon: ShoppingCart },
            { v: "1 136 834", l: "celkový dosah 12 videí", icon: Users },
          ]} />
          <p className="mt-6 text-pretty text-sm leading-relaxed text-muted-foreground">Bratislava a Senica · od roku 2015 · Slovensko, Česko, Chorvátsko · Google Partner · marketing aj vývoj v jednom tíme</p>
        </Container>
        <LogoMarquee glass />
      </section>

      <Section tone="dark">
        <SectionHeader eyebrow="Referencie" title="Výsledky, ktoré vieme ukázať aj s menom klienta" lead="Každé číslo na tomto webe pochádza z kampane, ktorú sme sami nastavili a riadime. Žiadne priemery za celú agentúru." action={<TextLink to="/referencie">Všetky prípadové štúdie</TextLink>} />
        <ReferenceShowcase items={homeReferences} />
      </Section>

      <Section tone="light">
        <SectionHeader eyebrow="Prečo UPVISION" title="Prečo si nás vyberajú veľké značky aj rodinné firmy" lead="Ako online marketingová agentúra za vás prevezmeme celý marketing: stratégiu, výber kanálov, procesy medzi marketingom a obchodom, produkciu aj reklamy. Vy sledujete jedno číslo: koľko objednávok a dopytov marketing priniesol." />
        <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
          {reasons.map(({ icon: Icon, title, text }) => (
            <div key={title} className="bg-card p-7">
              <Icon aria-hidden="true" className="size-5 text-primary" />
              <h3 className="mt-5 text-xl font-semibold leading-snug">{title}</h3>
              <p className="mt-3 text-sm leading-relaxed text-muted-foreground">{text}</p>
            </div>
          ))}
        </div>
        <h3 className="mb-8 mt-16 text-2xl font-semibold sm:mt-20 sm:text-3xl">S kým spolupracujeme</h3>
        <div className="grid gap-3 lg:grid-cols-2">
          <div className="dark flex flex-col items-start bg-background p-7 text-foreground sm:p-10">
            <Eyebrow>Majitelia a konatelia firiem</Eyebrow>
            <p className="mt-5 text-pretty text-2xl font-semibold leading-snug">Marketing vám berie čas aj peniaze a nevidíte, čo prináša.</p>
            <p className="mb-8 mt-4 text-pretty leading-relaxed text-muted-foreground">Jeden tím namiesto piatich dodávateľov: stratégia, kanály, produkcia, reklamy a nastavené procesy. Jeden mesačný report v eurách.</p>
            <div className="mt-auto flex flex-wrap items-center gap-x-6 gap-y-2">
              <ButtonLink to="/" hash="audit">Bezplatný marketingový audit</ButtonLink>
              <Link to="/riesenia/kompletny-marketing-na-kluc" className="group inline-flex min-h-12 items-center gap-2 text-sm font-semibold underline decoration-border underline-offset-4 transition-colors hover:decoration-foreground focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring">
                Ako funguje kompletný marketing na kľúč
                <ArrowUpRight aria-hidden="true" className="size-4 text-primary" />
              </Link>
            </div>
          </div>
          <div className="flex flex-col items-start bg-card p-7 sm:p-10">
            <Eyebrow>Marketingoví riaditelia</Eyebrow>
            <p className="mt-5 text-pretty text-2xl font-semibold leading-snug">Máte stratégiu, chýbajú ruky, produkcia a čísla pre vedenie.</p>
            <p className="mb-8 mt-4 text-pretty leading-relaxed text-muted-foreground">Výkonnostný tím pre PPC, video a web, ktorý pracuje podľa vašej stratégie. Reporty, ktoré obhájite pred vedením.</p>
            <Link to="/pre-marketingovych-riaditelov" className="group mt-auto inline-flex min-h-12 items-center gap-2 text-sm font-semibold underline decoration-border underline-offset-4 transition-colors hover:decoration-foreground focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring">
              Dohodnúť hovor so špecialistom
              <ArrowUpRight aria-hidden="true" className="size-4 text-primary" />
            </Link>
          </div>
        </div>
      </Section>

      <Section tone="white">
        <SectionHeader eyebrow="Služby" title="Čo pre vás urobí naša online marketingová agentúra" lead="Začíname tým, čo potrebujete dosiahnuť. Služby potom skladáme tak, aby sa navzájom posilňovali." action={<TextLink to="/sluzby">Všetky služby</TextLink>} />
        <ServicesEcosystem tone="light" />
      </Section>

      <SolutionsExplorer title={<>S čím vám pomôžeme? Vy poviete cieľ, <span className="text-primary">my postavíme cestu.</span></>} lead="Žiadne univerzálne balíčky. Každé riešenie skladáme podľa toho, čo má vašej firme priniesť." />

      <Section tone="surface">
        <div className="grid gap-12 lg:grid-cols-[340px_minmax(0,1fr)]">
          <div className="lg:sticky lg:top-28 lg:self-start">
            <SectionHeader eyebrow="Odvetvia" title="Vaše odvetvie poznáme zvnútra" lead="V týchto oblastiach máme najviac skúseností a výsledkov. Kliknite na svoje odvetvie a pripravíme vám návrh na mieru." className="mb-8 sm:mb-8 lg:grid-cols-1" />
            <ButtonLink to="/" hash="audit">Bezplatný marketingový audit</ButtonLink>
            <p className="mt-4 text-sm text-muted-foreground">Vaše odvetvie tu nie je? <QuietLink to="/kontakt">Napíšte nám aj tak.</QuietLink></p>
          </div>
          <IndustriesGrid />
        </div>
      </Section>

      <QuoteBlock quotes={testimonials} clutchSummary />

      <Section tone="light">
        <SectionHeader eyebrow="Ako spolupracujeme" title="Od prvého telefonátu k spusteným kampaniam" />
        <ProcessSteps steps={homeSteps} />
      </Section>

      <Section tone="deep">
        <SectionHeader eyebrow="Video reklamy a Reels" title={<>Videá, ktoré si ľudia naozaj pozrú. Celkový dosah 12 videí: <AnimatedNumber value="1 136 834" className="text-primary" /></>} action={<TextLink to="/reklamy">Všetky video reklamy</TextLink>} />
        <VideoGrid videos={homeVideos} />
      </Section>

      <TipsTeaser title="Tipy na online marketing z našej praxe" article={latestArticle} />

      <Section tone="dark" id="audit" className="scroll-mt-20">
        <div className="grid gap-12 lg:grid-cols-[minmax(0,0.95fr)_minmax(0,1.05fr)] lg:gap-16">
          <div>
            <Eyebrow className="mb-6">Zadarmo</Eyebrow>
            <SectionHeading>Bezplatný marketingový audit vašej firmy</SectionHeading>
            <p className="mt-5 text-pretty text-lg leading-relaxed text-muted-foreground">Prejdeme váš marketing od stratégie po poslednú reklamu a ukážeme vám, kde strácate peniaze a dopyty. Na stretnutí dostanete zoznam konkrétnych krokov zoradených podľa dopadu. Audit robí senior špecialista spolu so zakladateľom, nie automat.</p>
            <ol className="mt-10 grid gap-3">
              {auditPoints.map((point, index) => (
                <li key={point.lead} className="grid grid-cols-[auto_minmax(0,1fr)] gap-4 bg-muted/50 p-4">
                  <span aria-hidden="true" className="tabular text-sm font-semibold text-primary">{String(index + 1).padStart(2, "0")}</span>
                  <span className="text-pretty leading-relaxed text-muted-foreground"><strong className="font-semibold text-foreground">{point.lead}</strong> {point.text}</span>
                </li>
              ))}
            </ol>
            <p className="mt-8 text-pretty text-sm leading-relaxed text-muted-foreground">Termín stretnutia dohodneme pri prvom telefonáte, osobne v Senici alebo online.</p>
          </div>
          <div className="self-start bg-muted/50 p-6 sm:p-10">
            <h3 className="mb-8 text-2xl font-semibold sm:text-3xl">Chcem bezplatný audit</h3>
            <LeadForm variant="audit" submitLabel="Chcem bezplatný audit" note="Ozveme sa do 24 hodín. Do účtov nič nemeníme bez vášho súhlasu." />
          </div>
        </div>
      </Section>
      <OfficeMap />
    </>
  );
}

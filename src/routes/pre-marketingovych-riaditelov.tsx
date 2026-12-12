import { createFileRoute, Link } from "@tanstack/react-router";
import { ArrowUpRight } from "lucide-react";
import { seo } from "@/lib/seo";
import { ButtonLink, Section, SectionHeader } from "@/components/site/ui";
import { PageHero } from "@/components/site/PageHero";
import { CheckList, LogoMarquee } from "@/components/site/blocks";
import { ContactSection } from "@/components/site/ContactSection";

const title = "Outsourcing marketingu pre marketingové tímy";
const description = "Outsourcing marketingu pre marketingových riaditeľov: PPC, video a weby podľa vašej stratégie a reporty pre vedenie. Robili sme pre Deutsche Telekom aj Syngentu.";
const url = "https://upvisionnew.lovable.app/pre-marketingovych-riaditelov";

export const Route = createFileRoute("/pre-marketingovych-riaditelov")({
  head: () => {
    const head = seo(title, description);
    return { meta: [...head.meta, { property: "og:url", content: url }], links: [{ rel: "canonical", href: url }] };
  },
  component: MarketingDirectors,
});

const pains = [
  "Mám plán kampaní, ale nemám kto ho spraviť.",
  "Vedenie chce čísla, ja mám impresie a kliky.",
  "Produkcia videa trvá týždne a cez tri dodávateľov.",
  "Agentúra má na nás junior account manažéra.",
];

/** `ref` is the slug of the case study that backs the proof, when one exists. */
const deliverables: { need: string; work: string; proof: string; ref?: string }[] = [
  { need: "Výkon v PPC", work: "Správa Google Ads a Meta Ads podľa vašich KPI", proof: "+440 % nákupov pre X-BIONIC", ref: "ppc-reklamy-pre-x-bionic" },
  { need: "Rýchlu produkciu", work: "Foto, video a Reels vlastným tímom", proof: "Celkový dosah 12 videí: 1 136 834" },
  { need: "Spoľahlivý web a integrácie", work: "Weby a API prepojenia na CRM a HR systémy", proof: "Kariérny web s API na Datacruit pre DTSE", ref: "webova-platforma-s-integraciou-hr-systemu-pre-dtse" },
  { need: "Čísla pre vedenie", work: "Meranie v GA4 a dashboard v Looker Studio s ROAS, PNO a tržbami", proof: "Dashboard pre X-BIONIC", ref: "ppc-reklamy-pre-x-bionic" },
  { need: "Obsah a sociálne siete", work: "Obsahový plán, správa a reklama", proof: "6,5 mil.+ impresií ročne pre Syngentu", ref: "sprava-socials-pre-svetoveho-producenta-pripravkov-na-ochranu-rastlin" },
];

const cooperation = [
  "Prevezmeme brief a KPI, nie stratégiu. Rozhodnutia zostávajú u vás.",
  "Jeden senior kontakt a priama linka na zakladateľa Jána Májeka.",
  "Reporty vo vašom formáte, pripravené tak, aby ste ich mohli poslať vedeniu.",
  "Účty a dáta sú vaše od prvého dňa.",
  "Pracujeme podľa vašich brand manuálov a schvaľovacích procesov.",
];

const columns = ["Čo potrebujete", "Čo robíme", "Dôkaz"];
const rowGrid = "grid gap-x-8 gap-y-4 lg:grid-cols-[minmax(0,0.8fr)_minmax(0,1.2fr)_minmax(0,1fr)] lg:items-center";
const cellLabel = "mb-1 text-sm text-muted-foreground lg:hidden";

function MarketingDirectors() {
  return (
    <>
      <PageHero
        crumbs={[{ label: "Pre marketingových riaditeľov" }]}
        lines={["Stratégiu máte."]}
        highlight="My dodáme výkon."
        lead="Outsourcing marketingu pre marketingových riaditeľov, ktorým chýbajú ruky, produkcia alebo čísla pre vedenie. PPC, video a weby robíme podľa vašej stratégie a vašich brand manuálov. Vy dostanete výsledky, ktoré obhájite pred predstavenstvom."
        actions={<><ButtonLink to="/pre-marketingovych-riaditelov" hash="hovor" size="lg">Dohodnúť hovor so špecialistom</ButtonLink><p className="basis-full text-sm text-muted-foreground">Ozveme sa do 24 hodín.</p></>}
      />
      <LogoMarquee />

      <Section tone="white">
        <SectionHeader title="Poznáte to?" />
        <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
          {pains.map((pain) => (
            <blockquote key={pain} className="bg-muted/50 p-7 text-pretty text-xl font-semibold leading-snug">„{pain}“</blockquote>
          ))}
        </div>
      </Section>

      <Section tone="surface">
        <SectionHeader title="Čo dostanete" />
        <div className={`${rowGrid} hidden px-7 pb-4 text-sm text-muted-foreground lg:grid`} aria-hidden="true">
          {columns.map((column) => <p key={column}>{column}</p>)}
        </div>
        <ul className="grid gap-3">
          {deliverables.map((row) => (
            <li key={row.need} className={`${rowGrid} bg-card p-7`}>
              <div><p className={cellLabel}>{columns[0]}</p><h3 className="text-xl font-semibold leading-snug">{row.need}</h3></div>
              <div><p className={cellLabel}>{columns[1]}</p><p className="leading-relaxed text-muted-foreground">{row.work}</p></div>
              <div>
                <p className={cellLabel}>{columns[2]}</p>
                {row.ref
                  ? <Link to="/referencia/$slug" params={{ slug: row.ref }} className="group inline-flex items-start gap-2 font-semibold text-primary underline decoration-transparent underline-offset-4 transition-colors hover:decoration-primary focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring">{row.proof}<ArrowUpRight aria-hidden="true" className="mt-1 size-4 shrink-0" /></Link>
                  : <p className="font-semibold text-primary">{row.proof}</p>}
              </div>
            </li>
          ))}
        </ul>
      </Section>

      <Section tone="dark">
        <SectionHeader title="Ako spolupracujeme s marketingovým tímom" />
        <CheckList items={cooperation} className="max-w-3xl text-lg leading-relaxed" />
      </Section>

      <ContactSection
        id="hovor"
        title="Potrebujete posilu pre váš marketingový tím?"
        lead="Napíšte, čo práve riešite. Do 24 hodín sa ozveme a na 30-minútovom hovore navrhneme, ako vám pomôžeme. Ak chcete, začneme bezplatným auditom PPC alebo merania."
        submitLabel="Dohodnúť hovor so špecialistom"
      />
    </>
  );
}

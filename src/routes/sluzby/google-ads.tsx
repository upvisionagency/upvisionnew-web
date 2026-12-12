import { createFileRoute, Link } from "@tanstack/react-router";
import { BarChart3, FileText, Gauge, Search, Target, UserRound } from "lucide-react";
import { seo } from "@/lib/seo";
import { googleAdsFaq } from "@/content/faq";
import { ButtonLink, Section, SectionHeader, SectionHeading } from "@/components/site/ui";
import { PageHero } from "@/components/site/PageHero";
import { CheckList, CtaBand, FaqSection, RelatedCards, StatsRow, TrustBadges } from "@/components/site/blocks";

export const Route = createFileRoute("/sluzby/google-ads")({
  head: () => seo("Google Ads správa kampaní s výsledkami", "Správa Google Ads: vyhľadávanie, Shopping, Performance Max a YouTube. Google Partner. Bezplatný audit Google Ads a merania, ozveme sa do 24 hodín."),
  component: GoogleAds,
});

const types = [
  { t: "Vyhľadávanie", d: "Textové reklamy pri výsledkoch Googlu presne vtedy, keď niekto hľadá vašu službu alebo produkt." },
  { t: "Nákupy (Shopping)", d: "Produkty s cenou a fotkou priamo vo výsledkoch. Nevyhnutnosť pre každý e-shop." },
  { t: "Performance Max", d: "Jedna kampaň naprieč Googlom, YouTube, Gmailom aj mapami, riadená podľa vašich cieľov." },
  { t: "YouTube", d: "Video reklamy, ktoré budujú povedomie a pripomínajú značku ľuďom, ktorí sa už zaujímali." },
  { t: "Remarketing", d: "Oslovíme ľudí, ktorí boli na webe, ale nenakúpili. Najlacnejšie predaje sú od tých, čo vás už poznajú." },
  { t: "Lokálne kampane", d: "Reklama v mapách a pri hľadaní „v okolí“ pre firmy, ktoré obsluhujú konkrétny región." },
];
const includes = [
  { i: Search, t: "Audit účtu zdarma", d: "Pred začatím vám ukážeme, kde dnes unikajú peniaze." },
  { i: Target, t: "Presné meranie konverzií", d: "Nastavíme, aby ste videli objednávky a dopyty, nielen kliknutia." },
  { i: BarChart3, t: "Kampane podľa marží", d: "Rozpočet ide tam, kde sa vracia najviac." },
  { i: Gauge, t: "Priebežná optimalizácia", d: "Kampane ladíme pravidelne, nie raz za štvrťrok." },
  { i: FileText, t: "Zrozumiteľný report", d: "Pravidelne vidíte tržby, dopyty a ďalšie kroky." },
  { i: UserRound, t: "Jeden špecialista", d: "Človek, ktorý pozná vašu firmu a odpovedá na otázky." },
];
const auditChecks = [
  "Štruktúra kampaní a kľúčové slová, na ktoré platíte zbytočne",
  "Meranie konverzií v Google Ads a GA4",
  "Nastavenie Performance Max a Shopping kampaní",
  "Odhad, koľko rozpočtu dnes odchádza bez výsledku",
];

function GoogleAds() {
  return (
    <>
      <PageHero
        crumbs={[{ label: "Služby", to: "/sluzby" }, { label: "PPC reklama", to: "/sluzby/ppc-reklama" }, { label: "Google Ads" }]}
        eyebrow="PPC reklama · Google Ads"
        lines={["Google Ads: buďte prví,"]}
        highlight="keď vás zákazníci hľadajú"
        lead="Ako certifikovaný Google Partner spravujeme Google Ads kampane vo vyhľadávaní, Shoppingu, Performance Max aj na YouTube. Rozpočet posielame tam, kde prináša objednávky, nie tam, kde prináša kliky."
        actions={<><ButtonLink to="/kontakt" size="lg">Bezplatný audit Google Ads a merania</ButtonLink><p className="basis-full text-sm text-muted-foreground">Ozveme sa do 24 hodín.</p></>}
        aside={<TrustBadges cursorGlow />}
      >
        <StatsRow cursorGlow stats={[
          { v: "+31 %", l: "konverzií pre chirurgické centrum Proktovena" },
          { v: "21 500+", l: "objednávok pre Annemarie Börlind", ref: "ppc-kampane-pre-eshop-s-prirodnou-kozmetikou" },
          { v: "30+", l: "kontaktov mesačne pre OKMONT" },
        ]} />
      </PageHero>
      <Section>
        <SectionHeader eyebrow="Čo spravujeme" title="Typy kampaní v Google Ads, ktoré spravujeme" lead="Nespúšťame všetko naraz. Vyberieme kombináciu, ktorá sa najrýchlejšie vráti práve vašej firme." />
        <div className="grid gap-px overflow-hidden border border-border bg-border sm:grid-cols-2 lg:grid-cols-3">
          {types.map((x, i) => (
            <div key={x.t} className="bg-card p-8">
              <span className="font-display text-3xl font-bold text-primary">{String(i + 1).padStart(2, "0")}</span>
              <h3 className="mt-5 text-xl font-semibold">{x.t}</h3>
              <p className="mt-2 text-sm leading-relaxed text-muted-foreground">{x.d}</p>
            </div>
          ))}
        </div>
      </Section>
      <Section tone="dark">
        <SectionHeader eyebrow="Čo dostanete" title="Čo zahŕňa správa Google Ads" />
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {includes.map(({ i: Icon, t, d }) => (
            <div key={t} className="border border-border bg-card/50 p-7">
              <Icon className="size-6 text-primary" />
              <h3 className="mt-5 text-lg font-semibold">{t}</h3>
              <p className="mt-2 text-sm text-muted-foreground">{d}</p>
            </div>
          ))}
        </div>
      </Section>
      <Section>
        <div className="grid gap-10 lg:grid-cols-[minmax(0,1fr)_minmax(0,1.1fr)] lg:items-center lg:gap-16">
          <div>
            <SectionHeading>Čo skontrolujeme v bezplatnom audite Google Ads</SectionHeading>
            <ButtonLink to="/kontakt" className="mt-8">Bezplatný audit Google Ads a merania</ButtonLink>
          </div>
          <CheckList className="bg-card p-6 text-lg sm:p-10" items={auditChecks} />
        </div>
      </Section>
      <Section tone="white">
        <div className="grid items-center gap-10 border border-border bg-background p-8 sm:p-12 lg:grid-cols-[auto_minmax(0,1fr)_auto]">
          <div>
            <p className="eyebrow text-primary">Z praxe</p>
            <p className="font-display text-6xl font-bold tracking-normal sm:text-7xl">1 166 %</p>
            <p className="text-sm text-muted-foreground">priemerná mesačná návratnosť reklamy</p>
          </div>
          <p className="text-lg leading-relaxed">E-shop Annemarie Börlind s prírodnou kozmetikou zvýšil ročné výnosy až o 42 % vďaka vyladeným PPC kampaniam.</p>
          <Link to="/referencia/$slug" params={{ slug: "ppc-kampane-pre-eshop-s-prirodnou-kozmetikou" }} className="font-semibold text-primary">Celá referencia →</Link>
        </div>
      </Section>
      <FaqSection title="Časté otázky o Google reklame" items={googleAdsFaq} />
      <RelatedCards title="Google Ads funguje najlepšie v kombinácii" items={[
        { slug: "meta-ads", name: "Meta Ads", desc: "Oslovte ľudí, ktorí vás ešte nehľadajú." },
        { slug: "seo", name: "SEO a AI vyhľadávanie", desc: "Pozície na Googli aj bez platenia za kliknutie." },
        { slug: "weby-a-eshopy", name: "Weby a e-shopy", desc: "Web, ktorý z návštevy spraví objednávku." },
      ]} />
      <CtaBand title="Platíte za Google Ads a neviete, čo vám prinášajú?" lead="Do 24 hodín sa ozveme a dohodneme audit." cta="Chcem audit Google Ads" />
    </>
  );
}

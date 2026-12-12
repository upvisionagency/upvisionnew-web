import { createFileRoute } from "@tanstack/react-router";
import { ArrowUpRight, CalendarDays, DoorOpen, Mail, MapPin, ParkingSquare, Phone } from "lucide-react";
import { ContactRow } from "@/components/site/ContactSection";
import { seo } from "@/lib/seo";
import { img } from "@/lib/media";
import { contact } from "@/content/site";
import { contactPage } from "@/content/contact";
import { Section, SectionHeading, btn } from "@/components/site/ui";
import { Button } from "@/components/ui/button";
import { OfficeMap } from "@/components/site/OfficeMap";
import { PageHero } from "@/components/site/PageHero";
import { ProcessSteps } from "@/components/site/blocks";
import { LeadForm } from "@/components/site/forms";
import { responsive } from "@/lib/image";

export const Route = createFileRoute("/kontakt")({
  validateSearch: (search: Record<string, unknown>): { odvetvie?: string } =>
    typeof search["odvetvie"] === "string" ? { odvetvie: search["odvetvie"] } : {},
  head: () => seo("Kontakt: bezplatný marketingový audit", contactPage.description),
  component: Kontakt,
});

function Kontakt() {
  const { odvetvie } = Route.useSearch();
  return (
    <>
      <PageHero crumbs={[{ label: "Kontakt" }]} lines={["Dohodnime si bezplatný audit"]} highlight="vášho marketingu" lead={contactPage.lead} className="[&>div]:pt-6 [&>div]:pb-8 sm:[&>div]:pb-10 [&_nav]:mb-6" />
      <Section tone="white">
        <div className="grid gap-12 lg:grid-cols-[minmax(0,0.9fr)_minmax(0,1.1fr)] lg:gap-16">
          <aside className="flex min-w-0 flex-col gap-10">
            <div className="flex items-center gap-5">
              <div className="size-20 shrink-0 overflow-hidden rounded-full bg-muted sm:size-24">
                <img {...responsive(img.jan, "(min-width: 1024px) 40vw, 100vw", 1080)} alt="Ján Májek" className="size-full scale-[1.15] object-cover [transform-origin:50%_30%]" />
              </div>
              <div className="min-w-0">
                <h2 className="text-xl font-semibold sm:text-2xl">Ján Májek</h2>
                <p className="mt-1 text-sm text-muted-foreground">zakladateľ</p>
                <p className="mt-2 text-sm leading-relaxed text-muted-foreground">{contactPage.callNote}</p>
              </div>
            </div>
            <div className="grid gap-3">
              <ContactRow icon={Phone} label="Zavolajte nám" value={contact.phone} href={contact.phoneHref} />
              <ContactRow icon={Mail} label="Napíšte e-mail" value={contact.email} href={`mailto:${contact.email}`} />
              <ContactRow icon={MapPin} label="Kancelária" value={contact.office.join(", ")} href={contact.mapsHref} wrap />
            </div>
            <div className="pt-2 lg:mt-auto">
              <h3 className="text-xl font-semibold">Fakturačné údaje</h3>
              <address className="mt-6 not-italic leading-relaxed">
                {contact.billing.map((line, index) => <p key={line} className={index === 0 ? "mb-2 font-semibold" : "text-muted-foreground"}>{line}</p>)}
              </address>
              <dl className="mt-6 grid gap-5">
                {[
                  { label: "IČO", value: contact.ico },
                  { label: "DIČ", value: contact.dic },
                  { label: "IČ DPH", value: contact.icdph },
                ].map((item) => <div key={item.label}><dt className="text-sm text-muted-foreground">{item.label}</dt><dd className="mt-1 font-medium">{item.value}</dd></div>)}
              </dl>
            </div>
          </aside>
          <div className="min-w-0 bg-muted/50 p-6 sm:p-10">
            <LeadForm variant="contact" {...(odvetvie ? { industry: odvetvie } : {})} submitLabel="Chcem bezplatný audit" note={contactPage.formNote} success={contactPage.formSuccess} />
          </div>
        </div>
      </Section>
      <Section tone="surface">
        <div className="mb-10 grid gap-8 lg:grid-cols-[minmax(0,0.9fr)_minmax(0,1.1fr)] lg:items-end lg:gap-16">
          <div>
            <SectionHeading>Kde nás nájdete?</SectionHeading>
            <p className="mt-5 max-w-xl text-pretty text-lg leading-relaxed text-muted-foreground">{contactPage.officeIntro}</p>
            <address className="mt-6 not-italic leading-relaxed">
              <p className="font-semibold">{contactPage.officeName}</p>
              {contact.office.slice(1).map((line) => <p key={line} className="text-muted-foreground">{line}</p>)}
            </address>
          </div>
          <div className="lg:justify-self-end">
            <Button asChild variant="outline" className={`${btn.base} ${btn.outline}`}>
              <a href={contact.mapsHref} target="_blank" rel="noreferrer">Navigovať <ArrowUpRight className="size-4 shrink-0" /></a>
            </Button>
          </div>
        </div>
        <OfficeMap />
        <div className="mt-12 grid gap-3 lg:grid-cols-3">
          {[
            { title: "Ako sa k nám dostanete?", text: contactPage.directions, icon: DoorOpen },
            { title: "Parkovanie a dostupnosť", text: contactPage.parking, icon: ParkingSquare },
            { title: "Dohodnite si stretnutie", text: contactPage.meeting, icon: CalendarDays },
          ].map((item) => (
            <div key={item.title} className="flex min-w-0 flex-col bg-card p-7">
              <span aria-hidden="true" className="mb-6 flex size-11 shrink-0 items-center justify-center bg-primary text-primary-foreground"><item.icon className="size-5" /></span>
              <h3 className="min-h-[2lh] text-xl font-semibold leading-snug">{item.title}</h3>
              <p className="mt-3 text-sm leading-relaxed text-muted-foreground">{item.text}</p>
            </div>
          ))}
        </div>
      </Section>
      <Section tone="white" className="border-t border-border">
        <SectionHeading className="mb-10">Čo bude nasledovať?</SectionHeading>
        <ProcessSteps steps={[
          { title: "Ozveme sa vám", text: "Do 24 hodín vám zavoláme a prejdeme, čo potrebujete." },
          { title: "Nezáväzné stretnutie", text: "Osobne v našej kancelárii v Senici alebo online prejdeme vaše ciele a možnosti." },
          { title: "Návrh riešenia", text: "Pripravíme konkrétny návrh a cenovú ponuku. Bez záväzkov." },
        ]} />
      </Section>
    </>
  );
}

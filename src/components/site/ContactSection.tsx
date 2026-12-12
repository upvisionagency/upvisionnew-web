import { Clock, Mail, MapPin, Phone, type LucideIcon } from "lucide-react";
import { contact } from "@/content/site";
import { Container, Eyebrow, SectionHeading } from "./ui";
import { LeadForm } from "./forms";

/** Shared "Prediskutujme vaše ciele" lead section: dark intro with direct contacts, white form panel. */
export function ContactSection({ title = "Prediskutujme vaše ciele.", lead = "Napíšte nám, čo chcete dosiahnuť. Do 24 hodín vám zavoláme a dohodneme si nezáväzné stretnutie.", variant = "full", id, submitLabel }: { title?: string; lead?: string; variant?: "full" | "short"; id?: string; submitLabel?: string }) {
  return (
    <section id={id} className="relative scroll-mt-24 bg-card text-foreground">
      <Container className="grid gap-12 py-20 sm:py-28 lg:grid-cols-[minmax(0,0.9fr)_minmax(0,1.1fr)] lg:gap-16">
        <div className="flex flex-col">
          <Eyebrow className="mb-6 self-start">Kontakt</Eyebrow>
          <SectionHeading>{title}</SectionHeading>
          <p className="mt-5 max-w-md text-pretty text-lg leading-relaxed text-muted-foreground">{lead}</p>
          <div className="mt-10 grid gap-3 lg:mt-auto lg:pt-12">
            <ContactRow icon={Phone} label="Zavolajte nám" value={contact.phone} href={contact.phoneHref} />
            <ContactRow icon={Mail} label="Napíšte e-mail" value={contact.email} href={`mailto:${contact.email}`} />
            <ContactRow icon={MapPin} label="Kancelária" value={contact.office.slice(1).join(", ")} href={contact.mapsHref} />
          </div>
        </div>
        <div className="bg-muted/50 p-6 sm:p-10">
          <p className="mb-8 flex items-center gap-2 text-sm text-muted-foreground"><Clock className="size-4 text-primary" /> Odpovedáme do 24 hodín</p>
          <LeadForm {...(variant === "short" ? { variant: "short" as const, submitLabel: submitLabel ?? "Odoslať" } : submitLabel ? { submitLabel } : {})} />
        </div>
      </Container>
    </section>
  );
}

export function ContactRow({ icon: Icon, label, value, href, wrap = false, variant = "tile" }: { icon: LucideIcon; label: string; value: string; href: string; wrap?: boolean; variant?: "tile" | "plain" }) {
  return (
    <a href={href} {...(href.startsWith("http") ? { target: "_blank", rel: "noreferrer" } : {})} className={variant === "plain" ? "group grid grid-cols-[auto_minmax(0,1fr)] items-start gap-4 py-2 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring" : "group grid grid-cols-[auto_minmax(0,1fr)] items-center gap-4 bg-muted/50 p-4 transition-colors duration-300 hover:bg-muted"}>
      <span className="flex size-11 shrink-0 items-center justify-center bg-primary text-primary-foreground"><Icon className="size-5" /></span>
      <span className="min-w-0">
        <span className="block text-sm text-muted-foreground">{label}</span>
        <span className={`${wrap ? "block break-words" : "block truncate"} font-semibold ${variant === "plain" ? "mt-1 group-hover:underline underline-offset-4" : ""}`}>{value}</span>
      </span>
    </a>
  );
}

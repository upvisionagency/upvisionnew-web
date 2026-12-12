import { Link } from "@tanstack/react-router";
import { Facebook, Instagram } from "lucide-react";
import { allAreas, contact, industries, solutions } from "@/content/site";
import { returnToTopOnCurrentPageLink } from "@/lib/same-page-link";
import { Button } from "@/components/ui/button";
import { openCookieSettings } from "./CookieConsent";
import { UpvisionWordmark } from "./UpvisionWordmark";
import { AnimatedNumber, Container } from "./ui";
import { img } from "@/lib/media";
import { responsive } from "@/lib/image";

export function Footer() {
  const col = "space-y-2.5 text-sm text-muted-foreground";
  const a = "transition-colors hover:text-foreground";
  return (
    <footer onClick={returnToTopOnCurrentPageLink} className="dark bg-background text-foreground">
      <Container className="pt-16">
        <div className="flex flex-col gap-12 pt-14 pb-6 lg:flex-row lg:gap-16">
          <div className="flex flex-col lg:w-[300px] lg:shrink-0">
            <Link to="/" aria-label="UPVISION – úvodná stránka" className="inline-block text-foreground transition-opacity hover:opacity-80">
              <UpvisionWordmark className="h-auto w-44" />
            </Link>
            <div className="mt-6 space-y-4 text-sm leading-relaxed text-muted-foreground">
              <p><span className="font-medium text-foreground">{contact.billing[0]}</span><br />{contact.billing[1]}<br />{contact.billing[2]}</p>
              <p>IČO: {contact.ico}<br />DIČ: {contact.dic}<br />IČ DPH: {contact.icdph}</p>
              <p className="pt-1"><span className="font-medium text-foreground">Kancelária</span><br />{contact.office.slice(1).join(", ")}</p>
            </div>
            <address className="mt-6 flex flex-col items-start gap-2 text-sm not-italic">
              <a href={contact.phoneHref} className="py-1 font-medium text-foreground transition-colors hover:text-muted-foreground focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring">{contact.phone}</a>
              <a href={`mailto:${contact.email}`} className="max-w-full break-words py-1 text-muted-foreground transition-colors hover:text-foreground focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring">{contact.email}</a>
            </address>
            <div className="flex gap-2 pt-4">
              {contact.socials.filter((s) => s.name === "Instagram" || s.name === "Facebook").map((s) => {
                const Icon = s.name === "Instagram" ? Instagram : Facebook;
                return <Button key={s.name} asChild variant="ghost" size="icon" className="size-11 text-muted-foreground hover:text-foreground"><a href={s.href} target="_blank" rel="noreferrer" aria-label={s.name} title={s.name}><Icon className="size-5" /></a></Button>;
              })}
            </div>
          </div>
          <div className="flex flex-1 flex-col">
            <div className="grid grid-cols-2 gap-x-8 gap-y-12 sm:grid-cols-4">
          <div>
            <p className="eyebrow mb-4 text-foreground">Služby</p>
            <ul className={col}>{allAreas.map((s) => <li key={s.slug}><Link to="/sluzby/$slug" params={{ slug: s.slug }} className={a}>{s.name}</Link></li>)}</ul>
          </div>
          <div>
            <p className="eyebrow mb-4 text-foreground">Riešenia</p>
            <ul className={col}>{solutions.map((s) => <li key={s.slug}><Link to="/riesenia/$slug" params={{ slug: s.slug }} className={a}>{s.short}</Link></li>)}</ul>
          </div>
          <div>
            <p className="eyebrow mb-4 text-foreground">Odvetvia</p>
            <ul className={col}>{industries.map((i) => <li key={i.n}><Link to="/kontakt" search={{ odvetvie: i.name }} className={a}>{i.name}</Link></li>)}</ul>
          </div>
          <div>
            <p className="eyebrow mb-4 text-foreground">Agentúra</p>
            <ul className={col}>
              <li><Link to="/o-nas" className={a}>O nás</Link></li>
              <li><Link to="/pre-marketingovych-riaditelov" className={a}>Pre marketingových riaditeľov</Link></li>
              <li><Link to="/o-nas" hash="tim" className={a}>Tím</Link></li>
              <li><Link to="/referencie" className={a}>Referencie</Link></li>
              <li><Link to="/reklamy" className={a}>Portfólio video reklám</Link></li>
              <li><Link to="/o-nas" hash="kariera" className={a}>Kariéra</Link></li>
              <li><Link to="/tipy" className={a}>Tipy</Link></li>
              <li><Link to="/tipy/caste-otazky" className={a}>Časté otázky</Link></li>
              <li><Link to="/kontakt" className={a}>Kontakt</Link></li>
            </ul>
          </div>
            </div>
            <div className="mt-auto mb-3.5 flex flex-wrap items-center justify-end gap-4 pt-12">
              <img {...responsive(img.clutch, "96px", 256)} alt="Clutch" width={1260} height={350} loading="lazy" className="h-6 w-auto opacity-80 brightness-0 invert" />
              <span className="text-xs text-muted-foreground"><AnimatedNumber value="4,8" /> / 5</span>
              <span className="h-5 w-px bg-border" />
              <img {...responsive(img.google, "96px", 256)} alt="Google Partner" loading="lazy" className="h-6 w-auto opacity-80 brightness-0 invert" />
            </div>
          </div>
        </div>
        <div className="flex flex-col gap-4 border-t border-border py-8 text-xs text-muted-foreground sm:flex-row sm:items-center sm:justify-between">
          <p>© {new Date().getFullYear()} UPVISION s.r.o. · Certifikovaný Google Partner · 4,8 na Clutch</p>
          <div className="flex flex-wrap gap-5">
            <Link to="/informacna-povinnost-gdpr" className={a}>GDPR</Link>
            <Link to="/cookies" className={a}>Cookies</Link>
            <Button type="button" variant="link" onClick={openCookieSettings} className={`${a} h-auto p-0 text-xs font-normal text-muted-foreground hover:no-underline`}>Nastavenia cookies</Button>
          </div>
        </div>
      </Container>
    </footer>
  );
}

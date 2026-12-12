import { Container, SectionHeading } from "./ui";
import { NewsletterForm } from "./forms";

/** Newsletter opt-in band, shared by Tipy and solution pages. */
export function NewsletterBanner() {
  return (
    <section className="dark bg-background py-20 text-foreground">
      <Container>
        <div className="bg-card p-8 sm:p-12">
          <p className="eyebrow text-primary">Newsletter</p>
          <SectionHeading className="mt-3 max-w-2xl">Marketingové tipy, ktoré sa dajú hneď použiť</SectionHeading>
          <p className="mt-3 max-w-2xl text-muted-foreground">Raz za čas vám pošleme praktické tipy z Google Ads, Meta Ads, SEO a webov, ktoré overujeme na projektoch našich klientov. Žiadny spam, odhlásiť sa môžete jedným klikom.</p>
          <div className="mt-7"><NewsletterForm /></div>
        </div>
      </Container>
    </section>
  );
}

import { createFileRoute } from "@tanstack/react-router";
import { seo } from "@/lib/seo";
import { cookiesPolicy } from "@/content/legal/cookies";
import { LegalPage } from "@/components/site/LegalPage";
import { openCookieSettings } from "@/components/site/CookieConsent";
import { Button } from "@/components/ui/button";
import { btn } from "@/components/site/ui";
import { cn } from "@/lib/utils";

/** Same address as on the original upvision.sk. */
export const Route = createFileRoute("/cookies")({
  head: () => seo("Cookies", "Čo web upvision.sk ukladá vo vašom prehliadači, čo o návštevách meriame a ako zmeníte svoju voľbu."),
  component: () => (
    <LegalPage label="Cookies" lines={["Cookies"]} lead="Čo ukladáme vo vašom prehliadači, čo meriame a ako to zmeníte." blocks={cookiesPolicy}>
      <Button type="button" variant="outline" onClick={openCookieSettings} className={cn(btn.base, btn.outline, "mt-10")}>Nastavenia cookies</Button>
    </LegalPage>
  ),
});

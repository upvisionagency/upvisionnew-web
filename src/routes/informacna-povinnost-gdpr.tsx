import { createFileRoute } from "@tanstack/react-router";
import { seo } from "@/lib/seo";
import type { ArticleBlock } from "@/content/articles";
import gdpr from "@/content/legal/gdpr.json";
import { LegalPage } from "@/components/site/LegalPage";

/** Same address as on the original upvision.sk. */
export const Route = createFileRoute("/informacna-povinnost-gdpr")({
  head: () => seo("Zásady ochrany osobných údajov", "Informácie o tom, ako spoločnosť upvision. s.r.o. spracúva osobné údaje a aké sú vaše práva."),
  component: () => <LegalPage label="GDPR" lines={["Zásady ochrany osobných údajov"]} blocks={gdpr as ArticleBlock[]} />,
});

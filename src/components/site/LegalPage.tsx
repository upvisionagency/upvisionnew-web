import type { ReactNode } from "react";
import type { ArticleBlock } from "@/content/articles";
import { Section } from "./ui";
import { PageHero } from "./PageHero";
import { LongformBody } from "./LongformBody";

/** One layout for the legal texts (privacy policy, cookies), so both read the same. */
export function LegalPage({ label, lines, lead, blocks, children }: { label: string; lines: string[]; lead?: string; blocks: ArticleBlock[]; children?: ReactNode }) {
  return (
    <>
      <PageHero crumbs={[{ label }]} lines={lines} lead={lead} />
      <Section className="pt-6 sm:pt-10">
        <div className="mx-auto max-w-4xl [&_table]:text-sm">
          <LongformBody blocks={blocks} />
          {children}
        </div>
      </Section>
    </>
  );
}

import type { Reference } from "@/content/references";
import { Link } from "@tanstack/react-router";
import { ArrowUpRight } from "lucide-react";
import { cursorGlowHandlers } from "@/lib/cursor-glow";
import { cn } from "@/lib/utils";
import { AnimatedNumber, ButtonLink, btn } from "./ui";
import { ExpandingShowcase } from "./ExpandingShowcase";
import { responsive } from "@/lib/image";

/** Shared project presentation for open strips and static catalog previews. */
function ReferenceDetails({ r, compact = false }: { r: Reference; compact?: boolean }) {
  return (
    <div className={compact ? "flex flex-1 flex-col gap-6" : "grid gap-6 lg:grid-cols-[minmax(0,1fr)_auto] lg:items-center lg:gap-x-8"}>
      <div className={compact ? "flex min-w-0 flex-1 flex-col items-start" : "min-w-0"}>
        <p className="text-xs text-muted-foreground">{r.category}</p>
        <h3 className="mt-2 text-2xl font-semibold sm:text-3xl">{r.client}</h3>
        <p className="mt-4 max-w-xl text-sm leading-relaxed text-muted-foreground">{r.summary}</p>
        <div className={compact ? "mt-auto pt-5" : "mt-5"}>
          {compact ? <span className={cn(btn.base, btn.outline, "shrink-0 shadow-none group-hover:bg-accent group-focus-visible:bg-accent")}>
            Pozrieť referenciu<ArrowUpRight aria-hidden="true" className="size-4" />
          </span> : <ButtonLink to="/referencia/$slug" params={{ slug: r.slug }} variant="outline" className="shrink-0 shadow-none hover:bg-accent">Pozrieť referenciu</ButtonLink>}
        </div>
      </div>
      {r.stat ? (
        <div className={cn("min-w-0 bg-muted p-5", compact ? "cursor-follow-glow relative isolate overflow-hidden" : "lg:w-52")} {...(compact ? cursorGlowHandlers : {})}>
          <p className="tabular whitespace-nowrap text-3xl font-semibold leading-none"><AnimatedNumber value={r.stat} /></p>
          <p className="mt-3 text-sm text-muted-foreground">{r.statLabel}</p>
        </div>
      ) : null}
    </div>
  );
}

/** Always-open portfolio preview; no carousel expansion or hover-only copy. */
export function StaticReferenceCard({ r }: { r: Reference }) {
  return (
    <article className="dark flex h-full min-w-0 flex-col bg-background text-foreground">
      <Link to="/referencia/$slug" params={{ slug: r.slug }} aria-label={`Pozrieť referenciu: ${r.client}`} className="group flex h-full min-w-0 flex-1 flex-col focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring">
      <div className="aspect-[16/9] overflow-hidden bg-ink">
        <img {...responsive(r.image, "(min-width: 1024px) 50vw, 100vw")} alt={`Referencia ${r.client}`} decoding="async" loading="lazy" className="size-full object-cover transition-transform duration-700 ease-out group-hover:scale-[1.04] group-focus-visible:scale-[1.04] motion-reduce:transform-none motion-reduce:transition-none" />
      </div>
      <div className="flex flex-1 flex-col p-6 sm:p-8"><ReferenceDetails r={r} compact /></div>
      </Link>
    </article>
  );
}

/** Expanding reference strips; hover, focus and tap share the same active state. */
export function ReferenceShowcase({ items }: { items: Reference[] }) {
  return (
    <ExpandingShowcase cursorGlow items={items.map((r) => ({
      id: r.slug, name: r.client, image: r.image,
      // Copy on the left; the case's headline result, when it has one, on the right.
      detail: <ReferenceDetails r={r} />,
    }))} />
  );
}
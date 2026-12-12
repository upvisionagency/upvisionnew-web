import { Link, type LinkProps } from "@tanstack/react-router";
import { ChevronRight } from "lucide-react";
import type { ReactNode } from "react";
import { cn } from "@/lib/utils";
import { Container, DisplayTitle, Eyebrow } from "./ui";

export type Crumb = { label: string; to?: LinkProps["to"] };

export function Breadcrumbs({ items }: { items: Crumb[] }) {
  return (
    <nav aria-label="Omrvinky" className="mb-10 flex flex-wrap items-center gap-1.5 text-xs text-muted-foreground">
      <Link to="/" className="hover:text-foreground">Domov</Link>
      {items.map((c) => (
        <span key={c.label} className="flex items-center gap-1.5">
          <ChevronRight className="size-3" />
          {c.to ? <Link to={c.to} className="hover:text-foreground">{c.label}</Link> : <span className="text-foreground">{c.label}</span>}
        </span>
      ))}
    </nav>
  );
}

/**
 * The one hero used by every subpage. Change it here and every subpage follows.
 */
export function PageHero({ crumbs, eyebrow, lines, highlight, lead, actions, aside, children, className }: {
  crumbs: Crumb[]; eyebrow?: string; lines: string[]; highlight?: string; lead?: ReactNode;
  actions?: ReactNode; aside?: ReactNode; children?: ReactNode; className?: string;
}) {
  return (
    <section className={cn("page-hero dark relative overflow-hidden bg-background text-foreground", className)}>
      <Container className="relative pb-16 pt-10 sm:pb-24">
        <Breadcrumbs items={crumbs} />
        <div className={cn("grid gap-12", aside && "lg:grid-cols-[minmax(0,1fr)_360px] lg:items-end")}>
          <div>
            {eyebrow && <Eyebrow className="mb-6">{eyebrow}</Eyebrow>}
            <DisplayTitle lines={lines} {...(highlight ? { highlight } : {})} {...(aside ? { className: "sm:text-5xl lg:text-5xl" } : {})} />
            {lead && <p className="mt-8 max-w-2xl text-pretty text-lg leading-relaxed text-muted-foreground">{lead}</p>}
            {actions && <div className="mt-9 flex flex-wrap items-center gap-3">{actions}</div>}
          </div>
          {aside && <div className="animate-rise [animation-delay:120ms]">{aside}</div>}
        </div>
        {children && <div className="mt-16">{children}</div>}
      </Container>
    </section>
  );
}

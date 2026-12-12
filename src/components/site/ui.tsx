import type { LucideIcon } from "lucide-react";
import { Link, useRouterState, type LinkProps } from "@tanstack/react-router";
import { ArrowUpRight } from "lucide-react";
import type { ComponentType, ReactNode } from "react";

// Wrapper props are typed via LinkProps at the call site; forwarded untyped here.
const AnyLink = Link as unknown as ComponentType<Record<string, unknown>>;
import { cn } from "@/lib/utils";
import { useCountUp } from "@/lib/count-up";
import { useHeroTyping } from "@/lib/hero-typing";
import { cursorGlowHandlers } from "@/lib/cursor-glow";
import { Button } from "@/components/ui/button";

export function Container({ className, children }: { className?: string; children: ReactNode }) {
  return <div className={cn("mx-auto w-full max-w-[1280px] px-5 sm:px-8", className)}>{children}</div>;
}

type Tone = "light" | "dark" | "soft" | "deep" | "red" | "white" | "surface";
const toneClass: Record<Tone, string> = {
  light: "bg-background text-foreground",
  surface: "bg-surface text-foreground",
  white: "bg-card text-foreground",
  dark: "dark bg-background text-foreground",
  soft: "dark bg-ink-soft text-foreground",
  deep: "dark bg-background text-foreground",
  red: "dark bg-primary text-primary-foreground",
};

/** Every page section uses this so spacing and tones stay identical site-wide. */
export function Section({ tone = "light", className, children, id }: { tone?: Tone; className?: string; children: ReactNode; id?: string }) {
  return (
    <section id={id} className={cn(toneClass[tone], "relative py-20 sm:py-28", className)}>
      <Container>{children}</Container>
    </section>
  );
}

export function Eyebrow({ children, className }: { children: ReactNode; className?: string }) {
  return (
    <p className={cn("section-label", className)}>
      {children}
    </p>
  );
}

export function SectionHeading({ children, className }: { children: ReactNode; className?: string }) {
  return <h2 className={cn("section-heading text-pretty", className)}>{children}</h2>;
}

export function SectionHeader({ eyebrow, title, lead, action, className }: { eyebrow?: string; title: ReactNode; lead?: ReactNode; action?: ReactNode; className?: string }) {
  return (
    <div className={cn("mb-12 grid gap-6 sm:mb-16 lg:grid-cols-[minmax(0,1fr)_auto] lg:items-end", className)}>
      <div className="max-w-4xl">
        {eyebrow && <Eyebrow className="mb-6">{eyebrow}</Eyebrow>}
        <SectionHeading>{title}</SectionHeading>
        {lead && <p className="mt-5 max-w-2xl text-pretty text-lg leading-relaxed text-muted-foreground">{lead}</p>}
      </div>
      {action && <div className="shrink-0">{action}</div>}
    </div>
  );
}

export const btn = {
  base: "group inline-flex h-auto min-h-12 max-w-full items-center justify-center gap-2 border border-transparent px-5 py-3 text-center text-sm font-semibold leading-5 transition-all duration-200 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring",
  primary: "bg-primary text-primary-foreground hover:bg-primary-hover",
  outline: "border border-border bg-transparent text-foreground shadow-none hover:border-foreground hover:bg-accent",
  light: "bg-ink-foreground text-ink hover:bg-ink-foreground/90",
  lg: "min-h-14 px-6 py-4 text-base",
};
export type BtnVariant = "primary" | "outline" | "light";

/** Shared quiet card interaction: no lift, shadow or accent-border change. */
export const cardInteraction = "group transition-colors duration-300 hover:bg-muted focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring motion-reduce:transition-none";
/** An in-page anchor target: stops clear of the sticky header and is outlined while targeted. */
export const anchorTarget = "scroll-mt-28 target:outline-1 target:outline-primary";
export const cardCta = "opacity-0 transition-opacity duration-200 group-hover:opacity-100 group-focus-within:opacity-100 motion-reduce:transition-none";
export const cardTitle = "min-h-[2lh] leading-snug";
export const cardArrow = "shrink-0 text-primary opacity-0 transition-opacity duration-200 group-hover:opacity-100 group-focus-within:opacity-100 motion-reduce:transition-none";

export function ButtonLink({ to, children, variant = "primary", size, className, icon = true, ...rest }: LinkProps & { children: ReactNode; variant?: BtnVariant; size?: "lg"; className?: string; icon?: boolean }) {
  return (
    <Button asChild variant={variant === "outline" ? "outline" : "default"} className={cn(btn.base, btn[variant], size && btn.lg, "whitespace-normal", className)}>
    <AnyLink to={to} {...rest}>
      {children}
      {icon && <ArrowUpRight className="size-4 transition-transform group-hover:-translate-y-0.5 group-hover:translate-x-0.5" />}
    </AnyLink>
    </Button>
  );
}

export function TextLink({ children, className, ...rest }: LinkProps & { children: ReactNode; className?: string }) {
  return (
    <ButtonLink {...rest} variant="outline" className={cn("shadow-none hover:bg-accent", className)}>
      {children}
    </ButtonLink>
  );
}

/** Low-key follow-up call: muted text on a hairline underline, no arrow. */
export function QuietLink({ children, className, ...rest }: LinkProps & { children: ReactNode; className?: string }) {
  return (
    <AnyLink {...rest} className={cn("text-muted-foreground underline decoration-border underline-offset-4 transition-colors hover:text-foreground hover:decoration-muted-foreground", className)}>
      {children}
    </AnyLink>
  );
}

/** Shared hero headline with a solid graphite highlight in its own line box. */
export function DisplayTitle({ lines, highlight, as: Tag = "h1", className, animated = false }: { lines: string[]; highlight?: string; as?: "h1" | "h2"; className?: string; animated?: boolean }) {
  const ref = useHeroTyping([...lines, highlight ?? ""].join("\n"), animated);
  return (
    <Tag ref={ref} data-typing={animated ? undefined : "false"} data-complete={animated ? undefined : "true"} className={cn("hero-typing relative text-[2.5rem] font-semibold leading-[1.1] tracking-normal sm:text-6xl lg:text-7xl", className)}>
      {lines.map((l) => (
        <span key={l} data-type-line className="block"><span data-type-text>{l}</span></span>
      ))}
      {highlight && (
        <span data-type-line className="mt-[0.18em] block">
          <span data-type-text className="hero-typing-highlight -ml-[0.18em] inline-block max-w-full px-[0.18em] py-[0.08em] align-top text-primary-foreground">{highlight}</span>
        </span>
      )}
      <span data-type-cursor aria-hidden="true" className="hero-typing-cursor pointer-events-none absolute" />
    </Tag>
  );
}

/** Shared number animation with a final-value sizing layer to prevent layout shifts. */
export function AnimatedNumber({ value, delay, className }: { value: string; delay?: number | undefined; className?: string }) {
  const isHomepage = useRouterState({ select: (state) => state.location.pathname === "/" });
  const { ref, shown } = useCountUp<HTMLSpanElement>(value, { delay, enabled: isHomepage });
  return <span ref={ref} data-stat-value={value} className={cn("inline-grid tabular", className)}>
    <span aria-hidden="true" className="invisible col-start-1 row-start-1">{value}</span>
    <span className="col-start-1 row-start-1">{shown}</span>
  </span>;
}

/** `refSlug` links the label to the case study the figure comes from. */
export function Stat({ value, label, icon: Icon, className, delay, cursorGlow = false, dense = false, refSlug }: { value: string; label: string; icon?: LucideIcon | undefined; className?: string; delay?: number; cursorGlow?: boolean; dense?: boolean; refSlug?: string | undefined }) {
  return (
    <div className={cn("bg-muted/75 p-6 backdrop-blur-md sm:p-8", cursorGlow && "cursor-follow-glow relative isolate overflow-hidden", className)} {...(cursorGlow ? cursorGlowHandlers : {})}>
      {Icon && (
        <span className="mb-6 inline-flex size-11 items-center justify-center bg-primary text-primary-foreground">
          <Icon className="size-5" strokeWidth={2} />
        </span>
      )}
      <p className={cn("tabular font-display text-4xl font-bold tracking-normal", dense ? "sm:text-5xl lg:text-4xl" : "sm:text-5xl")}><AnimatedNumber value={value} delay={delay} /></p>
      <p className="mt-2 max-w-[18rem] text-sm text-muted-foreground">{refSlug ? <Link to="/referencia/$slug" params={{ slug: refSlug }} className="underline decoration-border underline-offset-4 transition-colors hover:text-foreground">{label}</Link> : label}</p>
    </div>
  );
}

export function Pill({ children, className }: { children: ReactNode; className?: string }) {
  return <span className={cn("inline-flex items-center  border border-border px-3 py-1 text-xs font-medium text-muted-foreground", className)}>{children}</span>;
}

export function NewBadge() {
  return <span className="bg-primary px-1.5 py-0.5 text-[0.65rem] font-semibold text-primary-foreground">Nové</span>;
}

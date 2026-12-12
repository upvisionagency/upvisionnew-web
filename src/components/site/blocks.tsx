import { faqSchema, jsonLd } from "@/lib/seo";
import type { LucideIcon } from "lucide-react";
import { clutchProfile, type Testimonial } from "@/content/testimonials";
import { Link, type LinkProps } from "@tanstack/react-router";
import { ArrowRight, ArrowUpRight, BarChart3, Bot, HelpCircle, Check, Globe, Layers, Megaphone, Minus, Palette, Play, Plus, Search, Target, Zap } from "lucide-react";
import { useEffect, useRef, useState, type ReactNode } from "react";
import { cn } from "@/lib/utils";
import { img, industryPhoto, solutionPhoto } from "@/lib/media";
import { industries, processSteps, serviceGroups, serviceLink, solutions, type ServiceItem, type Solution } from "@/content/site";
import type { Reference, Video } from "@/content/references";
import type { Faq } from "@/content/faq";
import type { ArticleSummary } from "@/content/articles";
import { ArticleByline } from "./ArticleByline";
import { AnimatedNumber, anchorTarget, cardInteraction, cardArrow, cardCta, cardTitle, btn, ButtonLink, Container, Eyebrow, NewBadge, Section, SectionHeader, SectionHeading, Stat, TextLink } from "./ui";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Button } from "@/components/ui/button";
import { ClientLogoStrip } from "./ClientLogoStrip";
import { useDragScroll } from "@/lib/drag-scroll";
import { cursorGlowHandlers } from "@/lib/cursor-glow";
import { responsive } from "@/lib/image";

export { TrustBadges } from "./TrustBadges";

export function StatsRow({ stats, className, cursorGlow = false }: { stats: { v: string; l: string; icon?: LucideIcon; ref?: string }[]; className?: string; cursorGlow?: boolean }) {
  return (
    <div className={cn("grid gap-3", stats.length === 4 ? "sm:grid-cols-2 lg:grid-cols-4" : "sm:grid-cols-3", className)}>
      {stats.map((s, i) => <Stat key={s.l} value={s.v} label={s.l} icon={s.icon} delay={i * 140} cursorGlow={cursorGlow} dense={stats.length === 4} refSlug={s.ref} />)}
    </div>
  );
}

/** Larger client marks in a quiet, seamless loop, shared across the site. */
export function LogoMarquee({ glass }: { glass?: boolean } = {}) {
  return <ClientLogoStrip {...(glass ? { glass } : {})} />;
}

/** Goal picker: used on Homepage and PPC (and anywhere solutions are listed). */
export function SolutionsExplorer({ eyebrow = "Riešenia", title, lead, showAllLink = true }: { eyebrow?: string; title: ReactNode; lead: string; showAllLink?: boolean }) {
  const first = solutions[0];
  if (!first) return null;
  return (
    <Section tone="white">
      <div className="mb-10 max-w-4xl sm:mb-12">
        <div>
          <Eyebrow className="mb-6">{eyebrow}</Eyebrow>
          <SectionHeading>{title}</SectionHeading>
        </div>
        <p className="mt-5 max-w-2xl text-pretty text-base leading-relaxed text-muted-foreground">{lead}</p>
      </div>
      <Tabs defaultValue={first.slug} orientation="vertical" activationMode="manual" className="grid lg:grid-cols-[minmax(0,1fr)_minmax(0,1.2fr)]">
        <div className="flex min-w-0 flex-col justify-between bg-background p-4 sm:p-6 lg:p-8">
          <TabsList aria-label="Riešenia" className="flex h-auto w-full items-stretch justify-start gap-0 overflow-x-auto bg-transparent p-0 lg:flex-col lg:overflow-visible">
            {solutions.map((s) => (
              <TabsTrigger key={s.slug} value={s.slug} className="group grid min-h-20 w-64 shrink-0 grid-cols-[minmax(0,1fr)_1.25rem] gap-5 whitespace-normal px-5 py-5 text-left text-base font-medium text-foreground transition-colors hover:bg-muted data-[state=active]:bg-muted data-[state=active]:text-foreground data-[state=active]:shadow-none lg:min-h-[76px] lg:w-full lg:text-lg">
                <span className="relative"><span className="sr-only">{s.n} </span>{s.short}</span>
              </TabsTrigger>
            ))}
          </TabsList>
          {showAllLink && <Button asChild variant="ghost" className="grid h-auto min-h-[76px] w-full grid-cols-[minmax(0,1fr)_1.25rem] gap-5 whitespace-normal px-5 py-5 text-left text-base font-medium text-foreground hover:bg-muted hover:text-foreground lg:text-lg">
            <Link to="/riesenia"><span>Všetky riešenia</span><ArrowRight aria-hidden="true" /></Link>
          </Button>}
        </div>
        <div className="dark min-w-0 bg-background text-foreground">
          {solutions.map((s) => (
            <TabsContent key={s.slug} value={s.slug} className="solution-detail relative isolate mt-0 h-full min-h-[520px] overflow-hidden data-[state=active]:flex data-[state=active]:flex-col">
              <SolutionPhoto slug={s.slug} />
              <div className="p-6 sm:p-10 lg:p-12">
                <h3 className="min-h-[2lh] max-w-md text-3xl font-semibold leading-[1.2] sm:text-4xl">{s.short}</h3>
                <p className="mt-5 min-h-[4lh] max-w-xl text-base leading-relaxed text-muted-foreground sm:min-h-[3lh]">{s.lead}</p>
                <ol className="mt-9 grid grid-cols-2 gap-x-6 gap-y-7">
                  {s.chain.map((step, i) => (
                    <li key={step} className="flex min-w-0 items-center gap-3 text-sm">
                      <span className={cn("flex size-10 shrink-0 items-center justify-center", i === s.chain.length - 1 ? "bg-primary text-primary-foreground" : "bg-muted text-muted-foreground")}>
                        {i === 0 ? <Target aria-hidden="true" className="size-5" /> : i === 1 ? <Layers aria-hidden="true" className="size-5" /> : i === s.chain.length - 1 ? <Check aria-hidden="true" className="size-5" /> : <Zap aria-hidden="true" className="size-5" />}
                      </span>
                      <span className="font-medium">{step}</span>
                    </li>
                  ))}
                </ol>
              </div>
              <div className="cursor-follow-glow relative isolate mt-auto overflow-hidden bg-muted/75 p-6 backdrop-blur-md sm:p-10 lg:px-12 lg:py-8" {...cursorGlowHandlers}>
                <p className="tabular break-words text-[2.75rem] font-semibold leading-none sm:text-6xl"><AnimatedNumber value={s.stat} /></p>
                <SolutionStatLabel s={s} className="mt-3 max-w-sm text-sm text-muted-foreground" />
                <Button asChild variant="outline" className={cn(btn.base, btn.outline, "mt-6 shadow-none hover:bg-accent")}>
                  <Link to="/riesenia/$slug" params={{ slug: s.slug }}><span>Celé riešenie</span><ArrowUpRight aria-hidden="true" className="transition-transform duration-200 group-hover:-translate-y-0.5 group-hover:translate-x-0.5" /></Link>
                </Button>
              </div>
            </TabsContent>
          ))}
        </div>
      </Tabs>
    </Section>
  );
}

/** Professional category photography stays behind a dark readability wash. */
function SolutionPhoto({ slug }: { slug: string }) {
  const photo = solutionPhoto(slug);
  if (!photo) return null;
  return <>
    <img {...responsive(photo.src, "(min-width: 1024px) 50vw, 100vw", photo.width)} alt="" decoding="async" loading="lazy" width={photo.width} height={photo.height} className="pointer-events-none absolute inset-0 -z-20 size-full object-cover object-center opacity-60" />
    <span aria-hidden="true" className="solution-photo-shade pointer-events-none absolute inset-0 -z-10" />
  </>;
}

export function IndustriesGrid({ compact }: { compact?: boolean }) {
  return (
    <div className={cn("grid gap-3 sm:grid-cols-2", compact ? "lg:grid-cols-3" : "lg:grid-cols-3")}>
      {industries.map(({ n, name, long, desc, icon: Icon }) => (
        <Link key={n} to="/kontakt" search={{ odvetvie: name }} className="dark group relative isolate flex min-h-80 flex-col overflow-hidden bg-background p-7 text-foreground">
          <img {...responsive(industryPhoto(n), "(min-width: 1024px) 33vw, (min-width: 640px) 50vw, 100vw", 1280)} alt="" decoding="async" loading="lazy" width={1200} height={900} className="absolute inset-0 -z-20 size-full scale-[1.02] object-cover brightness-125 transition-transform duration-700 ease-out group-hover:scale-105 group-focus-visible:scale-105 motion-reduce:scale-[1.02] motion-reduce:transition-none" />
          <span aria-hidden="true" className="industry-card-shade absolute inset-0 -z-10 transition-opacity duration-300 group-hover:opacity-70 group-focus-visible:opacity-70" />
          <span className="inline-flex size-11 items-center justify-center bg-primary text-primary-foreground">
            <Icon className="size-5" strokeWidth={2} />
          </span>
          <span className={cn(cardTitle, "mt-6 text-xl font-semibold tracking-normal")}>{compact ? long : name}</span>
          <span className="mt-3 flex-1 text-sm leading-relaxed text-foreground/85">{desc}</span>
          <span className="mt-7 flex items-center justify-between gap-3 text-sm font-semibold"><span className={cardCta}>Chcem návrh pre toto odvetvie</span> <ArrowUpRight aria-hidden="true" className="size-5 shrink-0 text-primary opacity-0 transition-[opacity,transform] duration-200 group-hover:opacity-100 group-hover:-translate-y-0.5 group-hover:translate-x-0.5 group-focus-within:opacity-100 motion-reduce:transform-none" /></span>
        </Link>
      ))}
    </div>
  );
}

const serviceIcons: Record<string, LucideIcon> = {
  "ppc-reklama": Target,
  seo: Search,
  "socialne-siete": Megaphone,
  "weby-a-eshopy": Globe,
  branding: Palette,
  "ai-riesenia": Bot,
  analytika: BarChart3,
};

/** Shared grouped service overview; individual tiles adapt to each section's tone. */
/** `detailed` adds each area's short pitch and its client proof line to the tile. */
export function ServicesEcosystem({ current, tone = "dark", detailed = false }: { current?: string; tone?: "dark" | "light" | "surface"; detailed?: boolean }) {
  return (
    <div className="space-y-10 sm:space-y-12">
      {serviceGroups.map((g) => (
        <div key={g.n} className="grid gap-5 lg:grid-cols-[220px_minmax(0,1fr)] lg:gap-8">
          <h3 className="pt-1 text-xl font-medium leading-snug lg:pt-7">{g.name}</h3>
          <ul className={cn("grid gap-3", g.areas.length === 3 ? "md:grid-cols-3" : "md:grid-cols-2")}>
            {g.areas.map((a) => (
              (() => {
                const Icon = serviceIcons[a.slug] ?? Layers;
                const selected = current === a.slug;
                return (
                  <li key={a.slug} className="min-w-0">
                    <Link to="/sluzby/$slug" params={{ slug: a.slug }} aria-current={selected ? "page" : undefined} className={cn("group flex h-full min-h-[230px] flex-col p-6 transition-colors duration-200 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring motion-reduce:transition-none sm:p-7", tone === "light" ? "bg-muted/50 hover:bg-muted" : tone === "surface" ? "bg-card hover:bg-muted" : "bg-card hover:bg-accent", selected && "ring-1 ring-primary")}>
                      <span className="flex items-start justify-between gap-4">
                        <Icon aria-hidden="true" className="size-7 text-primary" strokeWidth={1.5} />
                        {selected ? <span className="text-xs text-muted-foreground">Ste tu</span> : <ArrowUpRight aria-hidden="true" className="size-5 text-muted-foreground opacity-0 transition-[opacity,transform] duration-200 group-hover:opacity-100 group-hover:-translate-y-0.5 group-hover:translate-x-0.5 group-hover:text-foreground group-focus-within:opacity-100 motion-reduce:transform-none" />}
                      </span>
                      <span className={cn(cardTitle, "mb-4 mt-7 block text-xl font-semibold")}>{a.name}</span>
                      {detailed && <>
                        <span className="block text-sm leading-relaxed">{a.short}</span>
                        <span className="mt-3 block text-sm font-medium leading-relaxed text-primary">{a.proof}</span>
                      </>}
                      <span className={cn("mt-auto block text-sm leading-relaxed text-muted-foreground", detailed && "pt-6")}>{a.summary}</span>
                    </Link>
                  </li>
                );
              })()
            ))}
          </ul>
        </div>
      ))}
    </div>
  );
}

export function ProcessSteps({ steps = processSteps, tone = "light" }: { steps?: { title: string; text?: string }[]; tone?: "light" | "dark" }) {
  const [active, setActive] = useState(0);
  if (steps.length === 0) return null;
  return (
    <div className={cn("process-steps", tone === "dark" && "dark")} style={{ "--step-count": steps.length, "--step-progress": (Math.min(active, steps.length - 1) + 1) / steps.length } as React.CSSProperties}>
      <div className="process-track" aria-hidden="true"><div className="process-track-fill" /></div>
      <ol className="process-step-list">
        {steps.map((s, i) => (
          <li key={s.title} className="process-step" data-active={active === i} data-complete={i <= active} onMouseEnter={() => setActive(i)}>
            <Button variant="ghost" className="process-step-number" aria-label={`${i + 1}. ${s.title}`} aria-pressed={active === i} onFocus={() => setActive(i)} onClick={() => setActive(i)}>
              {String(i + 1).padStart(2, "0")}
            </Button>
            <h3 className="mt-5 text-lg font-semibold">{s.title}</h3>
            {s.text ? <p className="mt-3 text-sm leading-relaxed text-muted-foreground">{s.text}</p> : null}
          </li>
        ))}
      </ol>
    </div>
  );
}

type ReferenceCardData = Pick<Reference, "slug" | "client" | "category" | "tag" | "summary" | "image" | "stat" | "statLabel">;

/** `to` points a showcase without its own case-study page at another page. */
export function ReferenceCard({ r, large, to }: { r: ReferenceCardData; large?: boolean; to?: LinkProps["to"] }) {
  const link = to ? { to } : { to: "/referencia/$slug" as const, params: { slug: r.slug } };
  return (
    <Link {...link} className={cn(cardInteraction, "flex h-full min-w-0 flex-col bg-surface")}>
      <div className={cn("overflow-hidden bg-ink", large ? "aspect-[16/9]" : "aspect-[16/10]")}>
        <img {...responsive(r.image, "(min-width: 1024px) 50vw, 100vw")} alt={`Referencia ${r.client}`} decoding="async" loading="lazy" className="size-full object-cover transition-transform duration-700 group-hover:scale-[1.04] motion-reduce:transform-none" />
      </div>
      <div className="flex flex-1 flex-col gap-5 p-6 sm:p-7">
        <div className="flex items-start justify-between gap-5">
          <h3 className={cn(cardTitle, "min-w-0 text-2xl font-semibold")}>{r.client}</h3>
          <ArrowUpRight aria-hidden="true" className={cn(cardArrow, "mt-1 size-6")} />
        </div>
        <div className="mt-auto flex flex-wrap items-end justify-between gap-x-6 gap-y-5">
          <div className="min-w-0">
            <p className="text-sm font-medium">{r.category}</p>
            <p className="mt-1 text-xs leading-relaxed text-muted-foreground">{r.tag}</p>
          </div>
          {r.stat && <div className="shrink-0">
            <p className="tabular text-2xl font-semibold leading-none"><AnimatedNumber value={r.stat} /></p>
            <p className="mt-2 text-xs text-muted-foreground">{r.statLabel}</p>
          </div>}
        </div>
      </div>
      <span className="sr-only">{r.summary}</span>
    </Link>
  );
}

/** Only one ad plays at a time across every gallery on the page. */
let playingVideo: HTMLVideoElement | null = null;

/** Poster first: the video element, and with it any video bytes, exists only after the visitor asks to play. */
export function VideoCard({ v, dense = false }: { v: Video; dense?: boolean }) {
  const [active, setActive] = useState(false);
  const video = useRef<HTMLVideoElement>(null);
  useEffect(() => {
    const el = video.current;
    if (!active || !el) return;
    el.focus({ preventScroll: true });
    // A card started from the keyboard may sit half off screen: bring it in, and pause only after it has been seen.
    el.scrollIntoView?.({ block: "nearest", inline: "nearest" });
    let seen = false;
    const observer = new IntersectionObserver(([entry]) => {
      if (!entry) return;
      if (entry.isIntersecting) seen = true;
      else if (seen) el.pause();
    }, { threshold: 0.25 });
    observer.observe(el);
    return () => { observer.disconnect(); if (playingVideo === el) playingVideo = null; };
  }, [active]);
  return (
    <figure className="reel-card group relative overflow-hidden bg-ink">
      <img {...responsive(v.cover, "(min-width: 1024px) 25vw, (min-width: 640px) 40vw, 75vw", 828)} alt={`Video reklama ${v.client}`} decoding="async" loading="lazy" draggable={false} className="aspect-[9/16] w-full object-cover transition-transform duration-700 group-hover:scale-105" />
      <div className="absolute inset-0 bg-linear-to-t from-ink via-ink/10 to-transparent transition-opacity duration-300 group-hover:opacity-0" />
      <div className="absolute inset-0 bg-ink/50 opacity-0 transition-opacity duration-300 group-hover:opacity-100" />
      <figcaption className={cn("dark absolute inset-x-0 bottom-0 translate-y-0 border-t border-border bg-[color-mix(in_oklab,var(--muted)_50%,var(--background))] text-foreground transition-[translate,opacity] duration-400 ease-out group-hover:pointer-events-none group-hover:translate-y-full group-hover:opacity-0 motion-reduce:translate-y-0", dense ? "p-3 sm:p-5" : "p-5 sm:p-6")}>
        <h3 className={cn("font-semibold leading-snug", dense ? "text-sm sm:text-lg" : "text-lg")}>{v.client}</h3>
        <dl className={cn("grid grid-cols-2", dense ? "mt-2 gap-2 sm:mt-4 sm:gap-3" : "mt-4 gap-3")}>
          <div><dt className="text-xs text-muted-foreground">Dosah</dt><dd className={cn("tabular mt-1 whitespace-nowrap font-medium", dense ? "text-sm sm:text-xl" : "text-xl")}><AnimatedNumber value={v.reach} /></dd></div>
          <div><dt className="text-xs text-muted-foreground">Impresie</dt><dd className={cn("tabular mt-1 whitespace-nowrap font-medium", dense ? "text-sm sm:text-xl" : "text-xl")}><AnimatedNumber value={v.impressions} /></dd></div>
        </dl>
      </figcaption>
      <span aria-hidden="true" className="pointer-events-none absolute inset-0 flex items-center justify-center opacity-0 transition-opacity duration-300 group-hover:opacity-100 group-focus-within:opacity-100">
        <span className="flex size-16 items-center justify-center bg-primary text-primary-foreground shadow-lg"><Play className="size-6 fill-current" /></span>
      </span>
      {v.src && !active && (
        <button type="button" aria-label={`Prehrať reklamu ${v.client}`} onClick={() => setActive(true)} className="absolute inset-0 z-[5] cursor-pointer focus-visible:outline-2 focus-visible:-outline-offset-2 focus-visible:outline-ring" />
      )}
      {v.src && active && (
        <video ref={video} src={v.src} poster={v.cover} controls autoPlay playsInline preload="none" aria-label={`Reklama ${v.client}`}
          className="absolute inset-0 z-10 size-full cursor-auto bg-ink object-cover"
          onPlay={(event) => {
            if (playingVideo && playingVideo !== event.currentTarget) playingVideo.pause();
            playingVideo = event.currentTarget;
          }}
          onEnded={() => setActive(false)} />
      )}
    </figure>
  );
}

export function VideoGrid({ videos }: { videos: Video[]; cols?: 5 | 6 }) {
  const { ref: track, stop, handlers } = useDragScroll<HTMLUListElement>();
  const move = (direction: number) => {
    stop();
    const el = track.current;
    const first = el?.firstElementChild;
    if (!el || !first) return;
    const gap = parseFloat(window.getComputedStyle(el).columnGap) || 0;
    el.scrollBy({ left: direction * (first.getBoundingClientRect().width + gap), behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "instant" : "smooth" });
  };
  if (!videos.length) return null;
  return (
    <div className="reel-gallery">
      <ul ref={track} {...handlers} className="reel-track" aria-label="Video kampane" tabIndex={0} onKeyDown={(event) => {
        if (event.key === "ArrowRight" || event.key === "ArrowLeft") { event.preventDefault(); move(event.key === "ArrowRight" ? 1 : -1); }
      }}>
        {videos.map((v, i) => <li key={`${v.client}-${i}`} className="reel-item"><VideoCard v={v} /></li>)}
      </ul>
    </div>
  );
}

export function TipsTeaser({ title, article }: { title: ReactNode; article: ArticleSummary | null }) {
  return (
    <Section tone="surface">
      <SectionHeader eyebrow="Tipy" title={title} action={<TextLink to="/tipy">Všetky tipy</TextLink>} />
      <div className={cn("grid gap-3", article && "lg:grid-cols-[minmax(0,1.4fr)_minmax(0,1fr)]")}>
        {article ? (
          <Link to="/$slug" params={{ slug: article.slug }} className="group grid grid-rows-[auto_auto] bg-card transition-colors duration-300 hover:bg-muted lg:grid-rows-[minmax(0,1fr)_auto]">
            <div className="relative aspect-[16/9] overflow-hidden lg:aspect-auto">
              {article.image ? <img {...responsive(article.image, "(min-width: 1024px) 33vw, (min-width: 640px) 50vw, 100vw")} alt="" decoding="async" loading="lazy" className="absolute inset-0 h-full w-full object-cover transition-transform duration-700 group-hover:scale-105" /> : null}
            </div>
            <div className="flex items-start justify-between gap-6 p-7 sm:p-8">
              <div className="min-w-0">
                <p className="text-sm font-medium text-primary">Článok · {article.minutes} min čítania</p>
                <h3 className="mt-3 max-w-xl text-2xl font-semibold leading-snug tracking-normal sm:text-[1.75rem]">{article.title}</h3>
                <p className="mt-3 line-clamp-3 text-sm leading-relaxed text-muted-foreground">{article.excerpt}</p>
                <div className="mt-5"><ArticleByline date={article.date} /></div>
              </div>
              <ArrowUpRight aria-hidden="true" className="size-6 shrink-0 text-primary opacity-0 transition-[opacity,transform] duration-200 group-hover:opacity-100 group-hover:-translate-y-0.5 group-hover:translate-x-0.5 group-focus-within:opacity-100 motion-reduce:transform-none" />
            </div>
          </Link>
        ) : null}
        <div className="grid gap-3">
          <TeaserRow icon={HelpCircle} kicker="Časté otázky" title="Koľko stojí PPC reklama a za ako dlho prinesie výsledky?" excerpt="Odpovede na časté otázky o PPC reklame, Googli, sociálnych sieťach, remarketingu a meraní výsledkov." />
        </div>
      </div>
    </Section>
  );
}

/** Resource previews use the same arrow-only interaction as article previews. */
function TeaserRow({ icon: Icon, kicker, title, excerpt }: { icon: LucideIcon; kicker: string; title: string; excerpt: string }) {
  const cls = "group flex flex-col bg-card p-6 transition-colors duration-300 hover:bg-muted sm:p-7";
  const inner = (
    <>
      <span className="mb-4 flex items-start justify-between gap-4">
        <span className="flex size-10 items-center justify-center bg-primary text-primary-foreground"><Icon aria-hidden="true" className="size-5" /></span>
        <ArrowUpRight aria-hidden="true" className={cn(cardArrow, "size-5")} />
      </span>
      <span className="block text-sm font-medium text-primary">{kicker}</span>
      <span className="mt-1.5 block text-lg font-semibold leading-snug">{title}</span>
      <span className="mt-3 block text-sm leading-relaxed text-muted-foreground">{excerpt}</span>
    </>
  );
  return <Link to="/tipy/caste-otazky" className={cls}>{inner}</Link>;
}

/** The accordion used for every FAQ block on the site. */
export function FaqList({ items, defaultOpen = 0 }: { items: Faq[]; defaultOpen?: number }) {
  const [open, setOpen] = useState<number | null>(defaultOpen);
  return (
    <div className="divide-y divide-border border-y border-border">
      {items.map((f, i) => {
        const isOpen = open === i;
        return (
          <div key={f.q}>
            <Button variant="ghost" type="button" aria-expanded={isOpen} onClick={() => setOpen(isOpen ? null : i)} className="group h-auto w-full justify-between gap-6 whitespace-normal px-0 py-6 text-left hover:bg-transparent hover:text-foreground [&_svg]:size-4">
              <span className="text-lg font-semibold sm:text-xl">{f.q}</span>
              <span className={cn("flex size-9 shrink-0 items-center justify-center border transition-colors duration-200", isOpen ? "border-primary bg-primary text-primary-foreground group-hover:bg-primary-hover group-focus-visible:bg-primary-hover" : "border-border group-hover:border-foreground group-hover:bg-muted group-focus-visible:border-foreground group-focus-visible:bg-muted")}>
                {isOpen ? <Minus className="size-4" /> : <Plus className="size-4" />}
              </span>
            </Button>
            <div className={cn("grid transition-all duration-300", isOpen ? "grid-rows-[1fr] pb-6 opacity-100" : "grid-rows-[0fr] opacity-0")}>
              <div className="overflow-hidden">
                {f.a.map((p) => <p key={p} className="mb-3 max-w-3xl leading-relaxed text-muted-foreground">{p}</p>)}
              </div>
            </div>
          </div>
        );
      })}
    </div>
  );
}

export function FaqSection({ title, items, eyebrow = "Časté otázky" }: { title: ReactNode; items: Faq[]; eyebrow?: string }) {
  return (
    <Section tone="light">
      <div className="grid gap-12 lg:grid-cols-[360px_minmax(0,1fr)]">
        <div>
          <SectionHeader eyebrow={eyebrow} title={title} className="mb-10 sm:mb-10" />
          <TextLink to="/tipy/caste-otazky">Všetky otázky</TextLink>
        </div>
        <FaqList items={items} />
      </div>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: jsonLd(faqSchema(items)).children }} />
    </Section>
  );
}

/** High-contrast closing call-to-action band shared by every page. */
export function CtaBand({ title, lead, cta = "Bezplatný marketingový audit", to = "/kontakt", hash, aside }: { title: string; lead?: string; cta?: string; to?: LinkProps["to"]; hash?: string; aside?: ReactNode }) {
  return (
    <Section tone="red" className="py-16 sm:py-20">
      <div className="flex flex-col gap-8 lg:flex-row lg:items-center lg:justify-between">
        <div className="max-w-2xl">
          <SectionHeading>{title}</SectionHeading>
          {lead && <p className="mt-4 text-lg text-primary-foreground/85">{lead}</p>}
        </div>
        <div className="flex shrink-0 flex-wrap items-center gap-x-5 gap-y-3 self-start lg:self-auto">
          <ButtonLink to={to} {...(hash ? { hash } : {})} variant="light" className="shrink-0 shadow-none">{cta}</ButtonLink>
          {aside && <p className="text-primary-foreground/85">{aside}</p>}
        </div>
      </div>
    </Section>
  );
}

export function RelatedCards({ title, items }: { title: string; items: { name: string; desc: string; slug: string }[] }) {
  return (
    <Section tone="white">
      <SectionHeader eyebrow="Prepojené služby" title={title} />
      <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
        {items.map((i) => (
          <Link key={i.slug} {...serviceLink(i.slug)} className={cn(cardInteraction, "flex flex-col bg-surface p-7")}>
            <span className="flex items-start justify-between gap-4">
              <span className="text-xl font-semibold leading-snug">{i.name}</span>
              <ArrowUpRight aria-hidden="true" className={cn(cardArrow, "mt-1 size-5")} />
            </span>
            <span className="mt-3 text-sm leading-relaxed text-muted-foreground">{i.desc}</span>
          </Link>
        ))}
      </div>
    </Section>
  );
}

/** A service name with its "new" badge. */
export function NewBadgeTitle({ item }: { item: ServiceItem }) {
  return <><span>{item.name}</span>{item.isNew && <> <NewBadge /></>}</>;
}

/** A sub-service without its own page is a plain tile whose id is the anchor its links scroll to. */
export function ServiceTile({ item, area }: { item: ServiceItem; area?: string }) {
  const link = serviceLink(item.slug);
  const body = <>
    <span className={cn(cardTitle, "flex items-start gap-2 text-xl font-semibold")}><NewBadgeTitle item={item} /></span>
    {item.desc && <span className="mt-2 text-muted-foreground">{item.desc}</span>}
    {item.tags && <span className="mt-5 text-xs text-muted-foreground">{item.tags}</span>}
  </>;
  if ("hash" in link) return <div id={item.slug} className={cn(anchorTarget, "flex flex-col border border-border bg-card p-7")}>{body}</div>;
  return (
    <Link {...link} className={cn(cardInteraction, "flex flex-col border border-border bg-card p-7")}>
      {body}
      <span className="mt-auto inline-flex items-center gap-2 pt-7 text-sm font-semibold"><span className={cardCta}>Viac o službe</span> <ArrowRight aria-hidden="true" className={cn(cardArrow, "size-4")} /></span>
      {area && <span className="sr-only">{area}</span>}
    </Link>
  );
}

export type Proof = { client: string; text?: string; ref?: string; href?: string; note?: string; figures?: { v: string; l: string }[] };

/** Client proof cards: each opens its case study (`ref`) or an outside source (`href`); figures come from that case. */
export function ProofCards({ proofs, className, cardClassName = "bg-muted/75" }: { proofs: Proof[]; className?: string; cardClassName?: string }) {
  return (
    <ul className={cn("grid gap-3", proofs.length === 4 ? "sm:grid-cols-2 lg:grid-cols-4" : "lg:grid-cols-3", className)}>
      {proofs.map((proof) => {
        const card = cn(cardInteraction, "flex flex-1 flex-col p-7", cardClassName);
        const body = <>
          <span className="flex items-start justify-between gap-4">
            <span translate="no" className="text-sm font-medium text-primary">{proof.client}</span>
            <ArrowUpRight aria-hidden="true" className={cn(cardArrow, "size-5")} />
          </span>
          {proof.text ? <h3 className="mt-4 text-pretty text-xl font-semibold leading-snug">{proof.text}</h3> : null}
          {proof.figures && proof.figures.length > 0 ? (
            <dl className="grid gap-4 pt-8">
              {proof.figures.map((figure) => (
                <div key={figure.l} className="flex flex-col-reverse">
                  <dt className="mt-1 text-sm text-muted-foreground">{figure.l}</dt>
                  <dd className="tabular text-3xl font-semibold leading-none">{figure.v}</dd>
                </div>
              ))}
            </dl>
          ) : null}
          {proof.note ? <span className="mt-auto pt-6 text-xs text-muted-foreground">{proof.note}</span> : null}
        </>;
        return (
          <li key={proof.client} className="flex">
            {proof.ref ? <Link to="/referencia/$slug" params={{ slug: proof.ref }} className={card}>{body}</Link>
              : proof.href ? <a href={proof.href} target="_blank" rel="noopener" className={card}>{body}</a>
              : <div className={card}>{body}</div>}
          </li>
        );
      })}
    </ul>
  );
}

export function CheckList({ items, className }: { items: string[]; className?: string }) {
  return (
    <ul className={cn("space-y-3", className)}>
      {items.map((i) => (
        <li key={i} className="flex gap-3"><Check className="mt-0.5 size-5 shrink-0 text-primary" /><span>{i}</span></li>
      ))}
    </ul>
  );
}

export type { Testimonial };

/** Text under a solution's statistic: its plain label, or a verified review with its author. */
export function SolutionStatLabel({ s, className }: { s: Pick<Solution, "statLabel" | "review">; className?: string }) {
  if (!s.review) return <p className={className}>{s.statLabel}</p>;
  return (
    <figure className={className}>
      <blockquote>„{s.review.quote}“</blockquote>
      <figcaption className="mt-2">
        {s.review.name && <span translate="no">{s.review.name}, </span>}
        <span>{s.review.role}</span>
        <span className="mt-1 block text-xs">Overená recenzia na Clutch</span>
      </figcaption>
    </figure>
  );
}

/** Author lines shared by every testimonial, with the Clutch verification note. */
function QuoteAuthor({ q, className }: { q: Testimonial; className?: string }) {
  return (
    <figcaption className={className}>
      {q.name && <p className="text-base font-semibold leading-snug" translate="no">{q.name}</p>}
      <p className={cn("text-sm leading-relaxed", q.name ? "mt-1 text-muted-foreground" : "font-semibold")}>{q.role}</p>
      <p className="mt-2 text-xs leading-relaxed text-muted-foreground">Overená recenzia na Clutch</p>
    </figcaption>
  );
}

/** A single testimonial card; also used inline beside other content. */
export function QuoteCard({ q, className }: { q: Testimonial; className?: string }) {
  return (
    <figure className={cn("flex flex-col bg-muted/75 p-6 sm:p-8", className)}>
      <blockquote className="text-pretty text-lg font-medium leading-relaxed">„{q.quote}“</blockquote>
      <QuoteAuthor q={q} className="mt-auto pt-6" />
    </figure>
  );
}

/** Client testimonials: one quote stands large, several sit as equal cards in rows of three. `clutchSummary` adds the rating line and profile link. */
export function QuoteBlock({ quotes, clutchSummary = false }: { quotes: Testimonial[]; clutchSummary?: boolean }) {
  const [main] = quotes;
  if (!main) return null;
  return (
    <Section tone="soft">
      {quotes.length === 1 ? (
        <figure>
          <blockquote className="text-pretty text-2xl font-medium leading-snug tracking-normal sm:text-4xl sm:leading-tight">„{main.quote}“</blockquote>
          <QuoteAuthor q={main} className="mt-8" />
        </figure>
      ) : (
        <div className="grid gap-3 md:grid-cols-2 lg:grid-cols-3">
          {quotes.map((q) => <QuoteCard key={q.quote} q={q} />)}
        </div>
      )}
      {clutchSummary && (
        <p className="mt-8 flex flex-wrap items-center gap-x-4 gap-y-2 text-sm text-muted-foreground">
          <span>Clutch 4,8 / 5 z 8 overených recenzií</span>
          <a href={clutchProfile} target="_blank" rel="noopener" className="inline-flex min-h-11 items-center gap-1.5 font-semibold text-foreground underline decoration-border underline-offset-4 transition-colors hover:decoration-foreground focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring">
            Všetky recenzie na Clutch
            <ArrowUpRight aria-hidden="true" className="size-4 text-primary" />
          </a>
        </p>
      )}
    </Section>
  );
}

export { Container, Stat };

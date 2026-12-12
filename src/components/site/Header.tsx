import { Link, useRouterState } from "@tanstack/react-router";
import { ArrowRight, ArrowUpRight, Bot, BrainCircuit, Camera, ChartNoAxesCombined, ChevronDown, Clapperboard, ClipboardCheck, Compass, Facebook, FileChartColumn, FileSearch, Fingerprint, Globe, GraduationCap, Link2, MapPin, Megaphone, Menu, MessageSquare, MessageSquareText, MousePointer2, Palette, PanelsTopLeft, PanelTop, PenLine, Plug, Printer, Search, Server, ShieldCheck, ShoppingCart, Target, UsersRound, Workflow, Wrench, X, Zap, type LucideIcon, Handshake } from "lucide-react";
import { clickedLink, returnToTopOnCurrentPageLink, shouldReloadHomeLogo } from "@/lib/same-page-link";
import { useEffect, useRef, useState, type MouseEvent, type ReactNode } from "react";
import { cn } from "@/lib/utils";
import { img } from "@/lib/media";
import { industries, serviceGroups, serviceLink, solutions, contact } from "@/content/site";
import { btn, cardArrow, Container, NewBadge } from "./ui";
import { Button } from "@/components/ui/button";
import { LanguageSwitcher } from "./LanguageSwitcher";
import { shouldDismissMegaMenu, sectionNavigationTone, navigationTone, type NavigationTone } from "@/lib/mega-menu";

type Panel = "riesenia" | "sluzby" | null;

const megaMenuCard = "group relative flex h-40 min-w-0 flex-col justify-center border border-border p-4 pr-7 text-left transition-colors hover:bg-accent focus-visible:bg-accent";
const serviceMenuIcons: Record<string, LucideIcon> = {
  "google-ads": Search,
  "meta-ads": Facebook,
  "chatgpt-ads": MessageSquareText,
  "seo-audit": ClipboardCheck,
  "technicke-seo": Wrench,
  "obsahove-seo": FileSearch,
  linkbuilding: Link2,
  "lokalne-seo": MapPin,
  "ai-vyhladavanie": BrainCircuit,
  "sprava-socialnych-sieti": UsersRound,
  "video-reklamy": Clapperboard,
  "foto-a-video": Camera,
  copywriting: PenLine,
  "tvorba-webovych-stranok": PanelsTopLeft,
  eshopy: ShoppingCart,
  "ux-ui-dizajn": MousePointer2,
  "vstupne-stranky": PanelTop,
  "integracie-a-api": Plug,
  "sprava-webu": ShieldCheck,
  "strategia-znacky": Compass,
  "logo-a-identita": Fingerprint,
  "graficky-dizajn": Palette,
  "reklamne-kampane": Megaphone,
  "pos-a-tlacoviny": Printer,
  "analyza-procesov": Workflow,
  "ai-asistenti": Bot,
  "automatizacia-marketingu": Zap,
  "ai-skolenia": GraduationCap,
  ga4: ChartNoAxesCombined,
  "server-side-tracking": Server,
  reporting: FileChartColumn,
};
const solutionMenuDetails: Record<string, { icon: LucideIcon; description: string }> = {
  "viac-predajov-z-eshopu": { icon: ShoppingCart, description: "Kampane podľa marží" },
  "viac-dopytov": { icon: MessageSquare, description: "Kampane s formulármi." },
  "prva-strana-na-googli": { icon: Search, description: "Pozície na Googli aj odporúčania v AI asistentoch." },
  "silna-znacka": { icon: Megaphone, description: "Kampane a video, ktoré dostanú značku k ľuďom." },
  "novy-web-alebo-eshop": { icon: Globe, description: "Dizajn, ktorý predáva" },
  "firma-s-ai": { icon: Bot, description: "Menej rutiny, viac času na to podstatné." },
  "kompletny-marketing-na-kluc": { icon: Handshake, description: "Jeden report mesačne." },
};

function MenuCardContents({ icon: Icon, title, description }: { icon: LucideIcon; title: ReactNode; description?: string }) {
  return <>
    <Icon aria-hidden="true" className="mb-3 size-5 shrink-0 text-muted-foreground" strokeWidth={1.5} />
    <span className="text-sm font-semibold leading-snug text-foreground">
      <span className="min-w-0">{title}</span>
    </span>
    {description && <span className="mt-2 block text-[13px] leading-relaxed text-muted-foreground">{description}</span>}
    <ArrowUpRight aria-hidden="true" className={cn(cardArrow, "absolute right-3 top-3 size-5")} />
  </>;
}
const megaMenuCategory = "text-xl font-semibold leading-snug text-foreground";
const navigationSurfaces: Record<NavigationTone, string> = {
  white: "bg-card",
  light: "bg-background",
  dark: "dark bg-background",
  soft: "dark bg-ink-soft",
  red: "dark bg-primary",
};

// Keep compact labels first without changing the order of the shared service catalog.
const menuItemOrder: Record<string, string[]> = {
  "weby-a-eshopy": ["eshopy", "ux-ui-dizajn", "vstupne-stranky", "integracie-a-api", "sprava-webu", "tvorba-webovych-stranok"],
  branding: ["strategia-znacky", "graficky-dizajn", "reklamne-kampane", "pos-a-tlacoviny", "logo-a-identita"],
  "ai-riesenia": ["analyza-procesov", "ai-skolenia", "ai-asistenti", "automatizacia-marketingu"],
  analytika: ["server-side-tracking", "reporting", "ga4"],
};

export function Logo({ className }: { className?: string }) {
  const pathname = useRouterState({ select: (state) => state.location.pathname });
  return (
    <Link to="/" reloadDocument={shouldReloadHomeLogo(pathname)} aria-label="UPVISION – domov" className={cn("block shrink-0 cursor-pointer select-none", className)}>
      <img src={img.logo} alt="UPVISION" width={184} height={57} draggable={false} className="pointer-events-none block h-9 w-auto select-none sm:h-10" />
    </Link>
  );
}

export function Header() {
  const [panel, setPanel] = useState<Panel>(null);
  const [mobile, setMobile] = useState(false);
  const [sectionTone, setSectionTone] = useState<NavigationTone>("dark");
  const pathname = useRouterState({ select: (s) => s.location.pathname });
  const closeTimer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const headerRef = useRef<HTMLElement>(null);
  const [panelTop, setPanelTop] = useState(89);

  useEffect(() => { setPanel(null); setMobile(false); }, [pathname]);
  useEffect(() => {
    const on = () => {
      const sampleY = (headerRef.current?.getBoundingClientRect().bottom ?? 72) + 1;
      const sections = Array.from(document.querySelectorAll<HTMLElement>("main section, footer"));
      const active = [...sections].reverse().find((section) => {
        const rect = section.getBoundingClientRect();
        return rect.top <= sampleY && rect.bottom > sampleY;
      }) ?? sections[0];
      if (active) setSectionTone(sectionNavigationTone(active.className, Boolean(active.closest(".dark"))));
    };
    const frame = requestAnimationFrame(on);
    const observer = new ResizeObserver(on);
    const main = document.querySelector("main");
    if (main) observer.observe(main);
    window.addEventListener("scroll", on, { passive: true });
    window.addEventListener("resize", on);
    return () => {
      cancelAnimationFrame(frame);
      observer.disconnect();
      window.removeEventListener("scroll", on);
      window.removeEventListener("resize", on);
    };
  }, [pathname]);
  // A link to the page already open causes no route change, so close the menus on the click itself.
  const closeOnLink = (event: MouseEvent<HTMLElement>) => {
    if (!clickedLink(event)) return;
    if (closeTimer.current) clearTimeout(closeTimer.current);
    setPanel(null);
    setMobile(false);
    returnToTopOnCurrentPageLink(event);
  };
  useEffect(() => {
    const esc = (e: KeyboardEvent) => { if (e.key === "Escape") { setPanel(null); setMobile(false); } };
    window.addEventListener("keydown", esc);
    return () => window.removeEventListener("keydown", esc);
  }, []);
  useEffect(() => {
    if (!panel) return;
    const position = () => {
      if (window.innerWidth < 1024) { setPanel(null); return; }
      const bottom = headerRef.current?.getBoundingClientRect().bottom;
      if (bottom !== undefined) setPanelTop(bottom);
    };
    position();
    const previousOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    const dismissOnScroll = () => {
      if (closeTimer.current) clearTimeout(closeTimer.current);
      setPanel(null);
    };
    window.addEventListener("resize", position);
    window.addEventListener("wheel", dismissOnScroll, { passive: true });
    window.addEventListener("touchmove", dismissOnScroll, { passive: true });
    window.addEventListener("scroll", dismissOnScroll, { passive: true, capture: true });
    return () => {
      document.body.style.overflow = previousOverflow;
      window.removeEventListener("resize", position);
      window.removeEventListener("wheel", dismissOnScroll);
      window.removeEventListener("touchmove", dismissOnScroll);
      window.removeEventListener("scroll", dismissOnScroll, true);
    };
  }, [panel]);
  useEffect(() => () => { if (closeTimer.current) clearTimeout(closeTimer.current); }, []);

  const open = (p: Panel) => { if (closeTimer.current) clearTimeout(closeTimer.current); setPanel(p); };
  const scheduleClose = () => {
    if (closeTimer.current) clearTimeout(closeTimer.current);
    closeTimer.current = setTimeout(() => setPanel(null), 140);
  };

  const navItem = "relative flex items-center gap-1 px-3 py-2 text-sm font-medium text-foreground/85 transition-colors hover:text-foreground";
  const tone = navigationTone(panel !== null || mobile, sectionTone);

  return (
    <>
      <div aria-hidden="true" className="dark h-4 bg-ink" />
      <header ref={headerRef} onClick={closeOnLink} className={cn("sticky top-0 z-50 border-b border-transparent pb-4 text-foreground transition-colors duration-300 motion-reduce:transition-none", navigationSurfaces[tone])}>
        <Container className="flex h-[72px] items-center gap-6">
        <Logo />
        <nav aria-label="Hlavné menu" className="ml-4 hidden items-center lg:flex" onMouseLeave={scheduleClose}>
          <Button asChild variant="ghost" className={cn(navItem, panel === "sluzby" && "text-foreground")}>
            <Link to="/sluzby" aria-expanded={panel === "sluzby"} onMouseEnter={() => open("sluzby")} onFocus={() => open("sluzby")} onClick={() => open(null)}>
              Služby
              <ChevronDown className={cn("size-4 transition-transform", panel === "sluzby" && "rotate-180 text-primary")} />
            </Link>
          </Button>
          <Link to="/referencie" className={navItem} onMouseEnter={() => setPanel(null)} activeProps={{ className: "text-primary" }}>Referencie</Link>
          <Button asChild variant="ghost" className={cn(navItem, panel === "riesenia" && "text-foreground")}>
            <Link to="/riesenia" aria-expanded={panel === "riesenia"} onMouseEnter={() => open("riesenia")} onFocus={() => open("riesenia")} onClick={() => open(null)}>
              Riešenia
              <ChevronDown className={cn("size-4 transition-transform", panel === "riesenia" && "rotate-180 text-primary")} />
            </Link>
          </Button>
          <div className="group/about relative" onMouseEnter={() => setPanel(null)}>
            <Link to="/o-nas" className={navItem} activeProps={{ className: "text-primary" }}>
              O nás
              <ChevronDown className="size-4 transition-transform group-hover/about:rotate-180 group-hover/about:text-primary group-focus-within/about:rotate-180" />
            </Link>
            <div className="invisible absolute left-0 top-full z-50 w-72 border border-border bg-card p-2 text-foreground opacity-0 transition-opacity duration-150 group-hover/about:visible group-hover/about:opacity-100 group-focus-within/about:visible group-focus-within/about:opacity-100 motion-reduce:transition-none">
              <Link to="/o-nas" className="block px-4 py-3 text-sm font-medium transition-colors hover:bg-accent focus-visible:bg-accent">O nás</Link>
              <Link to="/pre-marketingovych-riaditelov" className="block px-4 py-3 text-sm font-medium transition-colors hover:bg-accent focus-visible:bg-accent">Pre marketingových riaditeľov</Link>
            </div>
          </div>
          <Link to="/tipy" className={navItem} onMouseEnter={() => setPanel(null)} activeProps={{ className: "text-primary" }}>Tipy</Link>
        </nav>
        <div className="ml-auto hidden items-center gap-2 lg:flex">
          <Link to="/kontakt" onMouseEnter={() => setPanel(null)} className={cn(btn.base, btn.primary)}>Bezplatný audit</Link>
          <LanguageSwitcher />
        </div>
        <button type="button" className="ml-auto p-2 text-foreground lg:hidden" aria-label={mobile ? "Zavrieť menu" : "Otvoriť menu"} aria-expanded={mobile} onClick={() => setMobile(!mobile)}>
          {mobile ? <X className="size-6" /> : <Menu className="size-6" />}
        </button>
      </Container>

      {panel && (
        <div style={{ top: panelTop }} className="fixed inset-x-0 bottom-0 hidden overflow-y-auto overscroll-contain bg-card lg:block" onMouseEnter={() => open(panel)} onMouseLeave={scheduleClose}
          onPointerMove={(event) => {
            if (event.pointerType !== "mouse") return;
            const overContent = event.target instanceof Element && Boolean(event.target.closest("[data-mega-menu-content]"));
            if (shouldDismissMegaMenu(event.clientY, window.innerHeight, overContent)) {
              if (closeTimer.current) clearTimeout(closeTimer.current);
              setPanel(null);
            } else {
              open(panel);
            }
          }}
        >
          <Container className="py-10"><div data-mega-menu-content>{panel === "sluzby" ? <ServicesPanel /> : <SolutionsPanel />}</div></Container>
        </div>
      )}

      {mobile && <MobileMenu />}
      </header>
    </>
  );
}

function ServicesPanel() {
  const [active, setActive] = useState("ppc-reklama");
  const areas = serviceGroups.flatMap((g) => g.areas);
  const area = areas.find((a) => a.slug === active) ?? areas[0];
  if (!area) return null;
  const order = menuItemOrder[area.slug];
  const items = order
    ? [...area.items].sort((a, b) => order.indexOf(a.slug) - order.indexOf(b.slug))
    : area.items;
  return (
    <div className="grid grid-cols-[260px_minmax(0,1fr)] gap-10">
      <div className="space-y-6 border-r border-border pr-8">
        {serviceGroups.map((g) => (
          <div key={g.n}>
            <p className={cn(megaMenuCategory, "mb-3")}>{g.name}</p>
            <ul>
              {g.areas.map((a) => (
                <li key={a.slug}>
                  <Link
                    to="/sluzby/$slug"
                    params={{ slug: a.slug }}
                    onMouseEnter={() => setActive(a.slug)}
                    onFocus={() => setActive(a.slug)}
                    className={cn("flex items-center justify-between px-3 py-2 text-[15px] font-medium transition-colors", active === a.slug ? "bg-accent text-foreground" : "text-foreground/75 hover:text-foreground")}
                  >
                    {a.name}
                    <ArrowRight className={cn("size-4 transition-opacity", active === a.slug ? "text-primary opacity-100" : "opacity-0")} />
                  </Link>
                </li>
              ))}
            </ul>
          </div>
        ))}
      </div>
      <div>
        <p className="text-2xl font-semibold tracking-normal">{area.name}</p>
        <p className="mt-1 text-sm text-muted-foreground">{area.short}</p>
        <ul className="mt-6 grid grid-cols-2 gap-2">
          {items.map((i) => (
            <li key={i.slug}>
              <Link {...serviceLink(i.slug)} className={cn("group", megaMenuCard)}>
                <MenuCardContents icon={serviceMenuIcons[i.slug] ?? Globe} title={<>{i.name}{i.isNew && <> <NewBadge /></>}</>} {...(i.desc ? { description: i.desc } : {})} />
              </Link>
            </li>
          ))}
        </ul>
        <Link to="/sluzby/$slug" params={{ slug: area.slug }} className="mt-6 inline-flex items-center gap-2 text-sm font-semibold text-primary">
          {area.slug === "ppc-reklama" ? "Všetko o PPC reklame" : `Viac: ${area.name}`} <ArrowRight className="size-4" />
        </Link>
      </div>
    </div>
  );
}

function SolutionsPanel() {
  return (
    <div className="grid grid-cols-2 gap-10">
      <div>
        <p className={cn(megaMenuCategory, "mb-4")}>Podľa cieľa</p>
        <ul className="grid grid-cols-2 gap-2">
          {solutions.map((s) => (
            <li key={s.slug}>
              <Link to="/riesenia/$slug" params={{ slug: s.slug }} className={cn("group", megaMenuCard)}>
                <MenuCardContents icon={solutionMenuDetails[s.slug]?.icon ?? Target} title={s.want} description={solutionMenuDetails[s.slug]?.description ?? ""} />
              </Link>
            </li>
          ))}
        </ul>
      </div>
      <div>
        <p className={cn(megaMenuCategory, "mb-4")}>Podľa odvetvia</p>
        <ul className="grid grid-cols-2 gap-2">
          {industries.map((i) => (
            <li key={i.n}>
              <Link to="/kontakt" search={{ odvetvie: i.name }} className={megaMenuCard}><MenuCardContents icon={i.icon} title={i.long} /></Link>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}

function MobileMenu() {
  const [openKey, setOpenKey] = useState<string | null>(null);
  const toggle = (k: string) => setOpenKey(openKey === k ? null : k);
  const row = "flex w-full items-center justify-between border-b border-border py-4 text-left text-lg font-semibold";
  return (
    <div className="absolute inset-x-0 top-full h-[calc(100dvh-72px)] overflow-y-auto bg-card lg:hidden">
      <Container className="pb-10 pt-2">
        <button type="button" className={row} onClick={() => toggle("s")} aria-expanded={openKey === "s"}>Služby <ChevronDown className={cn("size-5 transition-transform", openKey === "s" && "rotate-180 text-primary")} /></button>
        {openKey === "s" && (
          <div className="space-y-5 border-b border-border py-4">
            {serviceGroups.map((g) => (
              <div key={g.n}>
                <p className={cn(megaMenuCategory, "mb-2")}>{g.name}</p>
                {g.areas.map((a) => (
                  <Link key={a.slug} to="/sluzby/$slug" params={{ slug: a.slug }} className="block py-2 text-foreground/85">{a.name}</Link>
                ))}
              </div>
            ))}
          </div>
        )}
        <Link to="/referencie" className={row}>Referencie</Link>
        <button type="button" className={row} onClick={() => toggle("r")} aria-expanded={openKey === "r"}>Riešenia <ChevronDown className={cn("size-5 transition-transform", openKey === "r" && "rotate-180 text-primary")} /></button>
        {openKey === "r" && (
          <ul className="space-y-1 border-b border-border py-3">
            {solutions.map((s) => (
              <li key={s.slug}><Link to="/riesenia/$slug" params={{ slug: s.slug }} className="block py-2 text-foreground/80">{s.short}</Link></li>
            ))}
          </ul>
        )}
        <Link to="/o-nas" className={row}>O nás</Link>
        <Link to="/pre-marketingovych-riaditelov" className={row}>Pre marketingových riaditeľov</Link>
        <Link to="/tipy" className={row}>Tipy</Link>
        <Link to="/kontakt" className={cn(btn.base, btn.primary, "mt-8 w-full")}>Bezplatný audit</Link>
        <div className="mt-6"><LanguageSwitcher variant="row" /></div>
        <a href={contact.phoneHref} className="mt-6 block text-center text-sm text-muted-foreground">{contact.phone}</a>
      </Container>
    </div>
  );
}

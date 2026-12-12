import { useEffect, useRef, useState } from "react";
import { Link, useLocation } from "@tanstack/react-router";
import { needsAnswer, onConsentChange, readChoice, saveChoices, type Purpose } from "@/lib/consent";
import { Button } from "@/components/ui/button";
import { Switch } from "@/components/ui/switch";
import { cn } from "@/lib/utils";
import { btn } from "./ui";

const PURPOSES: Purpose[] = ["analytics", "externalMedia"];
const OPEN_EVENT = "open-cookie-settings";
/** Pages the banner links to: there it must not block reading. */
const POLICY_PATHS = ["/cookies", "/informacna-povinnost-gdpr"];

/** Opens Cookie settings from anywhere (footer link, the Cookies page). */
export function openCookieSettings() {
  window.dispatchEvent(new Event(OPEN_EVENT));
}

const choiceButton = cn(btn.base, "flex-1 bg-foreground text-background hover:bg-foreground/85");

/**
 * The site's one cookie banner. It blocks the page until the visitor chooses, except on the policy pages,
 * where it becomes a bottom panel so the policy can be read first. `shell` is the page behind it.
 */
export function CookieConsent({ shell }: { shell: React.RefObject<HTMLElement | null> }) {
  const [view, setView] = useState<"banner" | "settings" | null>(null);
  const [asked, setAsked] = useState(false);
  const [analytics, setAnalytics] = useState(false);
  const [externalMedia, setExternalMedia] = useState(false);
  const [gpc, setGpc] = useState(false);
  const panel = useRef<HTMLDivElement>(null);
  const { pathname } = useLocation();
  const onPolicy = POLICY_PATHS.includes(pathname.replace(/\/$/, "") || "/");
  const modal = view !== null && !onPolicy;

  useEffect(() => {
    let live = true;
    const ask = () => void needsAnswer(PURPOSES).then((needed) => {
      if (!live) return;
      setAsked(needed);
      setView((current) => (needed ? current ?? "banner" : current === "banner" ? null : current));
    });
    const openSettings = () => {
      setGpc((navigator as unknown as { globalPrivacyControl?: boolean }).globalPrivacyControl === true);
      setAnalytics(readChoice("analytics") === "granted");
      setExternalMedia(readChoice("externalMedia") === "granted");
      setView("settings");
    };
    ask();
    const off = onConsentChange(ask);
    window.addEventListener(OPEN_EVENT, openSettings);
    return () => { live = false; off(); window.removeEventListener(OPEN_EVENT, openSettings); };
  }, []);

  // Block the page behind a modal banner; on policy pages leave it readable and make room for the panel.
  useEffect(() => {
    const page = shell.current;
    if (!page || view === null) return;
    if (modal) {
      const previousFocus = document.activeElement;
      page.inert = true;
      const overflow = document.body.style.overflow;
      document.body.style.overflow = "hidden";
      panel.current?.focus();
      const trapFocus = (event: KeyboardEvent) => {
        if (event.key === "Escape") { event.preventDefault(); return; }
        if (event.key !== "Tab") return;
        const box = panel.current;
        if (!box) return;
        const controls = Array.from(box.querySelectorAll<HTMLElement>('a[href], button:not([disabled]), input:not([disabled]), [tabindex="0"]'));
        const first = controls[0];
        const last = controls[controls.length - 1];
        if (!first || !last) { event.preventDefault(); box.focus(); return; }
        if (event.shiftKey && (document.activeElement === first || document.activeElement === box)) {
          event.preventDefault(); last.focus();
        } else if (!event.shiftKey && (document.activeElement === last || !box.contains(document.activeElement))) {
          event.preventDefault(); first.focus();
        }
      };
      document.addEventListener("keydown", trapFocus);
      return () => {
        document.removeEventListener("keydown", trapFocus);
        page.inert = false;
        document.body.style.overflow = overflow;
        if (previousFocus instanceof HTMLElement && previousFocus.isConnected) previousFocus.focus();
      };
    }
    const box = panel.current;
    if (!box) return;
    const pad = () => { document.body.style.paddingBottom = `${box.offsetHeight}px`; };
    const observer = new ResizeObserver(pad);
    observer.observe(box);
    pad();
    return () => { observer.disconnect(); document.body.style.paddingBottom = ""; };
  }, [view, modal, shell]);

  if (view === null) return null;

  const answer = (choice: "granted" | "denied") => { saveChoices({ analytics: choice, externalMedia: choice }); setView(null); };
  const saveSettings = () => {
    saveChoices({ analytics: analytics && !gpc ? "granted" : "denied", externalMedia: externalMedia && !gpc ? "granted" : "denied" });
    setView(null);
  };
  // Closing settings without saving returns to the question when it is still unanswered.
  const closeSettings = () => setView(asked ? "banner" : null);

  const body = view === "banner" ? (
    <div className="grid gap-5 lg:grid-cols-[minmax(0,1fr)_auto] lg:items-center lg:gap-10">
      <div>
      <h2 id="cookie-title" className="text-xl font-semibold">Cookies a meranie návštevnosti</h2>
      <p className="mt-3 text-sm leading-relaxed text-muted-foreground">
        Návštevy počítame bez toho, aby sme vás identifikovali. Ak súhlasíte, meriame aj kliknutia. Pomáha nám to zlepšovať web.{" "}
        Google mapu načítame iba s vaším samostatným povolením alebo po prijatí všetkých volieb; Google pritom dostane vašu IP adresu a môže uložiť cookies.{" "}
        <Link to="/cookies" className="underline underline-offset-4 hover:text-foreground">Viac o cookies</Link>{" · "}
        <Link to="/informacna-povinnost-gdpr" className="underline underline-offset-4 hover:text-foreground">Ochrana osobných údajov</Link>
      </p>
      </div>
      <div className="lg:w-96">
      <div className="flex gap-2">
        <Button type="button" onClick={() => answer("denied")} className={choiceButton}>Odmietnuť všetko</Button>
        <Button type="button" onClick={() => answer("granted")} className={choiceButton}>Prijať všetko</Button>
      </div>
      <Button type="button" variant="ghost" onClick={() => window.dispatchEvent(new Event(OPEN_EVENT))} className="mt-2 h-auto min-h-11 w-full px-4 py-2 text-sm font-medium text-muted-foreground hover:bg-muted hover:text-foreground">Nastavenia cookies</Button>
      </div>
    </div>
  ) : (
    <>
      <h2 id="cookie-title" className="text-xl font-semibold">Nastavenia cookies</h2>
      {gpc ? <p className="mt-3 text-sm leading-relaxed text-muted-foreground">Váš prehliadač posiela signál ochrany súkromia (Global Privacy Control), preto kliknutia nezaznamenávame a súhlas nemožno zapnúť. Základné štatistiky návštev sa naďalej počítajú bez identifikácie návštevníkov.</p> : null}
      <div className="mt-5 bg-muted p-5">
        <div className="flex items-start justify-between gap-6">
          <p className="font-semibold">Nevyhnutné</p>
          <p className="shrink-0 text-sm text-muted-foreground">Vždy zapnuté</p>
        </div>
        <p className="mt-1.5 text-sm leading-relaxed text-muted-foreground">Potrebné na fungovanie webu a zapamätanie vašich nastavení.</p>
      </div>
      <div className="mt-2 bg-muted p-5">
        <div className="flex items-start justify-between gap-6">
          <label htmlFor="consent-analytics" className="font-semibold">Analytika, poskytuje Lovable</label>
          <Switch id="consent-analytics" checked={analytics && !gpc} disabled={gpc} onCheckedChange={setAnalytics} className="shrink-0" />
        </div>
        <p className="mt-1.5 text-sm leading-relaxed text-muted-foreground">Základné návštevy počítame bez identifikácie návštevníkov aj po odmietnutí. Táto voľba povoľuje alebo odmieta zaznamenávanie kliknutí. Súhlas môžete kedykoľvek zmeniť v päte webu.</p>
      </div>
      <div className="mt-2 bg-muted p-5">
        <div className="flex items-start justify-between gap-6">
          <label htmlFor="consent-media" className="font-semibold">Externé médiá, poskytuje Google</label>
          <Switch id="consent-media" checked={externalMedia && !gpc} disabled={gpc} onCheckedChange={setExternalMedia} className="shrink-0" />
        </div>
        <p className="mt-1.5 text-sm leading-relaxed text-muted-foreground">Povoľuje Google mapu. Google dostane vašu IP adresu a môže uložiť vlastné cookies. Bez povolenia mapu nenačítame; ostatné časti webu fungujú ďalej.</p>
      </div>
      <div className="mt-6 flex flex-col gap-2 sm:flex-row">
        <Button type="button" variant="outline" onClick={closeSettings} className={cn(btn.base, btn.outline, "flex-1")}>Späť</Button>
        <Button type="button" onClick={saveSettings} className={choiceButton}>Uložiť nastavenia</Button>
      </div>
    </>
  );

  if (modal) {
    return (
      <div className={cn("fixed inset-0 z-[100] flex overflow-y-auto bg-ink/30", view === "banner" ? "items-end" : "items-center justify-center p-4")}>
        <div ref={panel} tabIndex={-1} role="dialog" aria-modal="true" aria-labelledby="cookie-title" className={cn("w-full overflow-y-auto bg-card text-card-foreground outline-hidden", view === "banner" ? "max-h-[85dvh] px-5 py-6 sm:px-8 sm:py-8" : "max-h-[calc(100dvh-2rem)] max-w-lg p-7 sm:p-9")}>
          <div className={view === "banner" ? "mx-auto max-w-[1280px]" : undefined}>{body}</div>
        </div>
      </div>
    );
  }
  return (
    <div ref={panel} role="region" aria-labelledby="cookie-title" className="fixed inset-x-0 bottom-0 z-[100] border-t border-border bg-card p-6 text-card-foreground sm:p-8">
      <div className={cn("mx-auto", view === "banner" ? "max-w-[1280px]" : "max-w-2xl")}>{body}</div>
    </div>
  );
}

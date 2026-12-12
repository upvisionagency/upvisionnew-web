import { useEffect, useState } from "react";

const stages = [
  { n: "01", t: "Cielenie", d: "Správni ľudia" },
  { n: "02", t: "Reklama", d: "Google · Meta" },
  { n: "03", t: "Vstupná stránka", d: "Rýchly web" },
  { n: "04", t: "Objednávka", d: "Merateľný výsledok" },
];

const STEP_MS = 2200;
const HOLD_STEPS = 2; // pause on the finished state before restarting

/* ---------- per-stage vignettes; `on` = stage reached ---------- */

const people = [
  [8, 20], [22, 62], [34, 30], [46, 74], [58, 18], [66, 50], [78, 28], [88, 66], [16, 44], [52, 46], [72, 80], [40, 56],
];
const targeted = new Set([5, 9, 11]);

function Targeting({ on }: { on: boolean }) {
  return (
    <div className="relative h-full w-full">
      {people.map(([x, y], i) => {
        const hit = targeted.has(i);
        return (
          <span
            key={i}
            className="absolute size-[6px] -translate-1/2 transition-all duration-500"
            style={{
              left: `${x}%`, top: `${y}%`,
              background: on && hit ? "var(--primary)" : "var(--muted-foreground)",
              opacity: on ? (hit ? 1 : 0.2) : 0.45,
              transitionDelay: on ? `${300 + i * 25}ms` : "0ms",
            }}
          />
        );
      })}
      {/* scope frame closes in on the audience */}
      <span
        className="absolute border border-primary transition-all duration-700 ease-out"
        style={on
          ? { left: "36%", top: "30%", width: "44%", height: "40%", opacity: 1 }
          : { left: "2%", top: "6%", width: "96%", height: "88%", opacity: 0 }}
      />
    </div>
  );
}

function Ad({ on }: { on: boolean }) {
  return (
    <div className="relative flex h-full w-full items-center justify-center">
      <div
        className="w-[78%] border border-border bg-background p-2.5 transition-all duration-500 ease-out"
        style={{ transform: on ? "none" : "translateY(10px)", opacity: on ? 1 : 0.35 }}
      >
        <p className="text-[10px] leading-none text-muted-foreground">Sponzorované</p>
        <span className="mt-2 block h-[5px] bg-foreground/80 transition-all duration-500 delay-200" style={{ width: on ? "80%" : "30%" }} />
        <span className="mt-1.5 block h-[4px] w-[60%] bg-muted-foreground/40" />
        <span
          className="mt-2.5 inline-block px-2 py-1 text-[10px] leading-none transition-colors duration-200"
          style={{ background: on ? "var(--primary)" : "var(--muted)", color: on ? "var(--primary-foreground)" : "var(--muted-foreground)", transitionDelay: on ? "1100ms" : "0ms" }}
        >
          Kliknúť
        </span>
      </div>
      {/* cursor travels to the button and clicks */}
      <svg
        viewBox="0 0 12 16" className="absolute size-3.5 text-foreground transition-all duration-700 ease-in-out"
        style={on ? { left: "30%", top: "68%", opacity: 1, transitionDelay: "400ms" } : { left: "80%", top: "95%", opacity: 0 }}
      >
        <path d="M0 0v13l3.5-3 2.5 5.5 2-1-2.5-5.2H10z" fill="currentColor" />
      </svg>
    </div>
  );
}

function Landing({ on }: { on: boolean }) {
  return (
    <div className="relative flex h-full w-full items-center justify-center">
      <div className="w-[78%] border border-border bg-background">
        <div className="flex items-center gap-1 border-b border-border px-2 py-1.5">
          <span className="size-[4px] bg-muted-foreground/50" /><span className="size-[4px] bg-muted-foreground/50" />
          <span className="ml-auto text-[10px] leading-none tabular transition-opacity duration-300" style={{ opacity: on ? 1 : 0, transitionDelay: on ? "1200ms" : "0ms", color: "var(--primary)" }}>0,8 s</span>
        </div>
        <div className="relative h-[2px] bg-transparent">
          <span className="absolute inset-y-0 left-0 bg-primary transition-[width] ease-out" style={{ width: on ? "100%" : "0%", transitionDuration: on ? "1000ms" : "0ms" }} />
        </div>
        <div className="space-y-1.5 p-2.5">
          {["70%", "100%", "85%"].map((w, i) => (
            <span key={i} className="block h-[4px] transition-all duration-400" style={{ width: w, background: i === 0 ? "var(--foreground)" : "color-mix(in oklab, var(--muted-foreground) 40%, transparent)", opacity: on ? 1 : 0.15, transitionDelay: on ? `${500 + i * 150}ms` : "0ms" }} />
          ))}
          <span className="mt-1 block h-[10px] w-[40%] transition-all duration-300" style={{ background: on ? "var(--primary)" : "var(--muted)", transitionDelay: on ? "1000ms" : "0ms" }} />
        </div>
      </div>
    </div>
  );
}

function Order({ on }: { on: boolean }) {
  return (
    <div className="relative flex h-full w-full flex-col items-center justify-center">
      <div className="relative flex size-10 items-center justify-center border transition-all duration-500" style={{ borderColor: on ? "var(--primary)" : "var(--border)", background: on ? "var(--primary)" : "transparent", transitionDelay: on ? "200ms" : "0ms" }}>
        <svg viewBox="0 0 24 24" className="size-5" fill="none" stroke="var(--primary-foreground)" strokeWidth="2.5" strokeLinecap="square">
          <path d="M5 12.5l4.5 4.5L19 7.5" pathLength={1} strokeDasharray="1" style={{ strokeDashoffset: on ? 0 : 1, transition: on ? "stroke-dashoffset 500ms ease-out 650ms" : "none" }} />
        </svg>
      </div>
      <p className="mt-3 text-[11px] leading-none text-muted-foreground tabular transition-all duration-500" style={{ opacity: on ? 1 : 0, transform: on ? "none" : "translateY(6px)", transitionDelay: on ? "1000ms" : "0ms" }}>
        Nová objednávka <span className="text-foreground">+1</span>
      </p>
    </div>
  );
}

const vignettes = [Targeting, Ad, Landing, Order];

/** Path from targeting to order: the red line reaches each stage and its scene plays out. */
export function Funnel() {
  const [tick, setTick] = useState(-1);

  useEffect(() => {
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) { setTick(stages.length - 1); return; }
    const start = setTimeout(() => setTick(0), 400);
    const id = setInterval(() => setTick((t) => (t + 1) % (stages.length + HOLD_STEPS)), STEP_MS);
    return () => { clearTimeout(start); clearInterval(id); };
  }, []);

  const active = Math.min(tick, stages.length - 1);
  const resetting = tick === -1;
  // line ends at the active dot
  const progress = active < 0 ? "0px" : `calc(${(active * 100) / stages.length}% + 15px)`;

  return (
    <div className="relative" aria-hidden>
      <ol className="relative grid grid-cols-2 gap-y-10 sm:grid-cols-4">
        {stages.map((s, i) => {
          const V = vignettes[i]!;
          const on = i <= active;
          const current = i === active;
          return (
            <li key={s.t} className="pr-6">
              <div className="mb-6 h-28 border border-border bg-muted/40 transition-colors duration-500" style={{ borderColor: current ? "color-mix(in oklab, var(--primary) 60%, var(--border))" : undefined }}>
                <V on={on} />
              </div>
              <span className="block size-[15px] border transition-colors duration-300" style={{ background: on ? "var(--primary)" : "var(--background)", borderColor: on ? "var(--primary)" : "var(--border)" }} />
              <p className="mt-6 text-sm text-muted-foreground tabular">{s.n}</p>
              <p className="mt-1 text-xl font-medium transition-colors duration-300" style={{ color: on ? "var(--foreground)" : "var(--muted-foreground)" }}>{s.t}</p>
              <p className="mt-1 text-sm text-muted-foreground">{s.d}</p>
            </li>
          );
        })}
      </ol>
      {/* rail sits at the dot row (vignette 112px + 24px margin + 7px) */}
      <div className="pointer-events-none absolute left-0 right-0 top-[143px] hidden h-px bg-border sm:block" />
      <div
        className="pointer-events-none absolute left-0 top-[143px] hidden h-px bg-primary sm:block"
        style={{ width: progress, transition: resetting || active === 0 ? "width 600ms ease-out" : `width ${STEP_MS * 0.5}ms cubic-bezier(.65,0,.35,1)` }}
      />
    </div>
  );
}

import { useEffect, useLayoutEffect, useRef, useState } from "react";

/**
 * Number roll-up helper.
 *
 * Stat values are written as display strings ("1 166 %", "150+", "214 624",
 * "15–20", "3,5"). This module splits such a string into text and numeric
 * segments, so the numeric ones can be animated from 0 up to their real value
 * while the surrounding text, the space thousands separator, the decimal comma
 * and any prefix/suffix stay exactly as written.
 */

const NUM_RE = /(?:\d{1,3}(?: \d{3})+|\d+)(?:[.,]\d+)?/g;

export type NumSeg = { kind: "num"; target: number; sep: string; dec: string; decimals: number };
export type TextSeg = { kind: "text"; text: string };
export type Seg = NumSeg | TextSeg;

/** Split a display string into literal text and numeric segments. */
export function parseNumeric(text: string): Seg[] {
  const segs: Seg[] = [];
  let last = 0;
  for (const m of text.matchAll(NUM_RE)) {
    const raw = m[0];
    const at = m.index ?? 0;
    if (at > last) segs.push({ kind: "text", text: text.slice(last, at) });
    const frac = /[.,](\d+)$/.exec(raw)?.[1] ?? "";
    const dec = frac ? (raw.includes(",") ? "," : ".") : "";
    const decimals = frac.length;
    const digits = raw.replace(/\D/g, "");
    segs.push({
      kind: "num",
      target: Number(digits) / (decimals ? 10 ** decimals : 1),
      sep: raw.includes(" ") ? " " : "",
      dec,
      decimals,
    });
    last = at + raw.length;
  }
  if (last < text.length) segs.push({ kind: "text", text: text.slice(last) });
  return segs;
}

/** Format a value with the same separators/decimals the original string used. */
export function formatNum(value: number, sep: string, dec: string, decimals: number): string {
  const fixed = Math.max(0, value).toFixed(decimals);
  const [intPart, fracPart] = fixed.split(".");
  let out = intPart ?? "0";
  if (sep) out = out.replace(/\B(?=(\d{3})+(?!\d))/g, sep);
  if (decimals && fracPart) out += dec + fracPart;
  return out;
}

/** Render every segment at progress `p` (0 = zeroed, 1 = final value). */
export function renderAt(segs: Seg[], p: number): string {
  return segs.map((s) => (s.kind === "text" ? s.text : formatNum(s.target * p, s.sep, s.dec, s.decimals))).join("");
}

const prefersReducedMotion = () =>
  typeof window !== "undefined" && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

const inViewport = (el: HTMLElement) => {
  const r = el.getBoundingClientRect();
  return r.width > 0 && r.height > 0 && r.top < window.innerHeight * 0.9 && r.bottom > 0
    && r.left < window.innerWidth && r.right > 0
    && window.getComputedStyle(el).visibility !== "hidden";
};

/**
 * Returns a ref to attach to the element showing `text` and the string to render.
 * The value is written out in full for the first paint (and for no-JS / reduced
 * motion), then rolls from 0 up to it once the element is scrolled into view.
 */
export function useCountUp<T extends HTMLElement = HTMLElement>(
  text: string,
  opts?: { duration?: number | undefined; delay?: number | undefined; enabled?: boolean },
) {
  const enabled = opts?.enabled ?? true;
  const duration = opts?.duration ?? 1500;
  const delay = opts?.delay ?? 0;
  const ref = useRef<T | null>(null);
  const [shown, setShown] = useState(text);

  useIsoLayoutEffect(() => {
    const el = ref.current;
    if (!enabled || !el || typeof window === "undefined" || prefersReducedMotion()) return;
    const segs = parseNumeric(text);
    if (!segs.some((s) => s.kind === "num")) return;

    let raf = 0;
    let timer = 0;
    let started = false;

    const run = () => {
      if (started) return;
      started = true;
      const start = () => {
        const t0 = performance.now();
        const tick = (now: number) => {
          const p = Math.min(1, (now - t0) / duration);
          setShown(renderAt(segs, 1 - (1 - p) ** 3));
          if (p < 1) raf = requestAnimationFrame(tick);
        };
        setShown(renderAt(segs, 0));
        raf = requestAnimationFrame(tick);
      };
      if (delay > 0) timer = window.setTimeout(start, delay);
      else start();
    };

    if (inViewport(el)) {
      run();
      return () => {
        cancelAnimationFrame(raf);
        window.clearTimeout(timer);
      };
    }

    const io = new IntersectionObserver(
      (entries) => {
        if (entries.some((e) => e.isIntersecting)) {
          io.disconnect();
          run();
        }
      },
      { threshold: 0.3 },
    );
    io.observe(el);
    return () => {
      io.disconnect();
      cancelAnimationFrame(raf);
      window.clearTimeout(timer);
    };
  }, [text, duration, delay, enabled]);

  return { ref, shown: enabled ? shown : text };
}

// useLayoutEffect would warn during SSR, so pick the server-safe variant once.
const useIsoLayoutEffect = typeof window === "undefined" ? useEffect : useLayoutEffect;

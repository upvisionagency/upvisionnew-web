import { useEffect, useRef, useState, type CSSProperties, type ReactNode } from "react";
import { ArrowUpRight, ZoomIn, ZoomOut } from "lucide-react";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";
import { cursorGlowHandlers } from "@/lib/cursor-glow";
import { responsive } from "@/lib/image";

type ShowcaseItem = { id: string; name: string; image: string; detail: ReactNode };

/** Shared expansion and delayed detail reveal for references and video campaigns. */
export function ExpandingShowcase({ items, portrait = false, cursorGlow = false }: { items: ShowcaseItem[]; portrait?: boolean; cursorGlow?: boolean }) {
  const [chosen, setChosen] = useState(items[0]?.id);
  const active = items.some((item) => item.id === chosen) ? chosen : items[0]?.id;
  const [zoomed, setZoomed] = useState<string | null>(null);
  // Pan target and current position live in refs and are eased per frame, so panning stays smooth without re-rendering.
  const target = useRef({ x: 50, y: 50 });
  const current = useRef({ x: 50, y: 50 });
  const photo = useRef<HTMLImageElement | null>(null);
  const frame = useRef(0);
  const tick = () => {
    const c = current.current, t = target.current;
    c.x += (t.x - c.x) * 0.15; c.y += (t.y - c.y) * 0.15;
    if (photo.current) photo.current.style.transformOrigin = `${c.x}% ${c.y}%`;
    frame.current = Math.abs(t.x - c.x) + Math.abs(t.y - c.y) > 0.05 ? requestAnimationFrame(tick) : 0;
  };
  const aim = (x: number, y: number, jump = false) => {
    target.current = { x, y };
    if (jump) current.current = { x, y };
    if (!frame.current) frame.current = requestAnimationFrame(tick);
  };
  useEffect(() => () => cancelAnimationFrame(frame.current), []);
  // Each text band is exactly as tall as its own copy, so the photo above takes the rest; the row is as tall as the longest one needs.
  const root = useRef<HTMLDivElement | null>(null);
  useEffect(() => {
    const el = root.current;
    if (!el) return;
    const bodies = [...el.querySelectorAll<HTMLElement>(".reference-strip-detail-body")];
    const measure = () => {
      let tallest = 0;
      for (const body of bodies) {
        const band = body.parentElement;
        const strip = band?.parentElement;
        if (!band || !strip) continue;
        const style = getComputedStyle(band);
        const height = Math.ceil(body.offsetHeight + parseFloat(style.paddingTop) + parseFloat(style.paddingBottom));
        strip.style.setProperty("--detail-h", `${height}px`);
        tallest = Math.max(tallest, height);
      }
      el.style.setProperty("--detail-max", `${tallest}px`);
    };
    const observer = new ResizeObserver(measure);
    for (const body of bodies) observer.observe(body);
    measure();
    return () => observer.disconnect();
  }, [items]);
  const resetZoom = () => setZoomed(null);
  return (
    <div ref={root} className={cn("reference-showcase", portrait && "video-showcase")} style={{ "--strips": items.length } as CSSProperties}>
      {items.map((item) => {
        const open = active === item.id;
        return (
          <div key={item.id} className="reference-strip" data-open={open} onMouseLeave={() => { if (zoomed === item.id) resetZoom(); }} onMouseEnter={(event) => {
            if (zoomed !== item.id) resetZoom();
            if (event.currentTarget.ownerDocument.defaultView?.matchMedia("(hover: hover)").matches) setChosen(item.id);
          }}>
            <div className="reference-strip-image">
              <img {...responsive(item.image, "(min-width: 1280px) 1280px, 100vw")} alt={item.name} decoding="async" loading="lazy" className="reference-strip-photo" data-zoomed={zoomed === item.id}
                ref={open ? photo : undefined} />
            </div>
            {zoomed === item.id && (
              <div className="reference-strip-pan" aria-hidden="true"
                onMouseMove={(e) => {
                  const r = e.currentTarget.getBoundingClientRect();
                  aim(((e.clientX - r.left) / r.width) * 100, ((e.clientY - r.top) / r.height) * 100);
                }}
                onMouseLeave={(e) => {
                  const next = e.relatedTarget;
                  if (next instanceof Node && e.currentTarget.parentElement?.querySelector(".reference-strip-zoom")?.contains(next)) return;
                  resetZoom();
                }}
                onClick={resetZoom} />
            )}
            {open && (
              <Button type="button" size="icon" variant="secondary" aria-label={zoomed === item.id ? "Oddialiť obrázok" : "Priblížiť obrázok"} aria-pressed={zoomed === item.id}
                className="reference-strip-zoom"
                onClick={(e) => {
                  if (zoomed === item.id) return resetZoom();
                  const r = e.currentTarget.parentElement?.querySelector(".reference-strip-image")?.getBoundingClientRect();
                  if (r) aim(((e.clientX - r.left) / r.width) * 100, ((e.clientY - r.top) / r.height) * 100, true);
                  setZoomed(item.id);
                }}>
                {zoomed === item.id ? <ZoomOut aria-hidden="true" className="size-5" /> : <ZoomIn aria-hidden="true" className="size-5" />}
              </Button>
            )}
            <Button variant="ghost" aria-label={item.name} aria-expanded={open} aria-controls={`showcase-${item.id}`} onFocus={() => setChosen(item.id)} onClick={() => setChosen(item.id)} className="reference-strip-trigger">
              <span className="reference-strip-name">{item.name}</span>
              {!open && <ArrowUpRight aria-hidden="true" className="size-5 shrink-0" />}
            </Button>
            <div id={`showcase-${item.id}`} aria-hidden={!open} inert={!open} className={cn("reference-strip-detail", cursorGlow && "cursor-follow-glow isolate overflow-hidden")} {...(cursorGlow ? cursorGlowHandlers : {})}>
              <div className="reference-strip-detail-body">{item.detail}</div>
            </div>
          </div>
        );
      })}
    </div>
  );
}
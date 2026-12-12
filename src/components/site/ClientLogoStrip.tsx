import { useEffect, useRef, type CSSProperties, type PointerEvent } from "react";
import { logos } from "@/lib/media";
import { Container } from "./ui";
import { responsive } from "@/lib/image";

function logoSize(width: number, ratio: string) {
  const [w = 1, h = 1] = ratio.split("/").map(Number);
  return { width: Math.round(width), height: Math.round((width * h) / w) };
}

/** Drag changes the loop's playhead, so resuming never jumps back to its old position. */
/** `glass` lets a video behind the strip show through, blurred, like the homepage hero statistics; otherwise the band is solid. */
export function ClientLogoStrip({ glass }: { glass?: boolean } = {}) {
  const track = useRef<HTMLDivElement>(null);
  const drag = useRef<{ id: number; x: number; time: number; animation: Animation; msPerPixel: number; lastX: number; lastAt: number; velocity: number } | null>(null);
  const momentumFrame = useRef<number | null>(null);

  useEffect(() => () => {
    if (momentumFrame.current !== null) cancelAnimationFrame(momentumFrame.current);
  }, []);

  function startDrag(event: PointerEvent<HTMLDivElement>) {
    if (event.button !== 0) return;
    const element = track.current;
    const animation = element?.getAnimations()[0];
    if (!element || !animation || typeof animation.currentTime !== "number") return;
    const duration = animation.effect?.getComputedTiming().duration;
    const width = element.scrollWidth / 2;
    if (typeof duration !== "number" || !width) return;
    if (momentumFrame.current !== null) cancelAnimationFrame(momentumFrame.current);
    momentumFrame.current = null;
    animation.pause();
    animation.playbackRate = 1;
    delete event.currentTarget.dataset['coasting'];
    drag.current = { id: event.pointerId, x: event.clientX, time: animation.currentTime, animation, msPerPixel: duration / width, lastX: event.clientX, lastAt: performance.now(), velocity: 0 };
    event.currentTarget.setPointerCapture(event.pointerId);
    event.currentTarget.dataset['dragging'] = "true";
  }

  function moveDrag(event: PointerEvent<HTMLDivElement>) {
    const state = drag.current;
    if (!state || state.id !== event.pointerId) return;
    const duration = state.animation.effect?.getComputedTiming().duration;
    if (typeof duration !== "number") return;
    const time = state.time - (event.clientX - state.x) * state.msPerPixel;
    state.animation.currentTime = ((time % duration) + duration) % duration;
    const now = performance.now();
    const elapsed = now - state.lastAt;
    if (elapsed > 0) {
      const speed = (event.clientX - state.lastX) / elapsed;
      state.velocity = state.velocity * .25 + speed * .75;
    }
    state.lastX = event.clientX;
    state.lastAt = now;
  }

  function endDrag(event: PointerEvent<HTMLDivElement>) {
    const state = drag.current;
    if (!state || state.id !== event.pointerId) return;
    drag.current = null;
    delete event.currentTarget.dataset['dragging'];
    if (event.currentTarget.hasPointerCapture(event.pointerId)) event.currentTarget.releasePointerCapture(event.pointerId);
    // A held pointer or cancelled gesture must not launch an old flick.
    if (event.type !== "pointerup" || performance.now() - state.lastAt > 100 || Math.abs(state.velocity) < .08) {
      state.animation.playbackRate = 1;
      if (!event.currentTarget.matches(':hover')) state.animation.play();
      return;
    }
    event.currentTarget.dataset['coasting'] = "true";
    const initialRate = Math.max(-32, Math.min(32, -state.velocity * state.msPerPixel));
    const started = performance.now();
    const animation = state.animation;
    const duration = animation.effect?.getComputedTiming().duration;
    if (typeof duration !== "number") return;
    const durationMs = duration;
    let previous = started;
    animation.pause();
    animation.playbackRate = initialRate;
    function slowDown(now: number) {
      const excess = (initialRate - 1) * Math.exp(-(now - started) / 420);
      animation.playbackRate = 1 + excess;
      const current = typeof animation.currentTime === "number" ? animation.currentTime : 0;
      const next = current + (now - previous) * (1 + excess);
      animation.currentTime = ((next % durationMs) + durationMs) % durationMs;
      previous = now;
      if (Math.abs(excess) < .015) {
        animation.playbackRate = 1;
        animation.play();
        momentumFrame.current = null;
        return;
      }
      momentumFrame.current = requestAnimationFrame(slowDown);
    }
    momentumFrame.current = requestAnimationFrame(slowDown);
  }

  return (
    <div className={glass ? "dark relative bg-transparent" : "dark bg-background"}>
      <div className={glass ? "bg-muted/75 py-10 backdrop-blur-md" : "bg-hero-band py-10"}>
        <Container>
          <div className="client-logo-window" onPointerDown={startDrag} onPointerMove={moveDrag} onPointerUp={endDrag} onPointerCancel={endDrag} onLostPointerCapture={endDrag} onPointerEnter={(event) => {
            if (momentumFrame.current === null) {
              delete event.currentTarget.dataset['coasting'];
            }
          }} onPointerLeave={() => {
            if (!drag.current) track.current?.getAnimations()[0]?.play();
          }}>
            <div ref={track} className="client-logo-track">
              {[0, 1].map((copy) => (
                <ul key={copy} aria-hidden={copy === 1 ? true : undefined} className="client-logo-set">
                  {logos.map((logo) => (
                    <li key={logo.name} className="client-logo-item">
                      <img {...responsive(logo.src, `${Math.ceil(logo.opticalWidth)}px`, 384)} {...logoSize(logo.opticalWidth, logo.opticalRatio)} alt={copy === 0 ? logo.name : ""} loading="lazy" decoding="async" draggable={false} style={{ '--logo-width': `${logo.opticalWidth}px`, aspectRatio: logo.opticalRatio } as CSSProperties} className="client-logo-mark object-contain" />
                    </li>
                  ))}
                </ul>
              ))}
            </div>
          </div>
        </Container>
      </div>
    </div>
  );
}
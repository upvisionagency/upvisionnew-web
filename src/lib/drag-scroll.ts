import { useEffect, useRef, type MouseEvent, type PointerEvent } from "react";

/** Mouse dragging augments native touch/trackpad scrolling without capturing the wheel. */
export function useDragScroll<T extends HTMLElement>() {
  const ref = useRef<T>(null);
  const drag = useRef<{ id: number; x: number; lastAt: number; velocity: number; captured: boolean } | null>(null);
  // A press that turned into a drag must not also activate the card under the pointer.
  const dragged = useRef(false);
  const frame = useRef<number | null>(null);

  function stop() {
    if (frame.current !== null) cancelAnimationFrame(frame.current);
    frame.current = null;
    if (ref.current) delete ref.current.dataset['coasting'];
  }

  useEffect(() => stop, []);

  function startDrag(event: PointerEvent<T>) {
    if (event.pointerType !== "mouse" || event.button !== 0) return;
    // Native video controls keep their own pointer handling.
    if (event.target instanceof Element && event.target.closest("video")) return;
    dragged.current = false;
    stop();
    event.preventDefault();
    event.currentTarget.focus({ preventScroll: true });
    drag.current = { id: event.pointerId, x: event.clientX, lastAt: performance.now(), velocity: 0, captured: false };
  }

  function moveDrag(event: PointerEvent<T>) {
    const state = drag.current;
    if (!state || state.id !== event.pointerId) return;
    const element = event.currentTarget;
    if (!state.captured) {
      // Capture only once the pointer really moves, so a plain click still reaches the card.
      if (Math.abs(state.x - event.clientX) < 5) return;
      state.captured = true;
      dragged.current = true;
      element.dataset['dragging'] = "true";
      element.setPointerCapture(event.pointerId);
    }
    const delta = state.x - event.clientX;
    const now = performance.now();
    const elapsed = now - state.lastAt;
    const previous = element.scrollLeft;
    element.scrollLeft = Math.max(0, Math.min(element.scrollWidth - element.clientWidth, previous + delta));
    if (elapsed > 0) state.velocity = state.velocity * .25 + ((element.scrollLeft - previous) / elapsed) * .75;
    state.x = event.clientX;
    state.lastAt = now;
  }

  function endDrag(event: PointerEvent<T>) {
    const state = drag.current;
    if (!state || state.id !== event.pointerId) return;
    const element = event.currentTarget;
    drag.current = null;
    if (!state.captured) return;
    delete element.dataset['dragging'];
    const now = performance.now();
    const coast = event.type === "pointerup" && now - state.lastAt < 100 && Math.abs(state.velocity) > .08 && !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    // Keep snapping disabled through the handoff from dragging to momentum.
    if (coast) element.dataset['coasting'] = "true";
    if (element.hasPointerCapture(event.pointerId)) element.releasePointerCapture(event.pointerId);
    if (!coast) return;
    let velocity = Math.max(-2.5, Math.min(2.5, state.velocity));
    let previousAt = now;
    function slowDown(time: number) {
      const elapsed = Math.min(time - previousAt, 50);
      previousAt = time;
      const previous = element.scrollLeft;
      element.scrollLeft = Math.max(0, Math.min(element.scrollWidth - element.clientWidth, previous + velocity * elapsed));
      velocity *= Math.exp(-elapsed / 300);
      if (Math.abs(velocity) < .02 || Math.abs(element.scrollLeft - previous) < .1) {
        stop();
        return;
      }
      frame.current = requestAnimationFrame(slowDown);
    }
    frame.current = requestAnimationFrame(slowDown);
  }

  return { ref, stop, handlers: { onPointerDown: startDrag, onPointerMove: moveDrag, onPointerUp: endDrag, onPointerCancel: endDrag, onLostPointerCapture: endDrag, onWheel: stop,
    onClickCapture: (event: MouseEvent<T>) => {
      if (!dragged.current) return;
      dragged.current = false;
      event.preventDefault();
      event.stopPropagation();
    } } };
}
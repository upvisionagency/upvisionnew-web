import { useEffect, useRef } from "react";

/** Reveal complete text nodes using their measured character ranges, preserving translations and wrapping. */
export function useHeroTyping(contentKey: string, animated = true) {
  const ref = useRef<HTMLHeadingElement>(null);
  useEffect(() => {
    const heading = ref.current;
    if (!heading || !animated) return;
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)");
    let frame = 0;
    let timer = 0;
    let completionTimer = 0;
    let disposed = false;
    let entered = false;
    const finish = () => {
      cancelAnimationFrame(frame);
      window.clearTimeout(completionTimer);
      heading.dataset['typing'] = "false";
      heading.dataset['complete'] = "true";
      heading.querySelectorAll<HTMLElement>("[data-type-line]").forEach((line) => { line.style.clipPath = ""; });
    };
    const start = () => {
      cancelAnimationFrame(frame);
      window.clearTimeout(completionTimer);
      if (disposed || !entered) return;
      if (reduced.matches) return finish();
      const lines = Array.from(heading.querySelectorAll<HTMLElement>("[data-type-line]"));
      const segments = lines.flatMap((line) => {
        const node = line.querySelector("[data-type-text]")?.firstChild;
        if (!node || node.nodeType !== Node.TEXT_NODE) return [];
        const text = node.textContent ?? "";
        let offset = 0;
        const ends = Array.from(text).map((character) => { offset += character.length; return offset; });
        return [{ line, node, ends }];
      });
      const total = segments.reduce((sum, segment) => sum + segment.ends.length, 0);
      if (!total) return finish();
      const cursor = heading.querySelector<HTMLElement>("[data-type-cursor]");
      heading.dataset['typing'] = "true";
      heading.dataset['complete'] = "false";
      for (const { line } of segments) line.style.clipPath = "inset(0 100% 0 0)";
      const duration = Math.min(1300, Math.max(650, total * 24));
      let previous = -1;
      const began = performance.now();
      const paint = (now: number) => {
        const count = Math.min(total, Math.floor(((now - began) / duration) * total));
        if (count !== previous) {
          previous = count;
          let remaining = count;
          let caretRect: DOMRect | undefined;
          for (const { line, node, ends } of segments) {
            const visible = Math.min(remaining, ends.length);
            remaining -= visible;
            if (!visible) { line.style.clipPath = "inset(0 100% 0 0)"; continue; }
            const range = document.createRange();
            range.setStart(node, 0);
            range.setEnd(node, ends[visible - 1] ?? 0);
            const rects = Array.from(range.getClientRects());
            const last = rects.at(-1);
            if (!last) continue;
            caretRect = last;
            const box = line.getBoundingClientRect();
            const top = Math.max(0, last.top - box.top);
            const bottom = Math.min(box.height, last.bottom - box.top + 2);
            const right = Math.min(box.width, last.right - box.left + 2);
            line.style.clipPath = visible === ends.length ? "none" : `polygon(0 0,100% 0,100% ${top}px,${right}px ${top}px,${right}px ${bottom}px,0 ${bottom}px)`;
          }
          if (cursor && caretRect) {
            const box = heading.getBoundingClientRect();
            cursor.style.left = `${Math.min(caretRect.right - box.left, box.width - cursor.offsetWidth)}px`;
            cursor.style.top = `${caretRect.top - box.top}px`;
            cursor.style.height = `${caretRect.height}px`;
            cursor.style.visibility = "visible";
          }
        }
        if (count < total) frame = requestAnimationFrame(paint);
        else completionTimer = window.setTimeout(() => {
          if (disposed) return;
          if (cursor) cursor.style.visibility = "hidden";
          completionTimer = window.setTimeout(() => {
            if (!disposed) heading.dataset['complete'] = "true";
          }, 180);
        }, 1000);
      };
      if (cursor) cursor.style.visibility = "hidden";
      frame = requestAnimationFrame(paint);
    };
    const schedule = () => {
      window.clearTimeout(timer);
      window.clearTimeout(completionTimer);
      timer = window.setTimeout(start, 80);
    };
    const intersection = new IntersectionObserver((entries) => {
      if (!entries.some((entry) => entry.isIntersecting)) return;
      entered = true;
      intersection.disconnect();
      void document.fonts.ready.then(() => { if (!disposed) schedule(); });
    });
    intersection.observe(heading);
    // The language picker translates complete text nodes; restart for the translated headline.
    const mutations = new MutationObserver(schedule);
    mutations.observe(heading, { subtree: true, characterData: true, childList: true });
    reduced.addEventListener("change", schedule);
    return () => {
      disposed = true;
      cancelAnimationFrame(frame);
      window.clearTimeout(timer);
      window.clearTimeout(completionTimer);
      intersection.disconnect();
      mutations.disconnect();
      reduced.removeEventListener("change", schedule);
    };
  }, [contentKey, animated]);
  return ref;
}
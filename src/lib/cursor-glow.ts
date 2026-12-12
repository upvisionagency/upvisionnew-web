import type { PointerEvent } from "react";

/** Mouse-only radial light: update CSS variables directly so movement never re-renders React. */
export function moveCursorGlow(event: PointerEvent<HTMLElement>) {
  if (event.pointerType !== "mouse") return;
  const element = event.currentTarget;
  const bounds = element.getBoundingClientRect();
  element.style.setProperty("--cursor-glow-x", `${event.clientX - bounds.left}px`);
  element.style.setProperty("--cursor-glow-y", `${event.clientY - bounds.top}px`);
  element.dataset["cursorGlow"] = "on";
}

export function clearCursorGlow(event: PointerEvent<HTMLElement>) {
  event.currentTarget.removeAttribute("data-cursor-glow");
}

export const cursorGlowHandlers = {
  onPointerMove: moveCursorGlow,
  onPointerLeave: clearCursorGlow,
  onPointerCancel: clearCursorGlow,
};

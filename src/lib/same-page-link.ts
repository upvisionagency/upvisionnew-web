import type { MouseEvent } from "react";

/** The homepage logo deliberately starts a fresh document only when already home. */
export function shouldReloadHomeLogo(pathname: string) {
  return pathname === "/";
}

/** The link a click landed on, if any. */
export function clickedLink(event: MouseEvent<HTMLElement>) {
  return event.target instanceof Element ? event.target.closest("a") : null;
}

/** True when the link leads to exactly the page already open, so the router has nothing to navigate to. */
export function isCurrentPage(link: HTMLAnchorElement, current: Pick<Location, "origin" | "pathname" | "search">) {
  return link.origin === current.origin && link.pathname === current.pathname && link.search === current.search && !link.hash && !link.target;
}

/** A link to the page already open would otherwise do nothing visible: take the visitor back to the top. */
export function returnToTopOnCurrentPageLink(event: MouseEvent<HTMLElement>) {
  const link = clickedLink(event);
  if (!link || !isCurrentPage(link, window.location)) return;
  requestAnimationFrame(() => requestAnimationFrame(() => window.scrollTo({ top: 0, behavior: "instant" })));
}

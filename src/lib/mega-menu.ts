// Keep lower menu options usable on shorter screens; dismiss only over empty space.
export function shouldDismissMegaMenu(pointerY: number, viewportHeight: number, overContent: boolean) {
  return !overContent && pointerY >= viewportHeight * (2 / 3);
}

export type NavigationTone = "white" | "light" | "dark" | "soft" | "red";

export function sectionNavigationTone(classes: string, dark: boolean): NavigationTone {
  const tokens = new Set(classes.split(/\s+/));
  if (tokens.has("bg-primary")) return "red";
  if (tokens.has("bg-ink-soft")) return "soft";
  if (tokens.has("bg-card") && !dark) return "white";
  return dark ? "dark" : "light";
}

export function navigationTone(menuOpen: boolean, sectionTone: NavigationTone): NavigationTone {
  return menuOpen ? "white" : sectionTone;
}
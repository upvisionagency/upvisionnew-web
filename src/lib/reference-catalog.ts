import { homeReferences, references } from "@/content/references";

/** The catalog shows four desktop rows of two projects. */
export const REFERENCE_PAGE_SIZE = 8;

const featuredSlugs = new Set(homeReferences.map((reference) => reference.slug));
/** Lead with the homepage's curated projects, retaining every other case in its original order. */
export const catalogReferences = [
  ...homeReferences,
  ...references.filter((reference) => !featuredSlugs.has(reference.slug)),
];

/** Keep the homepage selection full, replacing the current story with the next catalog case. */
export function relatedShowcaseReferences(currentSlug: string) {
  return catalogReferences.filter((reference) => reference.slug !== currentSlug).slice(0, homeReferences.length);
}
/** Splits a list into pages; an out-of-range page number falls back to the nearest real page. */
export function paginate<T>(list: T[], requested: number, size: number): { items: T[]; page: number; pages: number } {
  const pages = Math.max(1, Math.ceil(list.length / size));
  const page = Math.min(pages, Math.max(1, Math.trunc(requested) || 1));
  return { items: list.slice((page - 1) * size, page * size), page, pages };
}

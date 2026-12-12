// Responsive images through Vercel Image Optimization (resized, WebP/AVIF, cached at the edge).
// Media still lives in Lovable storage, so the optimizer fetches it from the published Lovable
// site (allowed in vite.config.ts -> nitro.vercel.config.images). Outside a Vercel build the
// helpers return the original URL, so Lovable previews keep working unchanged.
const enabled = import.meta.env["VITE_IMAGE_CDN"] === "vercel";
const ORIGIN = "https://upvisionnew.lovable.app";

/** Widths the optimizer accepts; must match `images.sizes` in vite.config.ts. */
export const IMAGE_WIDTHS = [96, 128, 192, 256, 384, 512, 640, 828, 1080, 1280, 1600, 1920] as const;

function optimizable(url: string): boolean {
  return enabled && url.startsWith("/__l5e/") && !/\.(svg|gif)(\?|$)/i.test(url);
}

export function imageUrl(url: string, width: number, quality = 75): string {
  if (!optimizable(url)) return url;
  return `/_vercel/image?url=${encodeURIComponent(ORIGIN + url)}&w=${width}&q=${quality}`;
}

/**
 * Props for an <img>: `sizes` is the CSS size hint, `max` caps the largest candidate (the
 * source's own width, or what the layout can ever need).
 */
export function responsive(url: string, sizes: string, max = 1920): { src: string; srcSet?: string; sizes?: string } {
  if (!optimizable(url)) return { src: url };
  const widths = IMAGE_WIDTHS.filter((w) => w <= max);
  return {
    src: imageUrl(url, widths[widths.length - 1] ?? max),
    srcSet: widths.map((w) => `${imageUrl(url, w)} ${w}w`).join(", "),
    sizes,
  };
}

// @lovable.dev/vite-tanstack-config already includes the following — do NOT add them manually
// or the app will break with duplicate plugins:
//   - TanStack devtools (dev-only, first), tanstackStart, viteReact, tailwindcss, tsConfigPaths,
//     nitro (build-only using cloudflare as a default target), VITE_* env injection, @ path alias,
//     React/TanStack dedupe, error logger plugins, and sandbox detection (port/host/strictPort).
// Never set ssr.external or resolve.external: the Worker has no runtime module resolution, so
// the build fails. Never add compression (compressPublicAssets, vite-plugin-compression):
// hosting already compresses at the edge.
// You can pass additional config via defineConfig({ vite: { ... }, etc... }) if needed.
import path from "node:path";
import { defineConfig } from "@lovable.dev/vite-tanstack-config";

// Public build-time defaults for hosts without Environment Variables (e.g. Vercel).
// Only browser-safe values: Supabase URL, publishable key, and the forms endpoint on Lovable.
process.env.VITE_SUPABASE_URL ||= "https://walpqrsgejwecfldrhfa.supabase.co";
process.env.VITE_SUPABASE_PUBLISHABLE_KEY ||= "sb_publishable_XbTtuXe7laiLQT9wCTpTdQ_QKvFhvhF";
process.env.VITE_FORMS_ENDPOINT ||= "https://upvisionnew.lovable.app/api/public/forms";
// On Vercel, images go through Vercel Image Optimization (see src/lib/image.ts).
process.env.VITE_IMAGE_CDN ||= process.env.VERCEL ? "vercel" : "";

// App code builds its elements through src/lib/jsx, which keeps prepositions off line ends
// identically on the server and in the browser (see src/lib/typography.ts). The pragma is the one
// switch every JSX compiler honours, so dev, SSR and the production build all agree.
const jsxDir = path.resolve(import.meta.dirname, "src/lib/jsx");
const srcDir = path.resolve(import.meta.dirname, "src") + path.sep;
const typesetJsx = {
  name: "upvision-typeset-jsx",
  enforce: "pre" as const,
  transform(code: string, id: string) {
    const file = id.split("?")[0] ?? id;
    if (!file.endsWith(".tsx") || !file.startsWith(srcDir) || file.startsWith(jsxDir)) return null;
    return { code: `/** @jsxImportSource @/lib/jsx */ ${code}`, map: null };
  },
};

export default defineConfig({
  vite: { plugins: [typesetJsx] },
  // Outside Lovable hosting (e.g. Vercel) images and videos still live in Lovable storage:
  // asset pointers use relative /__l5e/ URLs, so proxy them to the published Lovable site.
  nitro: {
    routeRules: {
      // Security headers for every response. No script allow-list (CSP script-src) yet: tag manager
      // and ad tools will add their own hosts; until then the policy only blocks framing and plugins.
      "/**": {
        headers: {
          "Strict-Transport-Security": "max-age=63072000; includeSubDomains",
          "X-Content-Type-Options": "nosniff",
          "X-Frame-Options": "SAMEORIGIN",
          "Referrer-Policy": "strict-origin-when-cross-origin",
          "Permissions-Policy": "camera=(), microphone=(), geolocation=(), payment=(), usb=(), interest-cohort=()",
          "Content-Security-Policy": "frame-ancestors 'self'; object-src 'none'; base-uri 'self'; upgrade-insecure-requests",
        },
      },
      "/__l5e/**": { proxy: "https://upvisionnew.lovable.app/__l5e/**" },
    },
    // Vercel Image Optimization; sizes must match IMAGE_WIDTHS in src/lib/image.ts.
    vercel: {
      config: {
        images: {
          sizes: [96, 128, 192, 256, 384, 512, 640, 828, 1080, 1280, 1600, 1920],
          formats: ["image/avif", "image/webp"],
          minimumCacheTTL: 2678400,
          domains: ["upvisionnew.lovable.app"],
        },
      },
    },
  },
  tanstackStart: {
    // Redirect TanStack Start's bundled server entry to src/server.ts (our SSR error wrapper).
    // nitro/vite builds from this
    server: { entry: "server" },
  },
});

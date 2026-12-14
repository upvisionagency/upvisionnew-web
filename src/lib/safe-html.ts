/**
 * Article paragraphs come from the database as small HTML fragments (bold, italics, code, line breaks
 * and links, optionally opening in a new tab). They are rendered as HTML, so anything outside that allow-list is turned into plain text:
 * a script tag, an event handler or a javascript: link written into the database can never run.
 * Works on the server and in the browser alike (no DOM needed), so SSR and hydration stay identical.
 */
const SIMPLE_TAGS = new Set(["strong", "b", "em", "i", "code", "br", "sup", "sub"]);
const SAFE_HREF = /^(?:https?:\/\/|mailto:|tel:|\/(?!\/)|#)/i;

const escapeText = (text: string) => text.replace(/</g, "&lt;").replace(/>/g, "&gt;");
const escapeAttr = (value: string) =>
  value.replace(/&(?![a-z0-9#]+;)/gi, "&amp;").replace(/"/g, "&quot;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

function decodeEntities(value: string): string {
  return value
    .replace(/&#x([0-9a-f]+);?/gi, (_, hex: string) => String.fromCodePoint(parseInt(hex, 16)))
    .replace(/&#(\d+);?/g, (_, dec: string) => String.fromCodePoint(Number(dec)))
    .replace(/&(?:amp|quot|apos|lt|gt);/gi, (entity) => ({ "&amp;": "&", "&quot;": '"', "&apos;": "'", "&lt;": "<", "&gt;": ">" })[entity.toLowerCase()]!);
}

function safeHref(raw: string): string | null {
  // Browsers ignore control characters and whitespace inside a scheme, so compare without them.
  const href = decodeEntities(raw).replace(/[\u0000- \u007f]/g, "");
  return SAFE_HREF.test(href) ? href : null;
}

function rebuildTag(tag: string): string | null {
  const match = /^<(\/)?([a-zA-Z][a-zA-Z0-9]*)(\s[^>]*|\/)?>$/.exec(tag);
  if (!match) return null;
  const [, closing, rawName, attrs = ""] = match;
  const name = rawName!.toLowerCase();
  if (SIMPLE_TAGS.has(name)) return closing ? (name === "br" ? "" : `</${name}>`) : name === "br" ? "<br>" : `<${name}>`;
  if (name !== "a") return null;
  if (closing) return "</a>";
  const hrefMatch = /\shref\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'>]+))/i.exec(attrs);
  const href = hrefMatch ? safeHref(hrefMatch[1] ?? hrefMatch[2] ?? hrefMatch[3] ?? "") : null;
  if (!href) return "<a>";
  // A link that opened a new tab keeps doing so, always without giving that tab access to this page.
  const newTab = /\starget\s*=\s*["']?_blank\b/i.test(attrs);
  return `<a href="${escapeAttr(href)}"${newTab ? ' target="_blank" rel="noopener noreferrer"' : ""}>`;
}

/** Keeps only the allowed inline tags; everything else is shown as text. */
export function sanitizeInlineHtml(html: string): string {
  let out = "";
  let last = 0;
  for (const match of html.matchAll(/<[^<>]*>/g)) {
    const index = match.index ?? 0;
    out += escapeText(html.slice(last, index));
    // Comments, doctype and unknown tags are dropped entirely; their text content stays.
    out += rebuildTag(match[0]) ?? (/^<\/?[a-zA-Z!?]/.test(match[0]) ? "" : escapeText(match[0]));
    last = index + match[0].length;
  }
  return out + escapeText(html.slice(last));
}

import { bindShortWords, bindShortWordsInHtml } from "@/lib/typography";
import { sanitizeInlineHtml } from "@/lib/safe-html";
import type { ArticleBlock } from "@/content/articles";
import { SectionHeading } from "@/components/site/ui";
import { responsive } from "@/lib/image";

function InlineText({ text }: { text: string }) {
  return text.split(/(https?:\/\/[^\s]+)/g).map((part, index) =>
    /^https?:\/\//.test(part) ? (
      <a key={index} href={part} target="_blank" rel="noreferrer" className="break-all text-primary underline underline-offset-4">{part}</a>
    ) : bindShortWords(part), // returned text bypasses element creation, so it is typeset here
  );
}

const rich = "[&_a]:text-primary [&_a]:underline [&_a]:underline-offset-4 [&_a]:break-words [&_strong]:font-semibold [&_strong]:text-foreground [&_code]:bg-muted [&_code]:px-1.5 [&_code]:py-0.5 [&_code]:text-[0.9em]";

function ContentImage({ block, paired = false }: { block: Extract<ArticleBlock, { t: "image" }>; paired?: boolean }) {
  return <img {...responsive(block.src, "(min-width: 1024px) 896px, 100vw")} alt={block.alt} decoding="async" loading="lazy" className={paired ? "h-auto w-full" : "my-10 h-auto w-full"} />;
}

/** Shared typography for imported articles and reference case studies. */
export function LongformBody({ blocks }: { blocks: ArticleBlock[] }) {
  return (
    <div className="text-lg leading-relaxed">
      {blocks.map((block, index) => {
        if (block.t === "p") return block.html
          ? <p key={index} className={`mt-6 text-foreground/85 ${rich}`} dangerouslySetInnerHTML={{ __html: bindShortWordsInHtml(sanitizeInlineHtml(block.html)) }} />
          : <p key={index} className="mt-6 text-foreground/85"><InlineText text={block.text} /></p>;
        if (block.t === "h2") return <SectionHeading key={index} className="mt-14">{block.text}</SectionHeading>;
        if (block.t === "h3") return <h3 key={index} className="mt-10 text-2xl font-semibold leading-snug">{block.text}</h3>;
        if (block.t === "ul" || block.t === "ol") {
          const List = block.t === "ul" ? "ul" : "ol";
          return <List key={index} className={`mt-6 space-y-3 pl-6 marker:text-primary ${block.t === "ul" ? "list-disc" : "list-decimal"}`}>{block.items.map((item, i) => block.html?.[i]
            ? <li key={i} className={rich} dangerouslySetInnerHTML={{ __html: bindShortWordsInHtml(sanitizeInlineHtml(block.html[i]!)) }} />
            : <li key={i}><InlineText text={item} /></li>)}</List>;
        }
        if (block.t === "quote") return <blockquote key={index} className="my-12 border-l-4 border-primary pl-8 text-2xl font-semibold leading-snug">{block.text}</blockquote>;
        if (block.t === "dl") return <div key={index} className="mt-6 space-y-5">{block.items.map((item) => <p key={item.term}><strong>{item.term}</strong> <span className="text-foreground/85">{item.text}</span></p>)}</div>;
        if (block.t === "table") {
          return (
            <div key={index} className="my-10 overflow-x-auto">
              <table className="w-full min-w-[32rem] border-collapse text-left text-base">
                {block.head.length ? <thead><tr>{block.head.map((cell, i) => <th key={i} scope="col" className="bg-muted p-4 font-semibold">{cell}</th>)}</tr></thead> : null}
                <tbody>{block.rows.map((row, r) => <tr key={r} className="border-b border-border">{row.map((cell, i) => <td key={i} className={`p-4 align-top ${!block.head.length && r === 0 ? "bg-muted font-semibold" : "text-foreground/85"}`}>{cell}</td>)}</tr>)}</tbody>
              </table>
            </div>
          );
        }
        if (block.t !== "image") return null;
        if (blocks[index - 1]?.t === "image") return null;
        if (blocks[index + 1]?.t === "image") {
          const next = blocks[index + 1] as Extract<ArticleBlock, { t: "image" }>;
          return <div key={index} className="my-10 grid gap-4 sm:grid-cols-2"><ContentImage block={block} paired /><ContentImage block={next} paired /></div>;
        }
        return <ContentImage key={index} block={block} />;
      })}
    </div>
  );
}

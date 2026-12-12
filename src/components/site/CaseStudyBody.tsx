import { Fragment } from "react";
import { Check } from "lucide-react";
import type { ArticleBlock } from "@/content/articles";
import { cn } from "@/lib/utils";
import { LongformBody } from "./LongformBody";
import { Section } from "./ui";
import { responsive } from "@/lib/image";

type Part = { title?: string; blocks: ArticleBlock[] };
type Chapter = Part & { parts: Part[] };

/** Splits blocks at headings of one level; blocks before the first heading stay untitled. */
function splitAt(blocks: ArticleBlock[], level: "h2" | "h3", openingTitle?: string): Part[] {
  const parts: Part[] = [];
  let part: Part = openingTitle ? { title: openingTitle, blocks: [] } : { blocks: [] };
  for (const block of blocks) {
    if (block.t === level) {
      if (part.blocks.length) parts.push(part);
      part = { title: block.text, blocks: [] };
    } else part.blocks.push(block);
  }
  if (part.blocks.length) parts.push(part);
  return parts;
}

type ListBlock = Extract<ArticleBlock, { t: "ul" | "ol" }>;
const isList = (block: ArticleBlock): block is ListBlock => block.t === "ul" || block.t === "ol";
const isImage = (block: ArticleBlock) => block.t === "image";
const plainTitle = (title?: string) => (title ?? "").replace(/^\d+\.\s*/, "");

/** Copy of one chapter: paragraphs stay whole and bullet lists become small tiles, in the original order. */
function Copy({ blocks }: { blocks: ArticleBlock[] }) {
  const groups: ArticleBlock[][] = [];
  for (const block of blocks.filter((item) => !isImage(item))) {
    const last = groups[groups.length - 1];
    if (last && !isList(block) && !isList(last[0]!)) last.push(block);
    else groups.push([block]);
  }
  return (
    <div className="grid min-w-0 gap-6">
      {groups.map((group, index) => {
        const head = group[0];
        return head && isList(head) ? (
          <ul key={index} className="grid gap-2 sm:grid-cols-2">
            {head.items.map((item) => (
              <li key={item} className="flex gap-3 bg-surface p-4">
                <Check aria-hidden="true" className="mt-0.5 size-5 shrink-0 text-primary" />
                <span className="min-w-0 leading-relaxed">{item.replace(/,$/, "")}</span>
              </li>
            ))}
          </ul>
        ) : <div key={index} className="case-study-copy min-w-0"><LongformBody blocks={group} /></div>;
      })}
    </div>
  );
}

/** The one chapter block of every reference, the result included: number and title on the left, copy on the right, open on white. */
function ChapterBlock({ chapter, n }: { chapter: Chapter; n: number }) {
  const heading = (
    <div className="min-w-0 break-words lg:sticky lg:top-32 lg:self-start">
      <span aria-hidden="true" className="tabular mb-6 flex size-11 items-center justify-center bg-primary text-sm font-bold text-primary-foreground">{String(n).padStart(2, "0")}</span>
      <h2 className="text-2xl font-semibold leading-snug sm:text-3xl">{plainTitle(chapter.title)}</h2>
    </div>
  );
  const hasCopy = chapter.blocks.some((block) => !isImage(block));
  const copy = (
    <div className="grid min-w-0 gap-8">
      {hasCopy ? <Copy blocks={chapter.blocks}  /> : null}
      {chapter.parts.map((part, index) => (
        <div key={index} className={cn("grid min-w-0 gap-4", (hasCopy || index > 0) && "border-t border-border pt-8")}>
          {part.title ? <h3 className="text-xl font-semibold leading-snug">{plainTitle(part.title)}</h3> : null}
          <Copy blocks={part.blocks}  />
        </div>
      ))}
    </div>
  );
  return (
    <article className={cn("grid min-w-0 gap-6 lg:grid-cols-[minmax(0,0.8fr)_minmax(0,1.2fr)] lg:gap-16", "py-8 sm:py-10")}>
      {heading}
      {copy}
    </article>
  );
}

/** One template for every reference: the same chapter block for each chapter, with its images right below it. Nothing depends on which client it is. */
export function CaseStudyBody({ blocks, openingTitle }: { blocks: ArticleBlock[]; openingTitle: string }) {
  // Stories written only with sub-headings are split by them instead.
  const level = blocks.some((block) => block.t === "h2") ? "h2" : "h3";
  const chapters: Chapter[] = splitAt(blocks, level, blocks[0]?.t === level ? undefined : openingTitle).map((chapter) => {
    const [first, ...rest] = level === "h2" ? splitAt(chapter.blocks, "h3") : [{ blocks: chapter.blocks }];
    const intro = first && !first.title ? first : undefined;
    return { ...chapter, blocks: intro?.blocks ?? [], parts: intro ? rest : first ? [first, ...rest] : [] };
  });

  return (
    <Section tone="white" className="py-14 sm:py-20">
      <div className="grid gap-6">
        {chapters.map((chapter, index) => {
          const shots = [...chapter.blocks, ...chapter.parts.flatMap((part) => part.blocks)].filter(isImage);
          return (
            <Fragment key={index}>
              <ChapterBlock chapter={chapter} n={index + 1} />
              {shots.length ? (
                <div className="grid gap-3 sm:grid-cols-2">
                  {shots.map((block, i) => block.t === "image" ? <img key={i} {...responsive(block.src, "(min-width: 1280px) 1280px, 100vw")} alt={block.alt} decoding="async" loading="lazy" className={cn("h-auto w-full", shots.length % 2 === 1 && i === shots.length - 1 && "sm:col-span-2")} /> : null)}
                </div>
              ) : null}
            </Fragment>
          );
        })}
      </div>
    </Section>
  );
}

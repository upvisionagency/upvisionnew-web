import { Link } from "@tanstack/react-router";
import { ArrowUpRight } from "lucide-react";
import type { ArticleSummary } from "@/content/articles";
import { ArticleByline } from "./ArticleByline";
import { cn } from "@/lib/utils";
import { cardArrow, cardTitle } from "./ui";
import { responsive } from "@/lib/image";

export function ArticleCard({ a }: { a: ArticleSummary }) {
  return (
    <Link to="/$slug" params={{ slug: a.slug }} className="group flex flex-col bg-card">
      <div className="overflow-hidden bg-muted">{a.image ? <img {...responsive(a.image, "(min-width: 1024px) 33vw, (min-width: 640px) 50vw, 100vw")} alt="" decoding="async" loading="lazy" className="aspect-[16/9] w-full object-cover transition-transform duration-700 group-hover:scale-105" /> : <div className="aspect-[16/9] w-full" />}</div>
      <div className="flex flex-1 flex-col bg-card p-6 transition-colors duration-300 group-hover:bg-muted">
      <p className="text-sm font-medium text-primary">{a.topics.join(" · ")}</p>
      <h3 className={cn(cardTitle, "mt-2 text-xl font-semibold tracking-normal transition-colors group-hover:text-primary")}>{a.title}</h3>
      <p className="mt-3 line-clamp-3 text-sm leading-relaxed text-muted-foreground">{a.excerpt}</p>
      <div className="mt-auto pt-5">
      <div className="flex items-center justify-between gap-4 border-t border-border pt-4">
        <div className="min-w-0 flex-1"><ArticleByline date={a.date} minutes={a.minutes} className="border-0 pt-0" /></div>
        <ArrowUpRight aria-hidden="true" className={cn(cardArrow, "size-5")} />
      </div>
      </div>
      </div>
    </Link>
  );
}

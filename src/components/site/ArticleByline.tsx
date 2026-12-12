import { UserRound } from "lucide-react";
import { articleAuthor } from "@/content/articles";
import { cn } from "@/lib/utils";

export function ArticleByline({ date, minutes, className }: { date: string; minutes?: number; className?: string }) {
  return (
    <div className={cn("flex min-w-0 items-center gap-3 border-t border-border pt-4", className)}>
      <UserRound aria-hidden="true" className="size-5 shrink-0 text-muted-foreground" strokeWidth={1.5} />
      <div className="min-w-0">
        <p className="text-sm font-medium leading-snug text-foreground">{articleAuthor}</p>
        <p className="mt-1 text-xs leading-relaxed text-muted-foreground">{date}{minutes !== undefined ? ` · ${minutes} min` : ""}</p>
      </div>
    </div>
  );
}
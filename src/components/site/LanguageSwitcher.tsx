import { useEffect, useRef, useState } from "react";
import { setLang, startI18n, useLang, type Lang } from "@/lib/i18n";
import { Check, ChevronDown } from "lucide-react";
import { DropdownMenu, DropdownMenuContent, DropdownMenuItem, DropdownMenuTrigger } from "@/components/ui/dropdown-menu";
import { cn } from "@/lib/utils";
import { Button } from "@/components/ui/button";

/** Language versions offered in the header; the choice is remembered and translates the whole site. */
export const languages = [
  { code: "SK", name: "Slovenčina" },
  { code: "CZ", name: "Čeština" },
  { code: "EN", name: "English" },
  { code: "UA", name: "Українська" },
] as const;

export function LanguageSwitcher({ variant = "menu" }: { variant?: "menu" | "row" }) {
  const lang = useLang();
  const [open, setOpen] = useState(false);
  const closeTimer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const cancelClose = () => {
    if (closeTimer.current) clearTimeout(closeTimer.current);
    closeTimer.current = null;
  };
  const openOnHover = (event: React.PointerEvent) => {
    if (event.pointerType !== "mouse") return;
    cancelClose();
    setOpen(true);
  };
  const closeOnLeave = (event: React.PointerEvent) => {
    if (event.pointerType !== "mouse") return;
    cancelClose();
    closeTimer.current = setTimeout(() => setOpen(false), 180);
  };
  useEffect(() => () => { if (closeTimer.current) clearTimeout(closeTimer.current); }, []);
  useEffect(startI18n, []);
  if (variant === "row") {
    return (
      <div className="grid grid-cols-4 border border-border" role="group" aria-label="Jazyk">
        {languages.map((l) => (
          <Button key={l.code} variant="ghost" type="button" lang={l.code === "CZ" ? "cs" : l.code === "UA" ? "uk" : l.code.toLowerCase()} aria-pressed={lang === l.code} onClick={() => setLang(l.code as Lang)}
            className={cn("h-11 text-sm font-medium transition-colors", lang === l.code ? "bg-foreground text-background" : "text-muted-foreground hover:text-foreground")}>
            {l.code}
          </Button>
        ))}
      </div>
    );
  }
  return (
    <DropdownMenu modal={false} open={open} onOpenChange={(value) => { cancelClose(); setOpen(value); }}>
      <DropdownMenuTrigger onPointerEnter={openOnHover} onPointerLeave={closeOnLeave} className="inline-flex h-12 items-center gap-1.5 px-3 text-sm font-medium text-foreground transition-colors hover:text-primary focus-visible:outline-2 focus-visible:outline-primary" aria-label={`Jazyk: ${lang}`}>
        {lang}<ChevronDown aria-hidden="true" className="size-4" />
      </DropdownMenuTrigger>
      <DropdownMenuContent align="end" className="min-w-40" onPointerEnter={openOnHover} onPointerLeave={closeOnLeave} onCloseAutoFocus={(event) => event.preventDefault()}>
        {languages.map((l) => (
          <DropdownMenuItem key={l.code} onSelect={() => setLang(l.code as Lang)} className="justify-between gap-4">
            <span><span className="font-medium" translate="no">{l.code}</span> <span className="text-muted-foreground">{l.name}</span></span>
            {lang === l.code && <Check aria-hidden="true" className="size-4 text-primary" />}
          </DropdownMenuItem>
        ))}
      </DropdownMenuContent>
    </DropdownMenu>
  );
}

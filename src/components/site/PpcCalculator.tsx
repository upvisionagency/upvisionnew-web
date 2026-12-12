import { useState } from "react";
import { estimatePpc } from "@/lib/ppc";
import { cn } from "@/lib/utils";

const fmt = (n: number) => new Intl.NumberFormat("sk-SK", { maximumFractionDigits: 0 }).format(n);

export function PpcCalculator({ className }: { className?: string }) {
  const [budget, setBudget] = useState(1500);
  const [roas, setRoas] = useState(6);
  const [aov, setAov] = useState(60);
  const { revenue, orders } = estimatePpc(budget, roas, aov);
  const range = "h-1.5 w-full cursor-pointer appearance-none  bg-border accent-primary";
  return (
    <div className={cn("grid overflow-hidden border border-border lg:grid-cols-[minmax(0,1.2fr)_minmax(0,1fr)]", className)}>
      <div className="flex flex-col justify-between gap-9 bg-card p-8 sm:p-10">
        <label className="block">
          <span className="flex items-center justify-between gap-4 text-sm font-semibold"><span>Mesačný rozpočet na reklamu</span><span className="shrink-0 tabular">{fmt(budget)} €</span></span>
          <input type="range" min={300} max={20000} step={100} value={budget} onChange={(e) => setBudget(Number(e.target.value))} className={`${range} mt-4`} />
        </label>
        <label className="block">
          <span className="flex items-center justify-between gap-4 text-sm font-semibold"><span>Cieľová návratnosť (ROAS)</span><span className="shrink-0 tabular">{roas}×</span></span>
          <input type="range" min={1} max={20} step={0.5} value={roas} onChange={(e) => setRoas(Number(e.target.value))} className={`${range} mt-4`} />
        </label>
        <label className="block">
          <span className="flex items-center justify-between gap-4 text-sm font-semibold"><span>Priemerná hodnota objednávky</span><span className="shrink-0 tabular">{fmt(aov)} €</span></span>
          <input type="range" min={10} max={500} step={5} value={aov} onChange={(e) => setAov(Number(e.target.value))} className={`${range} mt-4`} />
        </label>
      </div>
      <div className="flex flex-col justify-between gap-8 border-t border-border bg-card p-8 text-foreground sm:p-10 lg:border-l lg:border-t-0">
        <div>
          <p className="eyebrow text-muted-foreground">Odhad mesačných tržieb z reklamy</p>
          <p className="tabular mt-3 whitespace-nowrap font-display text-5xl font-semibold leading-tight tracking-normal" aria-live="polite">{fmt(revenue)} €</p>
          <p className="eyebrow mt-8 text-muted-foreground">Približne objednávok mesačne</p>
          <p className="tabular mt-3 font-display text-4xl font-semibold">{fmt(orders)}</p>
        </div>
        <p className="max-w-xs text-sm leading-relaxed text-muted-foreground">Orientačný výpočet. Reálnu návratnosť určíme až po audite vašich účtov a webu.</p>
      </div>
    </div>
  );
}

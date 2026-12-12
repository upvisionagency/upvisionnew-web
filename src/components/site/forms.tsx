import { useState, type FormEvent, type ReactNode } from "react";
import { getLang } from "@/lib/i18n";
import type { FormType } from "@/lib/form-schema";
import { pushFormEvent, submitForm } from "@/lib/form-submit";
import { toast } from "sonner";
import { cn } from "@/lib/utils";
import { btn } from "./ui";
import { Button } from "@/components/ui/button";
import { Checkbox } from "@/components/ui/checkbox";
import { Select as SelectRoot, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";

const field = "w-full border border-input bg-card px-4 py-3 text-[15px] text-foreground placeholder:text-muted-foreground/70 transition-colors focus:border-primary focus:outline-hidden focus:ring-2 focus:ring-primary/25";

/** Radix-backed select so the opened list follows the site's styling instead of the browser default popup. */
const NONE = "__none__";

function Select({ name, placeholder, value, onValueChange, options }: { name: string; placeholder: string; value: string; onValueChange: (v: string) => void; options: string[] }) {
  const isPlaceholder = value === NONE;
  return (
    <SelectRoot name={name} value={value} onValueChange={onValueChange}>
      <SelectTrigger className={cn(field, "h-auto cursor-pointer justify-between py-3 text-[15px] font-normal shadow-none", isPlaceholder && "text-muted-foreground/70")}>
        <SelectValue placeholder={placeholder} />
      </SelectTrigger>
      <SelectContent className="border border-border bg-card text-foreground">
        <SelectItem value={NONE} className="px-4 py-2.5 text-[15px] text-muted-foreground focus:bg-muted focus:text-foreground">{placeholder}</SelectItem>
        {options.map((o) => <SelectItem key={o} value={o} className="px-4 py-2.5 text-[15px] focus:bg-muted">{o}</SelectItem>)}
      </SelectContent>
    </SelectRoot>
  );
}

export function Field({ label, children, className }: { label: string; children: ReactNode; className?: string }) {
  return (
    <label className={cn("block", className)}>
      <span className="mb-2 block text-sm font-medium text-muted-foreground">{label}</span>
      {children}
    </label>
  );
}

export const submitError = "Správu sa nepodarilo odoslať. Skúste to znova alebo nám napíšte na jan.majek@upvision.sk.";

/** Real delivery for every form: success shows, and the form clears, only after the endpoint confirms it stored the submission. */
function useFormSubmit(formType: FormType, message: string, onSent?: () => void) {
  const [state, setState] = useState<"idle" | "sending" | "sent" | "error">("idle");
  const submit = async (form: HTMLFormElement, fields: Record<string, string>) => {
    if (state === "sending") return;
    setState("sending");
    const page = window.location.pathname;
    const trap = String(new FormData(form).get("fax") ?? "");
    const ok = await submitForm({ email: "", ...fields, formType, page, lang: getLang(), consent: true, ...(trap ? { trap } : {}) });
    if (!ok) {
      // Entered values stay in place so the visitor can simply try again.
      setState("error");
      toast.error(submitError);
      return;
    }
    form.reset();
    onSent?.();
    setState("sent");
    toast.success(message);
    pushFormEvent(formType, page);
  };
  return { state, submit };
}

/** Honeypot: invisible to people and assistive technology, tempting to bots. */
function Trap() {
  return (
    <div aria-hidden="true" className="absolute -left-[9999px] size-0 overflow-hidden">
      <input type="text" name="fax" tabIndex={-1} autoComplete="off" />
    </div>
  );
}

const text = (data: FormData, name: string) => String(data.get(name) ?? "").trim();

/** Lead form; `variant` controls which fields show. Shared by the homepage audit, ContactSection and Kontakt. */
/** Outcomes offered in the Kontakt form's "Aký výsledok potrebujete?" select. */
export const contactGoals = ["Viac predajov z e-shopu", "Viac dopytov", "Silnejšia značka", "Nový web", "Kompletný marketing na kľúč", "Iné"];

export function LeadForm({ variant = "full", industry, submitLabel = "Odoslať správu", note, success }: { variant?: "full" | "short" | "contact" | "audit"; industry?: string; submitLabel?: string; note?: string; success?: string }) {
  const [industryValue, setIndustryValue] = useState(industry || "");
  const [goalValue, setGoalValue] = useState(NONE);
  const [consent, setConsent] = useState(false);
  const { state, submit } = useFormSubmit(variant, success ?? "Ďakujeme! Ozveme sa vám do 24 hodín.", () => {
    setIndustryValue("");
    setGoalValue(NONE);
    setConsent(false);
  });
  const handleSubmit = (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    if (!consent) return;
    const data = new FormData(e.currentTarget);
    void submit(e.currentTarget, {
      name: text(data, "name"), email: text(data, "email"), phone: text(data, "phone"), web: text(data, "web"),
      industry: variant === "full" ? industryValue.trim() : "", goal: goalValue === NONE ? "" : goalValue, message: text(data, "message"),
    });
  };
  return (
    <form onSubmit={handleSubmit} className="grid gap-5 sm:grid-cols-2">
      <Trap />
      {variant === "contact" && <h2 className="mb-1 text-pretty text-2xl font-semibold leading-snug text-foreground sm:col-span-2 sm:text-3xl">Čo vás na marketingu dnes najviac trápi?</h2>}
      <Field label="Meno"><input required name="name" autoComplete="name" className={field} /></Field>
      <Field label="E-mail"><input required type="email" name="email" autoComplete="email" className={field} /></Field>
      <Field label="Telefón"><input type="tel" name="phone" autoComplete="tel" className={field} /></Field>
      <Field label={variant === "audit" || variant === "contact" ? "Adresa webu" : "Váš web"}><input name="web" placeholder="www.vasafirma.sk" className={field} /></Field>
      {variant === "full" && (
        <Field label="Odvetvie" className="sm:col-span-2">
          <input type="text" name="industry" value={industryValue} onChange={(event) => setIndustryValue(event.target.value)} className={field} />
        </Field>
      )}
      {variant === "contact" && (
        <Field label="Aký výsledok potrebujete?" className="sm:col-span-2">
          <Select name="goal" placeholder="Vyberte" value={goalValue} onValueChange={setGoalValue} options={contactGoals} />
        </Field>
      )}
      {variant !== "short" && (
        <Field label={variant === "audit" ? "Čo vás na marketingu dnes najviac trápi? (nepovinné)" : variant === "contact" ? "Správa (nepovinné)" : "Čo chcete dosiahnuť?"} className="sm:col-span-2">
          <textarea name="message" rows={4} defaultValue={industry && variant === "contact" ? `Odvetvie: ${industry}\n` : ""} className={field} />
        </Field>
      )}
      <label className="flex items-start gap-3 text-sm leading-relaxed text-muted-foreground sm:col-span-2">
        <Checkbox required name="privacyConsent" checked={consent} onCheckedChange={(checked) => setConsent(checked === true)} className="mt-1 size-4 border-input bg-card shadow-none" />
        <span><a href="/informacna-povinnost-gdpr" target="_blank" className="underline decoration-border underline-offset-4 transition-colors hover:text-foreground">Súhlasím so spracovaním osobných údajov na účely odpovede na dopyt.</a></span>
      </label>
      <div className="flex flex-wrap items-center gap-4 sm:col-span-2">
        <Button type="submit" disabled={state === "sending"} className={cn(btn.base, btn.primary)}>{submitLabel}</Button>
        {state === "sent" && <p role="status" className="min-w-0 text-sm leading-relaxed text-muted-foreground">{success ?? "Správa odoslaná. Ďakujeme!"}</p>}
        {state === "error" && <p role="alert" className="min-w-0 text-sm leading-relaxed text-destructive">{submitError}</p>}
      </div>
      {note && <p className="text-sm leading-relaxed text-muted-foreground sm:col-span-2">{note}</p>}
    </form>
  );
}

/** Newsletter signup; shares the lead forms' submit helper, so it is stored the same way. */
export function NewsletterForm() {
  const success = "Ďakujeme, ste prihlásený na odber tipov.";
  const [consent, setConsent] = useState(false);
  const { state, submit } = useFormSubmit("newsletter", success, () => setConsent(false));
  const handleSubmit = (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    if (!consent) return;
    void submit(e.currentTarget, { email: text(new FormData(e.currentTarget), "email") });
  };
  return (
    <form onSubmit={handleSubmit} className="grid w-full max-w-xl gap-4">
      <input type="hidden" name="formType" value="newsletter" />
      <Trap />
      <div className="flex flex-col gap-3 sm:flex-row">
        <input required type="email" name="email" autoComplete="email" aria-label="E-mail" placeholder="E-mail" className={cn(field, "flex-1")} />
        <Button type="submit" disabled={state === "sending"} className={cn(btn.base, btn.primary)}>Odoberať tipy</Button>
      </div>
      <label className="flex items-start gap-3 text-sm leading-relaxed text-muted-foreground">
        <Checkbox required name="newsletterConsent" checked={consent} onCheckedChange={(checked) => setConsent(checked === true)} className="mt-1 size-4 border-input bg-card shadow-none" />
        <span><a href="/informacna-povinnost-gdpr" target="_blank" className="underline decoration-border underline-offset-4 transition-colors hover:text-foreground">Súhlasím so spracovaním e-mailu na zasielanie newslettera.</a></span>
      </label>
      {state === "sent" && <p role="status" className="text-sm text-muted-foreground">{success}</p>}
      {state === "error" && <p role="alert" className="text-sm text-destructive">{submitError}</p>}
    </form>
  );
}

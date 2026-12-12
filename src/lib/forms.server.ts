import { notifyOwner } from "@lovable.dev/email-js";
import type { LeadSubmission, Submission } from "./form-schema";

const formLabel = { contact: "Kontakt", audit: "Bezplatný audit", short: "Krátky formulár", full: "Kontaktný formulár" } as const;

/** Plain-text summary of a lead for the owner's notification. */
export function leadSummary(lead: LeadSubmission, at: Date): string {
  const rows: [string, string | null][] = [
    ["Formulár", formLabel[lead.formType]], ["Meno", lead.name], ["E-mail", lead.email], ["Telefón", lead.phone], ["Web", lead.web],
    ["Odvetvie", lead.industry], ["Požadovaný výsledok", lead.goal], ["Správa", lead.message], ["Stránka", lead.page || "/"], ["Jazyk", lead.lang],
    ["Čas", new Intl.DateTimeFormat("sk-SK", { dateStyle: "medium", timeStyle: "short", timeZone: "Europe/Bratislava" }).format(at)],
  ];
  return rows.filter(([, value]) => value).map(([label, value]) => `${label}: ${value}`).join("\n");
}

/** Stores a validated submission and tells the owner about each lead; returns whether it was stored. */
export async function storeSubmission(data: Submission): Promise<boolean> {
  const { supabaseAdmin } = await import("@/integrations/supabase/client.server");

  if (data.formType === "newsletter") {
    const { data: existing, error: readError } = await supabaseAdmin.from("newsletter_subscribers").select("id, status").eq("email", data.email).maybeSingle();
    if (readError) { console.error("newsletter read failed", readError.message); return false; }
    if (!existing) {
      const { error } = await supabaseAdmin.from("newsletter_subscribers").insert({ email: data.email, page: data.page, lang: data.lang, consent: true });
      if (error) { console.error("newsletter insert failed", error.message); return false; }
    } else if (existing.status === "unsubscribed") {
      // Signing up again after unsubscribing starts a fresh, unconfirmed subscription.
      const { error } = await supabaseAdmin.from("newsletter_subscribers").update({ status: "pending", confirm_token: crypto.randomUUID(), confirmed_at: null, page: data.page, lang: data.lang, consent: true }).eq("id", existing.id);
      if (error) { console.error("newsletter update failed", error.message); return false; }
    }
    return true;
  }

  const id = crypto.randomUUID();
  const { error } = await supabaseAdmin.from("contact_leads").insert({
    id, name: data.name, email: data.email, phone: data.phone, web: data.web, industry: data.industry, goal: data.goal,
    message: data.message, form_type: data.formType, page: data.page, lang: data.lang, consent: true,
  });
  if (error) { console.error("lead insert failed", error.message); return false; }
  // The visitor's answer depends on the stored row, never on this email.
  await notifyOwner(
    { subject: `Nový dopyt z webu: ${formLabel[data.formType]}`, text: leadSummary(data, new Date()), replyTo: data.email },
    { apiKey: process.env["LOVABLE_API_KEY"], idempotencyKey: `contact-lead-${id}` },
  );
  return true;
}

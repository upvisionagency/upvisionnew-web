import type { FormType, SubmissionInput } from "./form-schema";

/** Same-origin by default; a site hosted elsewhere points this at the Lovable-hosted endpoint. */
const endpoint = (import.meta.env["VITE_FORMS_ENDPOINT"] as string | undefined) || "/api/public/forms";

/** Sends a form to the endpoint; true only when it confirmed the submission was stored. */
export async function submitForm(input: SubmissionInput): Promise<boolean> {
  try {
    const response = await fetch(endpoint, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(input) });
    if (!response.ok) return false;
    const result: unknown = await response.json();
    return typeof result === "object" && result !== null && "ok" in result && result.ok === true;
  } catch {
    return false;
  }
}

/** Analytics hook for a later tag manager: no tracking script reads this yet. */
export function pushFormEvent(formType: FormType, page: string) {
  const layer = ((window as unknown as { dataLayer?: unknown[] }).dataLayer ??= []);
  layer.push({ event: formType === "newsletter" ? "sign_up" : "generate_lead", form_type: formType, page });
}

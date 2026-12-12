import { z } from "zod";
import type { UIMessage } from "ai";

export const CHAT_STORAGE_KEY = "upvision-lead-chat-v1";
export const contactDraftSchema = z.object({
  name: z.string().trim().max(100),
  email: z.string().trim().max(254),
  phone: z.string().trim().max(40),
  summary: z.string().trim().min(1).max(4000),
});
export type ContactDraft = z.infer<typeof contactDraftSchema>;
export const leadSchema = contactDraftSchema
  .extend({
    name: z.string().trim().min(1).max(100),
    consent: z.literal(true),
    trap: z.string().max(200),
    id: z.string().uuid(),
  })
  .superRefine((v, ctx) => {
    if (!z.string().email().safeParse(v.email).success && !/^\+?[\d\s()-]{7,40}$/.test(v.phone))
      ctx.addIssue({ code: "custom", message: "Vyplňte platný e-mail alebo telefón." });
  });
export const chatInputSchema = z.object({
  language: z.enum(["SK", "CZ", "EN", "UA"]),
  messages: z
    .array(z.object({ role: z.enum(["user", "assistant"]), content: z.string().max(12000) }))
    .min(1)
    .max(200),
});
export function messageText(message: UIMessage): string {
  return message.parts.map((p) => (p.type === "text" ? p.text : "")).join("");
}
export function safeChatText(text: string): string {
  return /(?:\d[\d\s.,–-]*\s*(?:€|eur\b|euro|eurá|euró|dollars?|usd\b|kor[uú]n|kč\b)|(?:€|\$)\s*\d)/i.test(
    text,
  )
    ? "Konkrétnu cenovú ponuku vám pripraví tím UPVISION podľa vašich potrieb. Môžeme si najprv upresniť váš projekt?"
    : text;
}
export function restoreChat(raw: string | null): UIMessage[] {
  if (!raw) return [];
  try {
    const parsed: unknown = JSON.parse(raw);
    const data = z
      .array(
        z.object({
          id: z.string(),
          role: z.enum(["user", "assistant"]),
          parts: z.array(z.object({ type: z.literal("text"), text: z.string() })),
        }),
      )
      .max(200)
      .safeParse(parsed);
    return data.success ? data.data : [];
  } catch {
    return [];
  }
}

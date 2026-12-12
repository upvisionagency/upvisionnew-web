import { z } from "zod";

/** One contract for every website form, shared by the browser and the endpoint that stores submissions. */
export const leadFormTypes = ["contact", "audit", "short", "full"] as const;
export type FormType = (typeof leadFormTypes)[number] | "newsletter";

const optional = (max: number) => z.string().trim().max(max).optional().transform((value) => value || null);
const shared = {
  email: z.string().trim().toLowerCase().pipe(z.email().max(255)),
  page: z.string().trim().max(300).default(""),
  lang: z.enum(["SK", "CZ", "EN", "UA"]).default("SK"),
  consent: z.literal(true),
  /** Honeypot: people never see or fill it. */
  trap: z.string().max(500).optional(),
};
const leadSchema = z.object({
  ...shared,
  formType: z.enum(leadFormTypes),
  name: z.string().trim().min(1).max(100),
  phone: optional(40),
  web: optional(255),
  industry: optional(120),
  goal: optional(120),
  message: optional(4000),
});
const newsletterSchema = z.object({ ...shared, formType: z.literal("newsletter") });
export const submissionSchema = z.discriminatedUnion("formType", [leadSchema, newsletterSchema]);
export type Submission = z.infer<typeof submissionSchema>;
export type LeadSubmission = z.infer<typeof leadSchema>;

/** What the browser sends; the endpoint validates all of it again. */
export type SubmissionInput = { formType: FormType; email: string; page: string; lang: string; consent: boolean; trap?: string; name?: string; phone?: string; web?: string; industry?: string; goal?: string; message?: string };

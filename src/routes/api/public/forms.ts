import { createFileRoute } from "@tanstack/react-router";
import { submissionSchema } from "@/lib/form-schema";

// The site may be served from another host than this endpoint, so browsers there must be allowed to post to it.
const cors = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (body: unknown, status = 200) => Response.json(body, { status, headers: cors });

/** Receives every website form: validates it, stores it and notifies the owner about leads. */
export const Route = createFileRoute("/api/public/forms")({
  server: {
    handlers: {
      OPTIONS: async () => new Response(null, { status: 204, headers: cors }),
      POST: async ({ request }) => {
        let raw: unknown;
        try { raw = await request.json(); } catch { return json({ ok: false, error: "invalid_request" }, 400); }
        const parsed = submissionSchema.safeParse(raw);
        if (!parsed.success) return json({ ok: false, error: "invalid_fields", fields: [...new Set(parsed.error.issues.map((issue) => String(issue.path[0] ?? "")))] }, 400);
        // A filled honeypot is a bot: answer as if it worked, store and send nothing.
        if (parsed.data.trap) return json({ ok: true });
        const { storeSubmission } = await import("@/lib/forms.server");
        return (await storeSubmission(parsed.data)) ? json({ ok: true }) : json({ ok: false, error: "storage_failed" }, 500);
      },
    },
  },
});

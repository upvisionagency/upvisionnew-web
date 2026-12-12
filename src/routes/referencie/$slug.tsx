import { createFileRoute, redirect } from "@tanstack/react-router";
import { formerReferenceSlugs } from "@/content/references";

/** Case studies live at /referencia/…, as on the original site; this keeps the earlier address working. */
export const Route = createFileRoute("/referencie/$slug")({
  beforeLoad: ({ params }) => {
    throw redirect({ to: "/referencia/$slug", params: { slug: formerReferenceSlugs[params.slug] ?? params.slug }, statusCode: 301 });
  },
});

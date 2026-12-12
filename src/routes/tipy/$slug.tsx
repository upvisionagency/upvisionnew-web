import { createFileRoute, redirect } from "@tanstack/react-router";
import { formerArticleSlugs } from "@/content/articles";

/** Articles live at /<slug>/, as on the original site; this keeps the earlier /tipy/… address working. */
export const Route = createFileRoute("/tipy/$slug")({
  beforeLoad: ({ params }) => {
    throw redirect({ to: "/$slug", params: { slug: formerArticleSlugs[params.slug] ?? params.slug }, statusCode: 301 });
  },
});

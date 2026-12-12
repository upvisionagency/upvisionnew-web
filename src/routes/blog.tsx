import { createFileRoute, redirect } from "@tanstack/react-router";

/** The original site listed articles at /blog/; the list now lives at /tipy. */
export const Route = createFileRoute("/blog")({
  beforeLoad: () => {
    throw redirect({ to: "/tipy", statusCode: 301 });
  },
});

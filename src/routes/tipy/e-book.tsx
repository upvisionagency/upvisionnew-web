import { createFileRoute, redirect } from "@tanstack/react-router";

/** There is no e-book; its former address leads to Tipy. */
export const Route = createFileRoute("/tipy/e-book")({
  beforeLoad: () => {
    throw redirect({ to: "/tipy", statusCode: 301 });
  },
});

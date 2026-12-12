import { createFileRoute } from "@tanstack/react-router";
import { seo } from "@/lib/seo";
import { solutionPages } from "@/content/solutions";
import { SolutionPage } from "@/components/site/SolutionPage";

export const Route = createFileRoute("/riesenia/viac-predajov-z-eshopu")({
  head: () => seo("Viac predajov z e-shopu", "Pomôžeme vášmu e-shopu získať viac objednávok a vyššie tržby s rovnakým rozpočtom."),
  component: Eshop,
});

function Eshop() {
  const page = solutionPages["viac-predajov-z-eshopu"];
  return page ? <SolutionPage crumb="Viac predajov z e-shopu" page={page} /> : null;
}

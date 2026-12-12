import { createFileRoute, Link } from "@tanstack/react-router";
import { seo } from "@/lib/seo";
import { moreVideos, reels } from "@/content/references";
import { Section } from "@/components/site/ui";
import { PageHero } from "@/components/site/PageHero";
import { CtaBand, VideoCard } from "@/components/site/blocks";

const title = "Video reklamy a Reels pre sociálne siete – portfólio";
const description = "Portfólio video reklám a Instagram Reels od UPVISION: celkový dosah 12 videí: 1 136 834. Scenár, natáčanie, strih aj reklama v jednom tíme.";
const url = "https://upvisionnew.lovable.app/reklamy";
const videos = [...reels, ...moreVideos];

export const Route = createFileRoute("/reklamy")({
  head: () => {
    const head = seo(title, description);
    return { meta: [...head.meta, { property: "og:url", content: url }], links: [{ rel: "canonical", href: url }] };
  },
  component: AdPortfolio,
});

function AdPortfolio() {
  return (
    <>
      <PageHero
        crumbs={[{ label: "Video reklamy a Reels" }]}
        lines={["Video reklamy a Reels,"]}
        highlight="ktoré si ľudia pozrú"
        lead="Celkový dosah 12 videí, ktoré sme natočili a spustili ako reklamu: 1 136 834. Pri každom vidíte skutočný dosah a počet impresií z reklamného účtu."
      />
      <Section tone="deep">
        <ul className="grid grid-cols-2 gap-3 sm:gap-5 lg:grid-cols-4" aria-label="Video kampane">
          {videos.map((v, i) => <li key={`${v.client}-${i}`} className="min-w-0"><VideoCard v={v} dense /></li>)}
        </ul>
      </Section>
      <CtaBand
        title="Chcete video, ktoré predáva?"
        lead="Napíšte nám, čo chcete predať. Do 24 hodín sa ozveme a navrhneme scenár, natáčanie aj kampaň."
        cta="Bezplatný marketingový audit"
        aside={<Link to="/sluzby/video-reklamy" className="font-medium text-primary-foreground underline underline-offset-4 hover:no-underline">Video reklamy a Reels</Link>}
      />
    </>
  );
}

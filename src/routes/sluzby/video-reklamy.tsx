import { createFileRoute } from "@tanstack/react-router";
import { seo } from "@/lib/seo";
import { moreVideos, reels } from "@/content/references";
import { videoFaq } from "@/content/faq";
import { ButtonLink, Section, SectionHeader, TextLink } from "@/components/site/ui";
import { PageHero } from "@/components/site/PageHero";
import { CtaBand, FaqSection, ProcessSteps, StatsRow, VideoGrid } from "@/components/site/blocks";

const reasons = [
  { t: "Natáčame tam, kde sa deje váš biznis.", d: "Pre Markízy sú to zábery priamo z montáže." },
  { t: "Video vzniká pre reklamu, nie pre archív.", d: "Formát, dĺžku a prvé sekundy prispôsobíme Reels a Stories." },
  { t: "Meriame dosah aj dopyty.", d: "Každé video má v reporte svoj výsledok." },
];

export const Route = createFileRoute("/sluzby/video-reklamy")({
  head: () => seo("Video reklamy a Reels, ktoré si ľudia pozrú", "Video reklamy a Reels od scenára po kampaň. Celkový dosah 12 videí: 1 136 834. Natáčame, strihame aj spustíme reklamu."),
  component: () => (
    <>
      <PageHero
        crumbs={[{ label: "Služby", to: "/sluzby" }, { label: "Video reklamy" }]}
        eyebrow="Video reklamy a Reels"
        lines={["Video reklamy,"]}
        highlight="ktoré si ľudia naozaj pozrú"
        lead="Video reklamy a Reels robíme od začiatku do konca: nápad, scenár, natáčanie, strih a reklamná kampaň. Jeden tím, takže video vzniká rovno pre reklamu a meriame, čo prinieslo."
        actions={<><ButtonLink to="/kontakt" size="lg">Chcem návrh videa pre moju firmu</ButtonLink><p className="basis-full text-sm text-muted-foreground">Ozveme sa do 24 hodín.</p></>}
      >
        <StatsRow cursorGlow stats={[
          { v: "1 136 834", l: "celkový dosah 12 videí" },
          { v: "214 624", l: "ľudí jedno video pre OKMONT" },
          { v: "409 873", l: "impresií jedného Reels pre Akupiercing" },
        ]} />
      </PageHero>
      <Section tone="deep">
        <SectionHeader eyebrow="Reels" title="Reels, ktoré zaujali" action={<TextLink to="/reklamy">Všetky video reklamy</TextLink>} />
        <VideoGrid videos={reels} cols={6} />
        <h3 className="mb-8 mt-20 text-2xl font-semibold">Ďalšie kampane</h3>
        <VideoGrid videos={moreVideos} cols={6} />
      </Section>
      <Section tone="white">
        <SectionHeader title="Prečo video od nás funguje v reklame" />
        <div className="grid gap-3 md:grid-cols-3">
          {reasons.map((r) => (
            <div key={r.t} className="bg-muted/50 p-7">
              <h3 className="text-xl font-semibold leading-snug">{r.t}</h3>
              <p className="mt-3 leading-relaxed text-muted-foreground">{r.d}</p>
            </div>
          ))}
        </div>
      </Section>
      <Section>
        <SectionHeader eyebrow="Ako to robíme" title="Ako vzniká video reklama" />
        <ProcessSteps steps={[
          { title: "Nápad", text: "Vymyslíme koncept a scenár, ktorý zaujme v prvých sekundách." },
          { title: "Natáčanie", text: "Natočíme video u vás alebo v štúdiu, s vlastnou technikou." },
          { title: "Strih a titulky", text: "Strihneme vo formáte pre Reels, TikTok aj reklamy, s titulkami." },
          { title: "Reklama", text: "Video spustíme ako reklamu a sledujeme dosah aj výsledky." },
        ]} />
      </Section>
      <FaqSection title="Časté otázky o video reklame" items={videoFaq} />
      <CtaBand title="Máte produkt, ktorý treba ukázať?" lead="Navrhneme prvé video a plán kampane." cta="Chcem návrh videa" />
    </>
  ),
});

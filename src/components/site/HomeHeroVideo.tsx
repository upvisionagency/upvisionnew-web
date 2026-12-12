import { useEffect, useState } from "react";
import video from "@/assets/hero/home-hero-seamless.mp4.asset.json";
import poster from "@/assets/hero/home-hero-poster.jpg.asset.json";
import { imageUrl, responsive } from "@/lib/image";

export function HomeHeroVideo() {
  const [play, setPlay] = useState(false);

  useEffect(() => {
    const preference = window.matchMedia("(prefers-reduced-motion: reduce)");
    const update = () => setPlay(!preference.matches);
    update();
    preference.addEventListener("change", update);
    return () => preference.removeEventListener("change", update);
  }, []);

  return (
    <div aria-hidden="true" className="home-hero-media pointer-events-none absolute inset-0">
      <img {...responsive(poster.url, "100vw")} alt="" fetchPriority="high" loading="eager" decoding="async" className="absolute inset-0 size-full object-cover object-right" />
      {play && <video src={video.url} poster={imageUrl(poster.url, 1920)} autoPlay muted loop playsInline className="absolute inset-0 size-full object-cover object-right" />}
      <div className="home-hero-shade absolute inset-0" />
    </div>
  );
}
import { useEffect, useState } from "react";
import video from "@/assets/hero/home-hero-seamless.mp4.asset.json";
import poster from "@/assets/hero/home-hero-poster.jpg.asset.json";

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
      <img src={poster.url} alt="" className="absolute inset-0 size-full object-cover object-right" />
      {play && <video src={video.url} poster={poster.url} autoPlay muted loop playsInline className="absolute inset-0 size-full object-cover object-right" />}
      <div className="home-hero-shade absolute inset-0" />
    </div>
  );
}
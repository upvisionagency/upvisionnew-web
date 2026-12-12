import { ArrowUp } from "lucide-react";
import { useEffect, useState } from "react";
import { Button } from "@/components/ui/button";
import { useLang, type Lang } from "@/lib/i18n";

const labels: Record<Lang, string> = {
  SK: "Späť na začiatok", CZ: "Zpět na začátek", EN: "Back to top", UA: "На початок сторінки",
};

export function BackToTop() {
  const [visible, setVisible] = useState(false);
  const language = useLang();
  useEffect(() => {
    const update = () => setVisible(window.scrollY > 400);
    update();
    window.addEventListener("scroll", update, { passive: true });
    return () => window.removeEventListener("scroll", update);
  }, []);

  if (!visible) return null;
  return <Button
    type="button"
    size="icon"
    aria-label={labels[language]}
    title={labels[language]}
    className="fixed bottom-5 right-5 z-40 size-11 shadow-none sm:bottom-8 sm:right-8 [&_svg]:size-5"
    onClick={() => window.scrollTo({ top: 0, behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "instant" : "smooth" })}
  ><ArrowUp aria-hidden="true" /></Button>;
}
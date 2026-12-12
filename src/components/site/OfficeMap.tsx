import { useEffect, useState } from "react";
import { MapPin } from "lucide-react";
import { contact } from "@/content/site";
import { onConsentChange, readChoice } from "@/lib/consent";
import { Button } from "@/components/ui/button";
import { openCookieSettings } from "./CookieConsent";

export function officeMapUrl(key: string) {
  const params = new URLSearchParams({
    key,
    q: contact.office.slice(1).join(", "),
    zoom: "16",
    language: "sk",
  });
  return `https://www.google.com/maps/embed/v1/place?${params}`;
}

/** Only render the embed from a credential-free HTTPS origin, never the agent sandbox. */
export function OfficeMap() {
  const [src, setSrc] = useState<string>();

  useEffect(() => {
    const update = () => {
      const key = import.meta.env['VITE_LOVABLE_CONNECTOR_GOOGLE_MAPS_BROWSER_KEY'];
      if (readChoice("externalMedia") !== "granted" || !key || window.location.protocol !== "https:" || window.location.hostname.includes("-devserver-")) {
        setSrc(undefined);
        return;
      }
      setSrc(officeMapUrl(key));
    };
    update();
    return onConsentChange(update);
  }, []);

  return (
    <div className="h-[320px] w-full bg-muted/50 sm:h-[420px]">
      {src ? (
        <iframe title="Mapa kancelárie UPVISION v Senici" src={src} className="h-full w-full border-0" loading="lazy" referrerPolicy="strict-origin-when-cross-origin" allowFullScreen />
      ) : (
        <div className="flex h-full flex-col items-center justify-center gap-4 px-6 text-center">
          <MapPin className="size-8 text-primary" aria-hidden="true" />
          <p className="font-semibold">{contact.office.slice(1).join(", ")}</p>
          <p className="max-w-lg text-sm text-muted-foreground">Google mapa vyžaduje povolenie externých médií. Pri načítaní Google dostane vašu IP adresu a môže uložiť cookies.</p>
          <Button type="button" variant="outline" onClick={openCookieSettings}>Nastavenia cookies</Button>
        </div>
      )}
    </div>
  );
}
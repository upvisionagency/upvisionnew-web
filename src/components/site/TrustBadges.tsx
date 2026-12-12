import { Star } from "lucide-react";
import { cn } from "@/lib/utils";
import { responsive } from "@/lib/image";
import { img } from "@/lib/media";
import googlePartnerLogo from "@/assets/partners/google-partner-dark.png.asset.json";
import { AnimatedNumber } from "./ui";
import { cursorGlowHandlers } from "@/lib/cursor-glow";

/** Shared endorsement panels retain each brand's own mark, without copying example review counts. */
export function TrustBadges({ className, cursorGlow = false }: { className?: string; cursorGlow?: boolean }) {
  const surface = cn("min-h-36 min-w-0 bg-muted/75 backdrop-blur-md", cursorGlow && "cursor-follow-glow relative isolate overflow-hidden");
  const panel = cn("flex flex-col justify-between gap-5 p-5 sm:p-6", surface);
  const glowProps = cursorGlow ? cursorGlowHandlers : {};
  return (
    <div className={cn("grid grid-cols-1 gap-3 min-[420px]:grid-cols-2", className)}>
      <div className={panel} {...glowProps}>
        <img {...responsive(img.clutch, "128px", 384)} alt="Clutch" width={1260} height={350} className="h-9 w-32 max-w-full object-contain object-left" />
        <div>
          <div className="flex items-center gap-2.5">
            <span className="text-xl font-semibold leading-none"><AnimatedNumber value="4,8" /><span className="ml-1 text-sm font-normal text-muted-foreground">/ 5</span></span>
            <span className="flex gap-0.5 text-primary" aria-hidden="true">{Array.from({ length: 5 }, (_, index) => <Star key={index} className="size-3.5 fill-current" />)}</span>
          </div>
          <p className="mt-2 text-sm text-muted-foreground"><AnimatedNumber value="8 recenzií" /></p>
        </div>
      </div>
      <div className={cn("flex items-center justify-center p-3 sm:p-4", surface)} translate="no" {...glowProps}>
        <img {...responsive(googlePartnerLogo.url, "128px", 384)} alt="Google Partner" width={900} height={900} className="h-32 w-full object-contain" />
      </div>
    </div>
  );
}
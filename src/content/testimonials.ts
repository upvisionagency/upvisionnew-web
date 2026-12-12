/** Verified client reviews from the agency's Clutch profile; wording is the owner's and must not be edited. */
export type Testimonial = { quote: string; name?: string; role: string };

export const clutchProfile = "https://clutch.co/profile/upvision";

const gepard = { name: "Barbora Kalčoková", role: "Head of Marketing, Gepard Finance" };

export const clutchReviews = {
  leads: { quote: "PPC kampaň bola veľmi úspešná. Počet dopytov stúpol o 400 %. Kvalita dopytov je tiež veľmi dobrá.", ...gepard },
  demand: { quote: "Dopyt nám stúpol o 50 %. Spolupráca bola rýchla a transparentná.", name: "Matej Kratochvíl", role: "CEO, Fashion Sound" },
  promises: { quote: "Vždy splnili, čo sľúbili, a vďaka tomu sme si vybudovali úprimný pracovný vzťah.", name: "Peter Drinka", role: "riaditeľ, Maslen" },
  design: { quote: "Zákazníkom sa dizajn veľmi páči a dostali sme veľa pozitívnych reakcií.", name: "Lenka Macova", role: "majiteľka, Pralinkovo s.r.o." },
  tasks: { quote: "Všetky úlohy zvládli výborne, vždy pomôžu a problémy riešia rýchlo.", role: "Marketing & Communications Specialist, Adecco Croatia" },
  communication: { quote: "V porovnaní s inými dodávateľmi, s ktorými sme pracovali, UPVISION vynikal v komunikácii.", role: "Konateľ, predajca strešných krytín" },
  range: { quote: "Zaujali nás ich skúsenosti z mnohých oblastí a široký rozsah služieb.", ...gepard },
} satisfies Record<string, Testimonial>;

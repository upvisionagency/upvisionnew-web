import catalog from "@/content/chat-prices.json";

export const approvedPrices = catalog.items;
export function formatApprovedPrices(ids: number[]) {
  return [...new Set(ids)].flatMap((id) => {
    const item = approvedPrices.find((row) => row.id === id);
    if (!item) return [];
    const prefix = "fixedPrice" in item && item.fixedPrice === true ? "" : "od ";
    const format = new Intl.NumberFormat("sk-SK");
    const range = "priceTo" in item && typeof item.priceTo === "number" && item.priceTo > item.priceFrom
      ? `${format.format(item.priceFrom)}–${format.format(item.priceTo)}`
      : `${prefix}${format.format(item.priceFrom)}`;
    return [`${item.service}: ${range} € bez DPH, ${item.payment}.${item.note ? ` ${item.note}.` : ""}`];
  }).join("\n\n");
}

export function composePricingAnswer(answer: string, ids: number[]) {
  // Monetary claims come only from catalog rows, never generated prose.
  const safeAnswer = /€|\bEUR\b|\d[\d\s.,]*\s*(?:eur|euro|korun|dolar)|\d\s*%/i.test(answer)
    ? "Tu sú relevantné položky zo schváleného cenníka. Presnú ponuku potvrdíme podľa rozsahu projektu."
    : answer;
  const prices = formatApprovedPrices(ids);
  return [safeAnswer, prices, prices ? "Zdroj: schválený cenník UPVISION. Uvedené ceny sú bez DPH; nejde o záväznú cenovú ponuku." : ""].filter(Boolean).join("\n\n");
}
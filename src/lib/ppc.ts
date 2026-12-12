/** Revenue = budget × ROAS; orders = revenue ÷ average order value (rounded). */
export function estimatePpc(budget: number, roas: number, aov: number) {
  const revenue = budget * roas;
  const orders = aov > 0 ? Math.round(revenue / aov) : 0;
  return { revenue, orders };
}

export type SafetyCaseInputs = {
  priorOdds: number;
  kappa: number;
  aR: number;
  aU: number;
  pDgivenF: number;
  pDgivenNotF: number;
};

export type SafetyCaseOutputs = {
  oddsRatio: number;
  posteriorOdds: number;
  posteriorPF: number;
  posteriorPD: number;
};

/** User probability that the method exists by the deadline, then adoption, transfer, timing, and scope. */
export type ComponentInputs = {
  p: number;
  u: number;
  tau: number;
  r: number;
  sigma: number;
};

export type DoomGivenAsiInputs = {
  s: number;
  a: number;
  o: number;
  b: number;
};

export type DoomGivenAsiOutputs = {
  pDoom: number;
  delta: number;
};

export function safetyCaseOddsRatio(kappa: number, aR: number, aU: number): number {
  const safeAR = Math.max(aR, 0);
  const safeAU = Math.max(aU, 0);
  return kappa * safeAR + (1 - kappa) * safeAU;
}

export function oddsToProbability(odds: number): number {
  if (!Number.isFinite(odds) || odds < 0) return 0;
  return odds / (1 + odds);
}

export function computeSafetyCaseUpdate(input: SafetyCaseInputs): SafetyCaseOutputs {
  const oddsRatio = safetyCaseOddsRatio(input.kappa, input.aR, input.aU);
  const posteriorOdds = Math.max(input.priorOdds, 0) * oddsRatio;
  const posteriorPF = oddsToProbability(posteriorOdds);
  const posteriorPD =
    input.pDgivenF * posteriorPF + input.pDgivenNotF * (1 - posteriorPF);
  return { oddsRatio, posteriorOdds, posteriorPF, posteriorPD };
}

/**
 * P(S_j) after timing, adoption, and transfer, then the scope gate.
 * sigma = 1 keeps the factor; sigma = 0 drops the row out of the product (factor 1).
 * atDeploy = p + (1-p) r, applied = u τ atDeploy, factor = (1-σ) + σ applied.
 */
export function componentProbability(input: ComponentInputs): number {
  const p = clamp(input.p, 0, 1);
  const u = clamp(input.u, 0, 1);
  const tau = clamp(input.tau, 0, 1);
  const r = clamp(input.r, 0, 1);
  const sigma = clamp(input.sigma, 0, 1);
  const atDeploy = p + (1 - p) * r;
  const applied = u * tau * atDeploy;
  return (1 - sigma) + sigma * applied;
}

/** s = q ∏ factors. q is any remaining multiplier, usually 1. */
export function caseProbability(components: number[], q: number): number {
  const product = components.reduce((acc, factor) => acc * clamp(factor, 0, 1), 1);
  return clamp(q, 0, 1) * product;
}

/**
 * OR of route probabilities when the routes share measurements.
 * dependence = 1 uses max (one shared instrument). dependence = 0 uses the independent OR.
 */
export function sharedOr(probabilities: number[], dependence: number): number {
  const ps = probabilities.map((p) => clamp(p, 0, 1));
  if (ps.length === 0) return 1;
  const independent = 1 - ps.reduce((acc, p) => acc * (1 - p), 1);
  const shared = Math.max(...ps);
  const rho = clamp(dependence, 0, 1);
  return rho * shared + (1 - rho) * independent;
}

/**
 * AND of conjunct probabilities when the conjuncts share measurements.
 * dependence = 1 uses min (one shared instrument). dependence = 0 uses the independent product.
 */
export function sharedAnd(probabilities: number[], dependence: number): number {
  const ps = probabilities.map((p) => clamp(p, 0, 1));
  if (ps.length === 0) return 1;
  const independent = ps.reduce((acc, p) => acc * p, 1);
  const shared = Math.min(...ps);
  const rho = clamp(dependence, 0, 1);
  return rho * shared + (1 - rho) * independent;
}

/** Scope-gate a factor: sigma = 0 drops it (returns 1); sigma = 1 keeps it. */
export function scopeGate(factor: number, sigma: number): number {
  const s = clamp(sigma, 0, 1);
  return (1 - s) + s * clamp(factor, 0, 1);
}

/**
 * P(doom | ASI_i) = s a + (1-s) o (1-b) = o(1-b) - s Δ, with Δ = o(1-b) - a.
 * a is doom despite a passing case. b is survival without one, given deployment.
 * o is deployment without a passing case.
 */
export function doomGivenAsi(input: DoomGivenAsiInputs): DoomGivenAsiOutputs {
  const s = clamp(input.s, 0, 1);
  const a = clamp(input.a, 0, 1);
  const o = clamp(input.o, 0, 1);
  const b = clamp(input.b, 0, 1);
  const delta = o * (1 - b) - a;
  const pDoom = s * a + (1 - s) * o * (1 - b);
  return { pDoom, delta };
}

export function clamp(value: number, min: number, max: number): number {
  return Math.min(max, Math.max(min, value));
}

export function formatPercent(value: number, digits = 2): string {
  if (!Number.isFinite(value)) return "—";
  return `${(value * 100).toFixed(digits)}%`;
}

export function formatRatio(value: number, digits = 2): string {
  if (!Number.isFinite(value)) return "—";
  return value.toFixed(digits);
}

/** Enough digits that a product of several probabilities does not display as zero. */
export function formatSmall(value: number): string {
  if (!Number.isFinite(value)) return "—";
  if (value === 0) return "0";
  const abs = Math.abs(value);
  if (abs >= 0.01) return value.toFixed(4);
  if (abs >= 0.000001) return `${value.toFixed(8)} (${value.toExponential(2)})`;
  return `${value.toFixed(12)} (${value.toExponential(2)})`;
}

export function formatSigned(value: number, digits = 3): string {
  if (!Number.isFinite(value)) return "—";
  if (value > 0) return `+${value.toFixed(digits)}`;
  return value.toFixed(digits);
}

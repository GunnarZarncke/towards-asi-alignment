import assert from "node:assert/strict";
import test from "node:test";
import {
  caseProbability,
  componentProbability,
  sharedOr,
  sharedAnd,
  scopeGate,
  computeSafetyCaseUpdate,
  doomGivenAsi,
  oddsToProbability,
  safetyCaseOddsRatio
} from "./safety-case-demo.ts";

test("safetyCaseOddsRatio with A_U=1 reduces to (1-kappa)+kappa*A_R", () => {
  const kappa = 0.9;
  const aR = 0.1;
  assert.equal(safetyCaseOddsRatio(kappa, aR, 1), (1 - kappa) + kappa * aR);
});

test("perfect A_R still leaves 1-kappa odds multiplier under A_U=1", () => {
  const ratio = safetyCaseOddsRatio(0.9, 0, 1);
  assert.ok(Math.abs(ratio - 0.1) < 1e-6);
});

test("computeSafetyCaseUpdate separates consequence layer", () => {
  const out = computeSafetyCaseUpdate({
    priorOdds: 1,
    kappa: 0.5,
    aR: 0.5,
    aU: 1,
    pDgivenF: 0.2,
    pDgivenNotF: 0.01
  });
  assert.equal(out.posteriorPF, oddsToProbability(out.posteriorOdds));
  assert.ok(out.posteriorPD > 0.01);
  assert.ok(out.posteriorPD < 0.2);
});

test("doom given ASI_i is 1-s when the case is necessary and sufficient", () => {
  const out = doomGivenAsi({ s: 0.25, a: 0, o: 1, b: 0 });
  assert.equal(out.pDoom, 0.75);
  assert.equal(out.delta, 1);
});

test("delta is positive when a passing case lowers doom and negative when it does not", () => {
  assert.ok(doomGivenAsi({ s: 0.5, a: 0.2, o: 1, b: 0 }).delta > 0);
  assert.ok(doomGivenAsi({ s: 0.5, a: 0.9, o: 0.2, b: 0.5 }).delta < 0);
});

test("case probability is the composition weight times the product", () => {
  assert.equal(caseProbability([0.5, 0.5], 1), 0.25);
  assert.equal(caseProbability([0.5, 0.5], 0.5), 0.125);
  assert.equal(caseProbability([], 0.4), 0.4);
});

test("scope factor is 1 when the scope never applies and otherwise gates the row", () => {
  assert.equal(componentProbability({ p: 0, u: 1, tau: 1, r: 0, sigma: 0 }), 1);
  assert.equal(componentProbability({ p: 0.4, u: 1, tau: 1, r: 0, sigma: 1 }), 0.4);
  assert.equal(componentProbability({ p: 0, u: 1, tau: 1, r: 0, sigma: 0.5 }), 0.5);
});

test("timing, adoption, and transfer multiply the deadline probability", () => {
  assert.equal(componentProbability({ p: 0, u: 1, tau: 1, r: 1, sigma: 1 }), 1);
  assert.equal(componentProbability({ p: 1, u: 0.5, tau: 0.5, r: 0, sigma: 1 }), 0.25);
});

test("sharedOr is max when measurements are fully shared and the independent OR when they are not", () => {
  assert.equal(sharedOr([0.2, 0.5], 1), 0.5);
  assert.equal(sharedOr([0.2, 0.5], 0), 1 - 0.8 * 0.5);
  const mixed = sharedOr([0.2, 0.5], 0.5);
  assert.ok(mixed > 0.5);
  assert.ok(mixed < 1 - 0.8 * 0.5);
});

test("sharedAnd is min when measurements are fully shared and the independent product when they are not", () => {
  assert.equal(sharedAnd([0.2, 0.5], 1), 0.2);
  assert.equal(sharedAnd([0.2, 0.5], 0), 0.1);
  const mixed = sharedAnd([0.2, 0.5], 0.5);
  assert.ok(mixed > 0.1);
  assert.ok(mixed < 0.2);
});

test("scopeGate drops the factor at sigma 0 and keeps it at sigma 1", () => {
  assert.equal(scopeGate(0.3, 0), 1);
  assert.equal(scopeGate(0.3, 1), 0.3);
  assert.equal(scopeGate(0.3, 0.5), 0.65);
});


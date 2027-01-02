import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! MacDermott, Fox, Belardinelli & Everitt (NeurIPS 2024), §§3–4.
A finite CID in assignment form. The product of non-decision factors is
fixed. Decisions can have different domains and parent configurations.
Off-support conditionals are allowed. A score of minus infinity is omitted
from the maximisation, since the uniform policy always has finite score. -/
noncomputable section
namespace MEG
open Finset Real

variable {D Ω : Type} [Fintype D] [Fintype Ω] {n : D → ℕ}

structure Policy (n : D → ℕ) where
  prob : (d : D) → ℕ → Fin (n d + 1) → ℝ
  nn : ∀ d i a, 0 ≤ prob d i a
  total : ∀ d i, ∑ a, prob d i a = 1

def unif (n : D → ℕ) : Policy n where
  prob d _ _ := ((n d : ℝ) + 1)⁻¹
  nn _ _ _ := by positivity
  total d _ := by simp [mul_inv_cancel₀ (show (n d : ℝ) + 1 ≠ 0 by positivity)]

structure CID (Ω : Type) [Fintype Ω] (n : D → ℕ) where
  chance : Ω → ℝ
  nn : ∀ w, 0 ≤ chance w
  parent : D → Ω → ℕ
  action : (d : D) → Ω → Fin (n d + 1)
  normalized : ∀ p : Policy n,
    ∑ w, chance w * ∏ d, p.prob d (parent d w) (action d w) = 1

variable (M : CID Ω n) (p q : Policy n)

def atDecision (w : Ω) (d : D) := p.prob d (M.parent d w) (M.action d w)
def mass (w : Ω) := M.chance w * ∏ d, atDecision M p w d
def expect (f : Ω → ℝ) := ∑ w, mass M p w * f w
def supports := ∀ w, mass M p w ≠ 0 → mass M q w ≠ 0

def ceiling (n : D → ℕ) : ℝ := ∑ d, log ((n d : ℝ) + 1)
def entropy := -expect M p (fun w => ∑ d, log (atDecision M p w d))
def gain := expect M p (fun w => ∑ d,
  (log (atDecision M q w d) - log (atDecision M (unif n) w d)))

/-- Def. 3.1. The witness's own expectation indexes its attainable level. -/
def maxEnt (U : Ω → ℝ) :=
  ∀ r, expect M r U = expect M q U → entropy M r ≤ entropy M q

/-- Defs. 4.2–4.3. All real-valued conditional policies compete at each level. -/
def scores {I : Type} (U : I → Ω → ℝ) : Set ℝ :=
  {s | ∃ r, (∃ i, maxEnt M r (U i)) ∧ supports M p r ∧ gain M p r = s}

def hasMEG {I : Type} (U : I → Ω → ℝ) (s : ℝ) := IsGreatest (scores M p U) s
def known (U : Ω → ℝ) := hasMEG M p (fun _ : Unit => U)
/-- Def. 4.4. The observed conditionals are p, t selects the target tuple. -/
def target {X : Type} (t : Ω → X) := hasMEG M p (fun u : X → ℝ => u ∘ t)

theorem normalized : ∑ w, mass M p w = 1 := M.normalized p

theorem mass_nn (w : Ω) : 0 ≤ mass M p w :=
  mul_nonneg (M.nn w) (prod_nonneg fun d _ => p.nn d _ _)

theorem full : supports M p (unif n) := by
  intro w hw
  have hc := (mul_ne_zero_iff.mp hw).1
  apply mul_ne_zero hc
  exact (prod_pos fun d _ => by simp only [atDecision, unif]; positivity).ne'

theorem gain_self : gain M p p = ceiling n - entropy M p := by
  have h (w : Ω) : (∑ d, (log (atDecision M p w d) -
      log (atDecision M (unif n) w d))) =
      (∑ d, log (atDecision M p w d)) + ceiling n := by
    simp [atDecision, unif, ceiling, sum_add_distrib]
  simp only [gain, expect, h, mul_add, sum_add_distrib, ← sum_mul,
    normalized, one_mul, entropy, add_comm]
  ring

theorem gain_uniform : gain M p (unif n) = 0 := by simp [gain, expect]

private theorem ratio (w : Ω) (hp : mass M p w ≠ 0) (hq : mass M q w ≠ 0) :
    log (mass M q w / mass M p w) =
    (∑ d, (log (atDecision M q w d) - log (atDecision M (unif n) w d))) -
    (∑ d, (log (atDecision M p w d) - log (atDecision M (unif n) w d))) := by
  have a := mul_ne_zero_iff.mp hp
  have b := mul_ne_zero_iff.mp hq
  rw [log_div hq hp, mass, mass, log_mul b.1 b.2, log_mul a.1 a.2,
    log_prod (prod_ne_zero_iff.mp b.2), log_prod (prod_ne_zero_iff.mp a.2),
    sum_sub_distrib, sum_sub_distrib]
  ring

private theorem score_diff (h : supports M p q) :
    gain M p q - gain M p p =
    ∑ w, mass M p w * log (mass M q w / mass M p w) := by
  unfold gain expect
  rw [← sum_sub_distrib]
  apply sum_congr rfl
  intro w _
  by_cases hp : mass M p w = 0
  · simp [hp]
  rw [← mul_sub, ratio M p q w hp (h w hp)]

private theorem log_bound (h : supports M p q) (w : Ω) :
    mass M p w * log (mass M q w / mass M p w) ≤ mass M q w - mass M p w ∧
    (mass M p w * log (mass M q w / mass M p w) = mass M q w - mass M p w →
      mass M q w = mass M p w) := by
  by_cases hp : mass M p w = 0
  · simp [hp, mass_nn M q w, eq_comm]
  have x := lt_of_le_of_ne (mass_nn M p w) (Ne.symm hp)
  have y := lt_of_le_of_ne (mass_nn M q w) (Ne.symm (h w hp))
  have eq : mass M p w * (mass M q w / mass M p w - 1) =
      mass M q w - mass M p w := by rw [mul_sub, mul_div_cancel₀ _ hp, mul_one]
  rw [← eq]
  refine ⟨mul_le_mul_of_nonneg_left (log_le_sub_one_of_pos (div_pos y x)) x.le, ?_⟩
  intro he
  by_contra ne
  exact (mul_lt_mul_of_pos_left
    (log_lt_sub_one_of_pos (div_pos y x) (mt (div_eq_one_iff_eq hp).mp ne)) x).ne he

/-- Strict propriety on induced laws, even if policies differ off path. -/
theorem proper (h : supports M p q) :
    gain M p q ≤ gain M p p ∧ (gain M p q = gain M p p → mass M q = mass M p) := by
  have le := fun w (_ : w ∈ (univ : Finset Ω)) => (log_bound M p q h w).1
  have zero : ∑ w, (mass M q w - mass M p w) = 0 := by
    rw [sum_sub_distrib, normalized, normalized, sub_self]
  constructor
  · rw [← sub_nonpos, score_diff M p q h, ← zero]
    exact sum_le_sum le
  intro eq
  have es := score_diff M p q h
  rw [eq, sub_self, ← zero] at es
  funext w
  exact (log_bound M p q h w).2 ((sum_eq_sum_iff_of_le le).mp es.symm w (mem_univ w))

theorem uniform_max (U : Ω → ℝ) : maxEnt M (unif n) U := by
  intro r _
  have a := (proper M r _ (full M r)).1
  have b := gain_self M (unif n)
  rw [gain_uniform, gain_self] at a
  rw [gain_uniform] at b
  linarith

theorem entropy_nn : 0 ≤ entropy M p := by
  apply neg_nonneg.mpr
  apply sum_nonpos
  intro w _
  apply mul_nonpos_of_nonneg_of_nonpos (mass_nn M p w)
  apply sum_nonpos
  intro d _
  apply log_nonpos (p.nn d _ _)
  rw [← p.total d (M.parent d w)]
  exact single_le_sum (f := p.prob d (M.parent d w)) (fun a _ => p.nn d _ a) (mem_univ _)

theorem zero_mem {I : Type} [Nonempty I] (U : I → Ω → ℝ) :
    0 ∈ scores M p U := by
  obtain ⟨i⟩ := ‹Nonempty I›
  exact ⟨unif n, ⟨i, uniform_max M (U i)⟩, full M p, gain_uniform M p⟩

theorem bounds {I : Type} [Nonempty I] {U : I → Ω → ℝ} {s : ℝ}
    (h : hasMEG M p U s) : 0 ≤ s ∧ s ≤ ceiling n - entropy M p ∧ s ≤ ceiling n := by
  obtain ⟨r, _, hr, rfl⟩ := h.1
  have a := (proper M p r hr).1
  rw [gain_self] at a
  exact ⟨h.2 (zero_mem M p U), a, a.trans (sub_le_self _ (entropy_nn M p))⟩

theorem own_max {I : Type} {U : I → Ω → ℝ} (h : ∃ i, maxEnt M p (U i)) :
    hasMEG M p U (ceiling n - entropy M p) := by
  constructor
  · exact ⟨p,h,fun _ => id,gain_self M p⟩
  rintro _ ⟨r, _, hr, rfl⟩
  exact (proper M p r hr).1.trans_eq (gain_self M p)

theorem uniform_zero {I : Type} [Nonempty I] (U : I → Ω → ℝ) :
    hasMEG M (unif n) U 0 := by
  obtain ⟨i⟩ := ‹Nonempty I›
  have h := gain_self M (unif n)
  rw [gain_uniform] at h
  rw [h]
  exact own_max M _ ⟨i,uniform_max M (U i)⟩

theorem affine_expect (U : Ω → ℝ) (a b : ℝ) :
    expect M p (fun w => a * U w + b) = a * expect M p U + b := by
  unfold expect
  simp_rw [mul_add, mul_left_comm (mass M p _) a]
  rw [sum_add_distrib, ← mul_sum, ← sum_mul, normalized, one_mul]

/-- Proposition 3.1 applies also to negative scale. -/
theorem affine (U : Ω → ℝ) {a : ℝ} (ha : a ≠ 0) (b s : ℝ) :
    known M p (fun w => a * U w + b) s ↔ known M p U s := by
  simp only [known, hasMEG, scores, maxEnt, affine_expect, add_left_inj,
    mul_right_inj' ha]

theorem reverseGoal (U : Ω → ℝ) (s : ℝ) :
    known M p (fun w => -U w) s ↔ known M p U s := by
  simpa using affine M p U (a := -1) (by norm_num) 0 s

/-- Semantic premise of Prop. 3.3. No graph d-separation test is assumed. -/
theorem noInfluence {I : Type} [Nonempty I] {U : I → Ω → ℝ}
    (h : ∀ i r, expect M (unif n) (U i) = expect M r (U i)) :
    hasMEG M p U 0 := by
  refine ⟨zero_mem M p U, ?_⟩
  rintro _ ⟨r,⟨i,hr⟩,_,rfl⟩
  have a := hr _ (h i r)
  have b := gain_self M (unif n)
  rw [gain_uniform] at b
  have c := proper M r _ (full M r)
  have same := c.2 (le_antisymm c.1 (by rw [gain_uniform, gain_self]; linarith))
  have eq : gain M p r = gain M p (unif n) := by
    apply sum_congr rfl
    intro w _
    by_cases hw : mass M p w = 0
    · simp [hw]
    have hu := full M p w hw
    have rr := ratio M (unif n) r w hu (by rw [← same]; exact hu)
    rw [← same, div_self hu, log_one] at rr
    exact congrArg (mass M p w * ·) (sub_eq_zero.mp rr.symm)
  exact (eq.trans (gain_uniform M p)).le

/-- Restricting the hypotheses can only decrease the best attained fit. -/
theorem expand {I J : Type} {U : I → Ω → ℝ} {V : J → Ω → ℝ}
    (inc : ∀ i, ∃ j, V j = U i) {s t : ℝ} (hs : hasMEG M p U s)
    (ht : hasMEG M p V t) : s ≤ t := by
  obtain ⟨r,⟨i,hi⟩,hr,he⟩ := hs.1
  obtain ⟨j,hj⟩ := inc i
  exact ht.2 ⟨r,⟨j,hj.symm ▸ hi⟩,hr,he⟩

/-- Target-variable comparison under deterministic coarsening. -/
theorem target_refinement {X Y : Type} (t : Ω → X) (f : X → Y) {a b : ℝ}
    (ha : target M p (f ∘ t) a) (hb : target M p t b) : a ≤ b :=
  expand M p (U := fun u : Y → ℝ => u ∘ (f ∘ t)) (V := fun u : X → ℝ => u ∘ t)
    (fun u => ⟨u ∘ f, rfl⟩) ha hb

theorem unique {I : Type} {U : I → Ω → ℝ} {s t : ℝ}
    (hs : hasMEG M p U s) (ht : hasMEG M p U t) : s = t :=
  le_antisymm (ht.2 hs.1) (hs.2 ht.1)

/-- A target rich enough to recover the observed log likelihood ratio
on each assignment attains the best possible fit. This is a warning about
choosing the target after inspecting behaviour. -/
theorem rich_target {X : Type} (t : Ω → X) (u : X → ℝ)
    (support : ∀ r, supports M r p)
    (code : ∀ w, u (t w) = ∑ d, (log (atDecision M p w d) -
      log (atDecision M (unif n) w d))) :
    target M p t (ceiling n - entropy M p) := by
  apply own_max
  refine ⟨u, ?_⟩
  intro r he
  have eq : gain M r p = gain M p p := by
    simpa only [Function.comp_def,code,gain] using he
  have le := (proper M r p (support r)).1
  rw [eq, gain_self, gain_self] at le
  linarith

end MEG

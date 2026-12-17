import Init

namespace Synthesis

variable {W Y I A : Type}

def Exact (obs : W → Y) (p : W → Prop) : Prop :=
  ∀ x y, obs x = obs y → (p x ↔ p y)

def Sound (obs : W → Y) (p : W → Prop) (c : Y → Prop) : Prop :=
  ∀ x, c (obs x) → p x

theorem collision (obs : W → Y) (p : W → Prop) (x y : W)
    (e : obs x = obs y) (hx : p x) (hy : ¬ p y) :
    ¬ ∃ c : Y → Prop, Sound obs p c ∧ (∀ z, p z → c (obs z)) := by
  rintro ⟨c, hs, hc⟩
  have h := hc x hx
  rw [e] at h
  exact hy (hs y h)

theorem factor (obs : W → Y) (p : W → Prop) :
    Exact obs p ↔ ∃ c : Y → Prop, ∀ x, c (obs x) ↔ p x := by
  constructor
  · intro h
    refine ⟨fun a => ∃ z, obs z = a ∧ p z, ?_⟩
    intro x
    constructor
    · rintro ⟨z, e, hz⟩
      exact (h z x e).mp hz
    · exact fun hx => ⟨x, rfl, hx⟩
  · rintro ⟨c, h⟩ x y e
    rw [← h x, ← h y, e]

def run (t : A → W → W) : List A → W → W
  | [], x => x
  | a :: as, x => run t as (t a x)

def Future (t : A → W → W) (p : I → W → Prop) (x y : W) : Prop :=
  ∀ as i, p i (run t as x) ↔ p i (run t as y)

variable (t : A → W → W) (p : I → W → Prop)

theorem future_equivalence : Equivalence (Future t p) where
  refl _ _ _ := Iff.rfl
  symm h as i := (h as i).symm
  trans h k as i := (h as i).trans (k as i)

theorem future_step (x y : W) (h : Future t p x y) (a : A) :
    Future t p (t a x) (t a y) := fun as i => h (a :: as) i

theorem greatest (r : W → W → Prop)
    (now : ∀ x y, r x y → ∀ i, p i x ↔ p i y)
    (step : ∀ x y, r x y → ∀ a, r (t a x) (t a y))
    (x y : W) (h : r x y) : Future t p x y := by
  intro as
  induction as generalizing x y with
  | nil => exact now x y h
  | cons a as ih => exact ih _ _ (step x y h a)

theorem enough (obs : W → Y) :
    (∀ x y, obs x = obs y → Future t p x y) ↔
    ∀ as i, ∃ c : Y → Prop, ∀ x, c (obs x) ↔ p i (run t as x) := by
  constructor
  · exact fun h as i => (factor obs _).mp (fun x y e => h x y e as i)
  · exact fun h x y e as i => (factor obs _).mpr (h as i) x y e

-- The second bit records whether a backup reviewer is independent.
def replaceReviewer (_ : Unit) (w : Bool × Bool) := (w.2, w.2)
def independent (w : Bool × Bool) := w.1 = true

example : Exact Prod.fst independent := fun _ _ e => by
  unfold independent
  rw [e]

theorem stale :
    ¬ ∃ c : Bool → Prop,
      Sound Prod.fst (independent ∘ replaceReviewer ()) c ∧
      (∀ w, independent (replaceReviewer () w) → c w.1) :=
  collision _ _ (true, true) (true, false) rfl rfl (by change ¬ false = true; decide)

-- W may include the current target, amendment procedure and audit protocol.
-- R includes all actual transitions under consideration, including capture.
variable (R : W → W → Prop) (ok : W → Prop)
inductive Reach (R : W → W → Prop) : W → W → Prop where
  | here {x} : Reach R x x
  | more {x y z} : R x y → Reach R y z → Reach R x z

def Core (x : W) := ∀ y, Reach R x y → ok y
def F (k : W → Prop) (x : W) := ok x ∧ ∀ y, R x y → k y

theorem fixed (x : W) : Core R ok x ↔ F R ok (Core R ok) x := by
  constructor
  · exact fun h => ⟨h x .here, fun _ e z hz => h z (.more e hz)⟩
  · intro h y path
    cases path with
    | here => exact h.1
    | more e rest => exact h.2 _ e _ rest

theorem greatest_postfixed (k : W → Prop) (h : ∀ x, k x → F R ok k x)
    (x : W) (hx : k x) : Core R ok x := by
  intro y path
  induction path with
  | here => exact (h _ hx).1
  | more e _ ih => exact ih ((h _ hx).2 _ e)

#print axioms collision
#print axioms factor
#print axioms future_equivalence
#print axioms future_step
#print axioms greatest
#print axioms enough
#print axioms stale
#print axioms fixed
#print axioms greatest_postfixed
end Synthesis

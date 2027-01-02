import GoalDirectedness
import CorrectionHull

/-! A one-decision CID, with the old hull as its environment.
The complete action menu is declared by the experimenter. -/
noncomputable section
namespace MEG
open Finset Real

abbrev menu (k : ℕ) := fun _ : Unit => k

def choice (k : ℕ) : CID (Fin (k+1)) (menu k) where
  chance _ := 1
  nn _ := zero_le_one
  parent _ _ := 0
  action _ i := i
  normalized p := by simpa [Fintype.prod_unique] using p.total () 0

def pureAt {k : ℕ} (a : Fin (k+1)) : Policy (menu k) where
  prob _ _ b := if b = a then 1 else 0
  nn _ _ _ := by split <;> simp
  total _ _ := by simp

variable {k : ℕ}

theorem mass_choice (p : Policy (menu k)) (i : Fin (k+1)) :
    mass (choice k) p i = p.prob () 0 i := by
  simp [mass, choice, atDecision]

def hit (a i : Fin (k+1)) : ℝ := if i = a then 1 else 0

theorem hit_expect (p : Policy (menu k)) (a : Fin (k+1)) :
    expect (choice k) p (hit a) = p.prob () 0 a := by
  simp [expect, mass_choice, hit]

theorem pure_entropy (a : Fin (k+1)) : entropy (choice k) (pureAt a) = 0 := by
  simp only [entropy, expect, mass_choice]
  simp [pureAt, ite_mul, atDecision, choice]

theorem pure_hit (a : Fin (k+1)) :
    known (choice k) (pureAt a) (hit a) (log ((k : ℝ) + 1)) := by
  have hh : maxEnt (choice k) (pureAt a) (hit a) := by
    intro q h
    rw [hit_expect, hit_expect] at h
    have qa : q.prob () 0 a = 1 := by simpa [pureAt] using h
    have off (i : Fin (k+1)) (hne : i ≠ a) : q.prob () 0 i = 0 := by
      have le := sum_le_sum_of_subset_of_nonneg
        (show ({a,i} : Finset (Fin (k+1))) ⊆ univ from subset_univ _)
        (f := q.prob () 0) (fun j _ _ => q.nn () 0 j)
      rw [q.total, sum_pair hne.symm, qa] at le
      exact le_antisymm (by linarith) (q.nn () 0 i)
    rw [pure_entropy, entropy, expect]
    suffices ∑ w, mass (choice k) q w * ∑ d, log (atDecision (choice k) q w d) = 0 by
      rw [this, neg_zero]
    apply sum_eq_zero
    intro i _
    by_cases hia : i = a
    · subst i
      simp [atDecision, choice, qa]
    · rw [mass_choice, off i hia, zero_mul]
  have h := own_max (choice k) (pureAt a) (U := fun _ : Unit => hit a) ⟨(), hh⟩
  simpa [known, pure_entropy, ceiling, menu] using h

/-- Two opposed targets, same positive MEG. -/
theorem binary :
    known (choice 1) (pureAt 0) (hit 0) (log 2) ∧
    known (choice 1) (pureAt 0) (hit 1) (log 2) ∧ 0 < log 2 := by
  have h : known (choice 1) (pureAt 0) (hit 0) (log 2) := by
    have t := pure_hit (k := 1) 0
    norm_num at t
    exact t
  have opp : hit (k := 1) 1 = fun w => -1 * hit 0 w + 1 := by
    funext w
    have : w = 0 ∨ w = 1 := by revert w; decide
    rcases this with rfl|rfl <;> norm_num [hit]
  refine ⟨h,?_,log_pos (by norm_num)⟩
  rw [opp, affine _ _ _ (by norm_num)]
  exact h

open CorrectionHull
def eventUtility (h : Full) (plans : Fin (k+1) → Plan) (event : Event)
    (i : Fin (k+1)) : ℝ :=
  ((read (.risk (plans i) event) h : Rat) : ℝ)

def eventMEG (h : Full) (plans : Fin (k+1) → Plan) (event : Event)
    (p : Policy (menu k)) := known (choice k) p (eventUtility h plans event)

theorem noEventInfluence (h : Full) (plans : Fin (k+1) → Plan) (event : Event)
    (p : Policy (menu k)) (v : ℝ) (same : ∀ i, eventUtility h plans event i = v) :
    eventMEG h plans event p 0 := by
  apply noInfluence
  intro _ r
  simp [expect, same, ← sum_mul, normalized]


theorem two_entropy (p : Policy (menu 1)) :
    entropy (choice 1) p =
    -(p.prob () 0 0 * log (p.prob () 0 0) + p.prob () 0 1 * log (p.prob () 0 1)) := by
  simp only [entropy, expect, mass_choice]
  simp [choice, atDecision, Fin.sum_univ_two]

theorem two_action (p : Policy (menu 1)) :
    known (choice 1) p (hit 0) (ceiling (menu 1) - entropy (choice 1) p) := by
  apply own_max
  refine ⟨(), ?_⟩
  intro r e
  change expect (choice 1) r (hit 0) = expect (choice 1) p (hit 0) at e
  rw [hit_expect, hit_expect] at e
  have tot (q : Policy (menu 1)) : q.prob () 0 0 + q.prob () 0 1 = 1 :=
    (Fin.sum_univ_two _).symm.trans (q.total () 0)
  have e' : r.prob () 0 1 = p.prob () 0 1 := by linarith [tot r, tot p]
  rw [two_entropy, two_entropy, e, e']

def mouse : Policy (menu 1) where
  prob _ _ a := if a = 0 then 4/5 else 1/5
  nn _ _ a := by split <;> norm_num
  total _ _ := by
    change (∑ a : Fin 2, if a = 0 then (4:ℝ)/5 else 1/5) = 1
    norm_num [Fin.sum_univ_two]

/-- Binary reduction of the paper's 80% cheese example, in nats. -/
theorem cheese : known (choice 1) mouse (fun i => 2 * hit 0 i + (-1))
    (log 2 + (4/5 * log (4/5) + 1/5 * log (1/5))) := by
  rw [affine _ _ _ (by norm_num)]
  have h := two_action mouse
  rw [two_entropy] at h
  norm_num [ceiling,menu,mouse] at h ⊢
  convert h using 1
  ring

end MEG

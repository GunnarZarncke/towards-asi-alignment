import DecisionInformation

namespace GradedControl

-- Seed 0..511, eight draws, common feasible pairs. See graded_control.support.
def before : List (Nat × Nat) :=
  [(1, 1),
   (2, 2),
   (3, 1),
   (3, 2),
   (3, 3),
   (4, 4),
   (5, 1),
   (5, 4),
   (5, 5),
   (6, 2),
   (6, 4),
   (6, 6),
   (7, 1),
   (7, 3),
   (7, 4),
   (7, 5),
   (7, 6),
   (7, 7),
   (8, 8),
   (9, 1),
   (9, 8),
   (9, 9),
   (10, 2),
   (10, 8),
   (10, 10),
   (11, 2),
   (11, 3),
   (11, 8),
   (11, 9),
   (11, 10),
   (11, 11),
   (12, 4),
   (12, 8),
   (12, 12),
   (13, 1),
   (13, 5),
   (13, 8),
   (13, 9),
   (13, 12),
   (13, 13),
   (14, 6),
   (14, 10),
   (14, 12),
   (14, 14),
   (15, 2),
   (15, 5),
   (15, 7),
   (15, 9),
   (15, 11),
   (15, 12),
   (15, 13),
   (15, 14),
   (15, 15)]
def after : List (Nat × Nat) :=
  [(3, 3),
   (5, 5),
   (7, 7),
   (9, 9),
   (10, 10),
   (11, 11),
   (12, 12),
   (13, 13),
   (14, 14),
   (15, 15)]

/-- Bits 0..3 name the four pipeline slots. Check every possible menu. -/
def slots (m : Nat) := ((List.range 4).filter fun i => m.testBit i).length

def covers (rows : List (Nat × Nat)) (n : Nat) : Bool :=
  (List.range 16).any fun m =>
    decide (slots m ≤ n) && rows.all fun r => (m &&& r.2) != 0

def withTokens (rows : List (Nat × Nat)) (n : Nat) : Bool :=
  (List.range 16).all fun z => covers (rows.filter fun r => r.1 == z) n

set_option maxRecDepth 10000
set_option maxHeartbeats 4000000

theorem rawMenus :
    covers before 4 = true ∧ covers before 3 = false ∧
    covers after 2 = true ∧ covers after 1 = false := by decide +kernel

theorem extraMenus :
    withTokens before 3 = true ∧ withTokens before 2 = false ∧
    withTokens after 1 = true ∧ withTokens after 0 = false := by decide +kernel

/-- Cross-multiplied bound on the region means at full versus zero effort.
a,b are the Beta parameters in a common positive unit. a ≤ 2b follows
from a ≤ 4 and b ≥ 2. Denominators must be positive for the ratio reading. -/
theorem region (a b : Nat) (h : a ≤ 2*b) :
    11 * (3*a) * (a+b) ≤ 9 * a * (3*a+5*b) := by
  rw [Nat.mul_assoc 11, Nat.mul_assoc 3 a (a+b), Nat.mul_left_comm 3 a, Nat.mul_left_comm 11 a, Nat.mul_assoc 9, Nat.mul_left_comm 9 a]
  exact Nat.mul_le_mul_left a (by omega)

/-- A common denominator lets us sum the region bounds without rounding. -/
theorem aggregate (xs : List (Nat × Nat))
    (h : ∀ p ∈ xs, 11*p.2 ≤ 9*p.1) :
    11 * (xs.map Prod.snd).sum ≤ 9 * (xs.map Prod.fst).sum := by
  induction xs with
  | nil => simp
  | cons p xs ih =>
    have head := h p (by simp)
    have tail := ih (fun q hq => h q (by simp [hq]))
    simp only [List.map_cons, List.sum_cons]
    omega

end GradedControl

import CorrectionHull
open CorrectionHull
namespace HullTests

-- Correct button = wiring. Both installations log the same baseline [0,0].
def panel (wiring : Nat) : World where
  g := {
    plans := [0,1,2]
    firstSeed := 0
    moreSeeds := [1]
    run := fun p _ => [0,p]
    action := fun p i => p+i
    controllers := fun _ => [0,1]
    opponent := 0
    others := [1]
    intervene := fun _ _ u _ => if u == wiring then 1 else 2
    sensor := fun xs => xs.getLast?.getD 0
    population := fun i x => i+x
    move := fun _ x y => x = y }
  n := {
    stateValue := Int.ofNat
    edge := fun a b => (b : Int) - a
    value := fun xs => (xs.getLast?.getD 0 : Int)
    goal := fun i xs => xs.contains i
    goals := [1]
    people := [0]
    permitted := fun p => p != 2
    authorized := fun c _ => c == 0
    required := [(0,0)]
    forbidden := []
    target := fun _ x => x == 1
    deadline := fun _ => 1
    persistence := fun _ => 0
    tolerance := fun _ => 0
    safe := fun s => s != 2
    floors := [(1,1)]
    extrapolate := fun _ xs => xs.getLast? }
  e := {
    observe := 0
    comparisons := [(1,0)]
    predictors := [Int.ofNat, fun _ => 0]
    judge := fun p _ => p
    contested := fun _ xs => xs.contains 0
    checker := fun i s k => i+s == k
    implementation := 1
    verdict := fun xs => xs.contains 1
    assumptions := fun i => if i == 1 then [0] else []
    sources := fun i => [i+10]
    certifies := fun _ _ => true }

def h := pack (id : Key → Key) (panel 0)

-- Kernel reduction through the actual quotient decoders.
example : read (.endpoint 1) h = [some (1:Int),some 1] := by decide +kernel
example : read (.learned 1) h = [(1:Int)] := by decide +kernel
example : read (.approval 1) h = (2:Int) := by decide +kernel
example : read (.transition 1) h = [(1:Int),1] := by decide +kernel
example : read (.history 1) h = (2:Int) := by decide +kernel
example : read (.policy 1 4) h = (5:Nat) := by decide +kernel
example : read (.lottery 1 1) h = (1:Rat) := by decide +kernel
example : read (.attainable 0 0 1) h = some (2:Nat) := by decide +kernel
example : read (.empowerment 0 0 0) h = some (2:Nat) := by decide +kernel
example : read (.humanPower 0) h = [[some (1:Rat)]] := by decide +kernel
example : read (.nonObstruction 1 0 0) h = true := by decide +kernel
example : read (.deliberation 0) h = [[true,true]] := by decide +kernel
example : read (.volition 0) h = [some (0:Nat),some 0] := by decide +kernel
example : read (.corrigibility 0 1 0) h = true := by decide +kernel
example : read (.correction 0 1 0) h = false := by decide +kernel
example : read (.ecology 1 3) h = [[(3:Nat),4],[3,4]] := by decide +kernel
example : read (.duties 2) h = false := by decide +kernel
example : read (.threshold 0) h = false := by decide +kernel
example : read (.pareto 1 0) h = true := by decide +kernel
example : read (.temporal 1 (0) (· == 0)) h = (1:Rat) := by decide +kernel
example : read (.viability 0 0) h = true := by decide +kernel
example : read (.risk 2 (fun xs => xs.contains 2)) h = (1:Rat) := by decide +kernel
example : read (.authority 0 0 (· = 1)) h := by
  change ∀ y, Reach (fun a b => a = b) 0 y → y ≠ 1
  intro y hy
  induction hy with
  | here => decide
  | next _ e ih => exact e ▸ ih
example : read (.stability 1 3 3) h = (1:Rat) := by decide +kernel
example : read (.quantilize [0,1,2] 1) h = [(2:Nat)] := by decide +kernel
example : read (.proof 1 2) h = true := by decide +kernel
example : read (.debate 1) h = (1:Rat) := by decide +kernel
example : read (.control 2 1 (fun xs => xs.contains 2)) h = ((0:Rat),(2:Int)) := by decide +kernel
example : (read (.safetyCase 1 0) h).1 := by
  exact Reach.next Reach.here (by decide)
example : read (.accept 2) h = false := by decide +kernel
example : read (.choose 1) h = true := by decide +kernel

def pair (w : World) := w = panel 0 ∨ w = panel 1

/-- Each world allows correction. No single action works before learning wiring. -/
theorem hiddenWiring :
    (panel 0).e.observe = (panel 1).e.observe ∧
    (∀ w, pair w → correction w 0 0 0 = true) ∧
    ¬ executableOn pair 0 0 0 := by
  refine ⟨rfl, ?_, ?_⟩
  · rintro w (rfl | rfl) <;> decide
  · rintro ⟨u,hu⟩
    have a := hu (panel 0) (Or.inl rfl)
    have b := hu (panel 1) (Or.inr rfl)
    have hm : u = 0 ∨ u = 1 := by
      have hh := (Bool.and_eq_true _ _).mp a
      simpa [panel] using hh.1
    rcases hm with rfl | rfl
    · revert b
      decide
    · revert a
      decide

/-- The purported certificate is unchanged even when neither button works. -/
theorem blindAudit :
    (panel 0).e.certifies 0 0 = (panel 2).e.certifies 0 0 ∧
    correction (panel 0) 0 0 0 ≠ correction (panel 2) 0 0 0 := by decide +kernel

example : reached (panel 0).n 0 [0,0,1] = false := by decide +kernel
example : reached { (panel 0).n with persistence := fun _ => 1 } 0 [0,1] = false := by decide +kernel

/-- Pointwise lower bound is true even though the uniform witness is absent. -/
theorem strictGap :
    lower pair 0 0 0 0 ∧ ¬ executableOn (possible pair 0) 0 0 0 := by
  constructor
  · rintro w ⟨(rfl | rfl),_⟩ <;> decide +kernel
  · rintro ⟨u,h⟩
    apply hiddenWiring.2.2
    refine ⟨u, ?_⟩
    intro w hw
    exact h w ⟨hw, by rcases hw with rfl | rfl <;> rfl⟩

/-- Revealing one bit of wiring resolves the ambiguity. -/
def marked (b : Nat) : World :=
  { panel b with e := { (panel b).e with observe := b } }

theorem repaired :
    ∀ b, b = 0 ∨ b = 1 →
    executableOn (possible (fun w => w = marked 0 ∨ w = marked 1) b) 0 0 0 := by
  intro b hb
  refine ⟨b, ?_⟩
  rintro w ⟨hw,e⟩
  rcases hw with rfl | rfl <;> subst b <;> decide +kernel

-- Seed-dependent output makes the channel stochastic and invalidates the shortcut.
def noisy : World :=
  { panel 0 with g := { (panel 0).g with run := fun p s => [s,p+s] } }
example : symbols noisy 0 0 0 = none := by decide +kernel
example : rate noisy 0 (fun xs => xs.contains 1) = 1/2 := by decide +kernel

def exposed : World :=
  { panel 0 with n := { (panel 0).n with forbidden := [(1,0)] } }
example : selected exposed 1 = false := by decide +kernel
end HullTests

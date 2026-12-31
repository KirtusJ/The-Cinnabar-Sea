import Std

namespace Cinnabar.Peace

-- The first two numbers in a pair can be supplied in either order.
-- The ten bytes after them belong to the same bilateral campaign.
def pair (i j : Nat) := 8192 + 12 * (min i j * 15 + max i j)

theorem shared (i j : Nat) : pair i j = pair j i := by
  unfold pair
  omega

theorem beforeClaims {i j : Nat} (hi : i < 15) (hj : j < 15) :
    8192 ≤ pair i j ∧ pair i j + 12 ≤ 10892 := by
  unfold pair
  omega

theorem distinctRegisters {a b c d : Nat} (hab : a < b) (hcd : c < d)
    (hb : b < 15) (hd : d < 15) (h : a ≠ c ∨ b ≠ d) :
    pair a b + 12 ≤ pair c d ∨ pair c d + 12 ≤ pair a b := by
  unfold pair
  omega

theorem householdBounds {p i : Nat} (hp : p < 57) (hi : i < 15) :
    10892 + p < 10952 ∧ 10952 + p < 11012 ∧ 11012 + 16 * i + 16 ≤ 12288 := by
  omega

-- A payment can be offered in either direction. The game rejects
-- transfers outside these bounds before executing either half.
theorem payment {a b v : Int}
    (ha : 0 ≤ a + v ∧ a + v ≤ 250) (hb : 0 ≤ b - v ∧ b - v ≤ 250) :
    (a + v) + (b - v) = a + b ∧ 0 ≤ a + v ∧ a + v ≤ 250 ∧
    0 ≤ b - v ∧ b - v ≤ 250 := by
  omega

-- Aggregate all changes before recognizing capitals or dissolving a
-- court. The amounts given and received need not agree.
theorem exchange {a b u v : Int}
    (ha : 0 < a - u + v) (hb : 0 < b - v + u) (limit : a + b ≤ 57) :
    (a - u + v) + (b - v + u) = a + b ∧
    1 ≤ a - u + v ∧ a - u + v < 57 ∧ 1 ≤ b - v + u ∧ b - v + u < 57 := by
  omega

-- Given a constant claimant and reopening date, the winter boundary
-- alone cannot switch on a dormant tower before contact.
def worksOpen (claimant recovery year winter : Nat) : Prop :=
  claimant = 0 ∧ recovery ≤ year - winter

theorem sameGround (c r y : Nat) :
    worksOpen c r (y + 1) 1 ↔ worksOpen c r y 0 := by
  simp [worksOpen]

theorem heldTower (c r y w : Nat) (h : 0 < c) : ¬ worksOpen c r y w := by
  unfold worksOpen
  omega

-- Only an open trading pass with neither side marching and no
-- requested payment or district is eligible. While those gates hold,
-- extra concessions or extra idle winters cannot undo a signature.
def quietScore (base idle wait : Int) : Int :=
  if base < 0 then min 0 (base + 2 * max 0 (idle - wait)) else base

theorem quietAccepts (b t w : Int) :
    0 ≤ quietScore b t w ↔ 0 ≤ b + 2 * max 0 (t - w) := by
  unfold quietScore
  split <;> omega

theorem noLostSignature {b t w grant elapsed : Int}
    (signed : 0 ≤ quietScore b t w) (hg : 0 ≤ grant) (ht : 0 ≤ elapsed) :
    0 ≤ quietScore (b + grant) (t + elapsed) w := by
  rw [quietAccepts] at signed ⊢
  omega

theorem noSurplus {b t w : Int} (h : b < 0) : quietScore b t w ≤ 0 := by
  unfold quietScore
  split <;> omega

-- This is deliberately narrow. Changes to terrain, orders and aid
-- still require the executable gameplay tests.
#print axioms shared
#print axioms beforeClaims
#print axioms distinctRegisters
#print axioms householdBounds
#print axioms payment
#print axioms exchange
#print axioms sameGround
#print axioms heldTower
#print axioms quietAccepts
#print axioms noLostSignature
#print axioms noSurplus

end Cinnabar.Peace

import Std

namespace Cinnabar.Commands

-- keepRoll in source/marches.txt. Defense slot 3 is the fallback.
def officers (attack defense : Nat) : Nat := attack + 4 * defense

theorem roundTrip {a d : Nat} (ha : a < 3) (hd : d < 4) :
    officers a d < 16 ∧ officers a d % 4 = a ∧ officers a d / 4 = d := by
  unfold officers
  omega

theorem distinctPairs {a d a' d' : Nat} (ha : a < 3) (ha' : a' < 3)
    (h : officers a d = officers a' d') : a = a' ∧ d = d' := by
  unfold officers at h
  omega

-- The regulars use the court ledger. These offsets are for formations 1 and 2.
def start (i k : Nat) : Nat := 4096 + (i * 2 + k - 1) * 80

theorem inBounds {i k : Nat} (hi : i < 15) (hk : 1 ≤ k) (hk' : k ≤ 2) :
    4096 ≤ start i k ∧ start i k + 80 ≤ 6496 ∧ start i k + 80 < 6500 := by
  unfold start
  omega

theorem nonOverlap {i j k l : Nat} (hk : 1 ≤ k) (hk' : k ≤ 2)
    (hl : 1 ≤ l) (hl' : l ≤ 2) (hne : i ≠ j ∨ k ≠ l) :
    start i k + 80 ≤ start j l ∨ start j l + 80 ≤ start i k := by
  unfold start
  omega

#print axioms roundTrip
#print axioms distinctPairs
#print axioms inBounds
#print axioms nonOverlap

end Cinnabar.Commands

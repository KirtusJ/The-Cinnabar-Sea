import Std

/- The Cinnabar Sea. Pure specifications of the campaign rules.
   The Humboldt bench in Audit.txt checks their connection to the game. -/
set_option autoImplicit false
namespace Cinnabar

/- companies.txt / fileCount
   Round two boundaries of a single company, keeping the residual middle.
   The arithmetic holds for any natural headcount, even below file size. -/
def boundary (head share : Nat) : Nat := (head * share + 50) / 100

theorem boundary_mono (head a b : Nat) (hab : a <= b) :
    boundary head a <= boundary head b := by
  have h := Nat.mul_le_mul_left head hab
  unfold boundary
  omega

theorem company_exact (head guards scouts pioneers : Nat)
    (total : guards + scouts + pioneers = 100) :
    let g := boundary head guards
    let s := boundary head (100 - pioneers) - g
    let p := head - boundary head (100 - pioneers)
    g + s + p = head := by
  have h := boundary_mono head guards (100 - pioneers) (by omega)
  have k := boundary_mono head (100 - pioneers) 100 (by omega)
  have finish : boundary head 100 = head := by unfold boundary; omega
  dsimp
  omega

/- Each outside file misses its allotted number by at most half a
   soldier. The middle file absorbs both rounding errors. Seven troops
   suffice to put a soldier in each of the three legal branches. -/
theorem representation (head guards scouts pioneers : Nat)
    (sum : guards + scouts + pioneers = 100)
    (gmin : 15 <= guards) (smin : 15 <= scouts) (pmin : 15 <= pioneers)
    (size : 7 <= head) :
    let g := boundary head guards
    let s := boundary head (100 - pioneers) - g
    let p := head - boundary head (100 - pioneers)
    0 < g ∧ 0 < s ∧ 0 < p ∧
    100*g <= head*guards + 50 ∧ head*guards <= 100*g + 49 ∧
    100*s <= head*scouts + 99 ∧ head*scouts <= 100*s + 99 ∧
    100*p <= head*pioneers + 49 ∧ head*pioneers <= 100*p + 50 := by
  have sum' := congrArg (fun share => head * share) sum
  dsimp at sum'
  rw [Nat.mul_add, Nat.mul_add] at sum'
  have gs : head * (100 - pioneers) = head*guards + head*scouts := by
    rw [show 100 - pioneers = guards + scouts by omega, Nat.mul_add]
  have g1 := Nat.mul_le_mul_left head gmin
  have s1 := Nat.mul_le_mul_left head smin
  have p1 := Nat.mul_le_mul_left head pmin
  dsimp [boundary]
  omega

/- companies.txt / fieldOrder, orders 3 to 5. Rename the branch to grow
   chosen, the larger of the remaining branches donor, and the third other.
   Shares are in percentage points, all in multiples of five. -/
def validShare (n : Nat) : Prop := 15 <= n ∧ n <= 60 ∧ n % 5 = 0
def transfer (chosen donor : Nat) : Nat := min 10 (min (60-chosen) (donor-15))

theorem reforms (chosen donor other : Nat)
    (shares : chosen + donor + other = 100)
    (dc : validShare chosen) (dd : validShare donor) (do' : validShare other)
    (larger : other <= donor) (room : chosen < 60) :
    let moved := transfer chosen donor
    moved = min 10 (60-chosen) ∧ (moved = 5 ∨ moved = 10) ∧
    validShare (chosen + moved) ∧ validShare (donor - moved) ∧
    (chosen + moved) + (donor - moved) + other = 100 := by
  dsimp [validShare, transfer] at *
  omega

/- companies.txt / formation, attackFactors and defenseFactors. The
   two sides use the same signal encoding, with the high trit set on
   offense. A counter contributes four points before scaling. -/
theorem decode (mine theirs attack : Nat) (m : mine < 3)
    (t : theirs < 3) (a : attack < 2) :
    let s := mine + 3*theirs + 9*attack
    s < 18 ∧ s%3 = mine ∧ (s/3)%3 = theirs ∧ s/9 = attack := by
  dsimp
  omega

def counter (mine theirs : Nat) : Int :=
  (if (mine + 1)%3 = theirs then 4 else 0) -
    (if (theirs + 1)%3 = mine then 4 else 0)

theorem counter_symmetry (mine theirs : Nat) :
    counter mine theirs = -counter theirs mine := by
  unfold counter
  omega

theorem cycle : ∀ p : Fin 3,
    counter p.val p.val = 0 ∧
    counter p.val ((p.val + 1)%3) = 4 ∧
    counter p.val ((p.val + 2)%3) = -4 := by decide

def casualties (head : Nat) (raw : Int) : Nat :=
  min head (max 1 raw).toNat

theorem losses (head : Nat) (raw : Int) :
    casualties head raw <= head ∧ (casualties head raw = 0 ↔ head = 0) := by
  unfold casualties
  omega

/- Fix the battle result, headcount and other loss modifiers. The
   base includes those other modifiers, and may be negative. Vary
   only our signal, allowing for the opposing counter penalty. -/
def exposed (head : Nat) (base : Int) (own opp : Nat) : Nat :=
  casualties head
    (base + (if own = 0 then -2 else if own = 2 then 3 else 0) +
       (if (opp + 1)%3 = own then 2 else 0))

theorem same_outcome (head : Nat) (base : Int) (opp : Nat) :
    exposed head base 0 opp <= exposed head base 1 opp ∧
    exposed head base 1 opp <= exposed head base 2 opp := by
  unfold exposed casualties
  simp
  omega

/- marches.txt / resolve and counsel.txt / chances
   Exact enumeration, conditional on the two strengths before either die.
   No independence or randomness assumptions enter the pair counting. -/
def winsInRow (gap : Int) : Nat -> Nat
  | 0 => 0
  | n + 1 => winsInRow gap n + if gap > (n : Int) then 1 else 0

theorem row_count (gap : Int) (n : Nat) :
    winsInRow gap n = min n gap.toNat := by
  induction n with
  | zero => simp [winsInRow]
  | succ n ih =>
    rw [winsInRow, ih]
    split <;> omega

def enumerated (a b : Int) : Nat -> Nat
  | 0 => 0
  | j + 1 => enumerated a b j + winsInRow (a + j - b) 31

def preview (a b : Int) : Nat -> Nat
  | 0 => 0
  | j + 1 => preview a b j + min 31 (a + j - b).toNat

theorem all_pairs (a b : Int) (n : Nat) :
    enumerated a b n = preview a b n := by
  induction n with
  | zero => rfl
  | succ j ih => rw [enumerated, preview, ih, row_count]

theorem dominance (a b c d : Int) (n : Nat) (h : a - b <= c - d) :
    preview a b n <= preview c d n := by
  induction n with
  | zero => exact Nat.le_refl 0
  | succ j ih => rw [preview, preview]; omega

/- When the attacker gains one point, the newly winning pairs
   are precisely the old ties. The endpoints include 0 and 30. -/
def ties (a b : Int) : Nat -> Nat
  | 0 => 0
  | j + 1 => ties a b j +
      if 0 <= a + j - b ∧ a + j - b <= 30 then 1 else 0

theorem one_more (a b : Int) (n : Nat) :
    preview (a+1) b n = preview a b n + ties a b n := by
  induction n with
  | zero => rfl
  | succ j ih =>
    rw [preview, preview, ties]
    split <;> omega

theorem ceiling (a b : Int) (n : Nat) : preview a b n <= 31 * n := by
  induction n with
  | zero => simp [preview]
  | succ n ih => rw [preview]; omega

theorem ties_defend (a : Int) : preview a a 31 = 465 := by
  have lo := dominance 0 0 a a 31 (by omega)
  have hi := dominance a a 0 0 31 (by omega)
  have val : preview 0 0 31 = 465 := by decide
  omega

theorem all_lost (a b : Int) (h : a + 30 <= b) : preview a b 31 = 0 := by
  have hi := dominance a b 0 30 31 (by omega)
  have val : preview 0 30 31 = 0 := by decide
  omega

theorem all_won (a b : Int) (h : b + 31 <= a) : preview a b 31 = 961 := by
  have lo := dominance 31 0 a b 31 (by omega)
  have val : preview 31 0 31 = 961 := by decide
  have hi := ceiling a b 31
  omega

/- Display is in tenths of a percent. With the odd denominator 961 the
   complementary defender and attacker readouts add to precisely 100.0. -/
def tenths (n : Nat) : Nat := (n * 1000 + 480) / 961
theorem displayed_total (n : Nat) (bound : n <= 961) :
    tenths n + tenths (961 - n) = 1000 := by
  unfold tenths
  omega

/- halls.txt / seatTale, seatVerdict and hearing
   A stage number starts at zero and is consumed only on a ruling. A
   terminal entry sets stage 7 and first or second settlement form.
   Visitor letters do not call this transition. -/
def nextStage (stage choice : Nat) : Nat :=
  if stage < 3 then stage * 2 + choice + 1 else 7
def disposition (stage choice : Nat) : Nat :=
  if stage < 3 then 0 else 1 + choice

theorem depth_three (first second last : Nat)
    (a : first <= 1) (b : second <= 1) (c : last <= 1) :
    let middle := nextStage 0 first
    let leaf := nextStage middle second
    1 <= middle ∧ middle <= 2 ∧ leaf = 3 + 2*first + second ∧
    3 <= leaf ∧ leaf <= 6 ∧ nextStage leaf last = 7 ∧
    disposition 0 first = 0 ∧ disposition middle second = 0 ∧
    disposition leaf last = 1 + last ∧ 1 + last <= 2 := by
  have ha : first = 0 ∨ first = 1 := by omega
  have hb : second = 0 ∨ second = 1 := by omega
  have hc : last = 0 ∨ last = 1 := by omega
  rcases ha with rfl | rfl <;>
    rcases hb with rfl | rfl <;>
    rcases hc with rfl | rfl <;>
    decide

theorem distinct_leaf (a b c d : Nat)
    (hb : b <= 1) (hd : d <= 1)
    (h : 3 + 2*a + b = 3 + 2*c + d) :
    a = c ∧ b = d := by omega

theorem same_seat (court stage : Nat) (i : court < 15) (s : stage < 7) :
    (7*court + stage)/7 = court ∧ 7*court + stage < 105 := by omega

theorem due_dates (start r1 r2 r3 : Nat)
    (s : start <= 3) (a : r1 < 3) (b : r2 < 3) (c : r3 < 4) :
    let second := start + 3 + r1
    let third := second + 5 + r2 + r3
    3 <= second - start ∧ second - start <= 5 ∧
    5 <= third - second ∧ third - second <= 10 ∧ third <= 18 := by
  dsimp
  omega

#print axioms company_exact
#print axioms representation
#print axioms reforms
#print axioms decode
#print axioms cycle
#print axioms losses
#print axioms same_outcome
#print axioms all_pairs
#print axioms one_more
#print axioms ties_defend
#print axioms displayed_total
#print axioms depth_three
#print axioms same_seat
end Cinnabar

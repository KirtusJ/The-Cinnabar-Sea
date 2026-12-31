import Std

namespace Cinnabar.Registers

-- Both packets used 16-byte court records followed by a shared 20-byte page.
def row (base i : Nat) := base + 16*i

theorem leafSafe {i : Nat} (hi : i < 15) :
    7500 ≤ row 7500 i ∧ row 7500 i + 16 ≤ 7740 ∧ 7740+20 ≤ 7800 ∧
    7800 ≤ row 7800 i ∧ row 7800 i + 16 ≤ 8040 ∧ 8040+20 ≤ 8192 := by
  unfold row
  omega

theorem unique (b i j : Nat) (hne : i ≠ j) :
    row b i + 16 ≤ row b j ∨ row b j + 16 ≤ row b i := by
  unfold row
  omega

def sight (winter court : Nat) := 21440 + winter*15 + court

theorem registers {i j p y : Nat} (hi : i < 15) (hj : j < 15) (hp : p < 57)
    (hy : y ≤ 200) :
    20480+48*i+48 ≤ 21200 ∧ 21200+15*i+j < 21440 ∧
    sight y j < 24464 ∧ 24464+p < 24522 ∧
    24522 + 54 = 24576 ∧ 32768 + 24576 = 57344 := by
  unfold sight
  omega

theorem winterInverse {y i : Nat} (hi : i < 15) :
    (sight y i - 21440) / 15 = y ∧ (sight y i - 21440) % 15 = i := by
  unfold sight
  omega

-- SEA684.F has overlapping numeric ranges with later stories. Remap only
-- when the respective packet flag is present, and only while reading F.
theorem separate {x y : Nat} (hx : 81 ≤ x ∧ x ≤ 92) (hy : 93 ≤ y ∧ y ≤ 106) :
    160 ≤ x+79 ∧ x+79 ≤ 171 ∧ x+79 < 172 ∧
    176 < y+84 ∧ y+84 ≤ 190 ∧ y+84 < 256 := by
  omega

def stamp (r : Nat) := if r = 1 then 25 else if r = 3 then 10 else if r = 4 then 7 else 13

theorem order : stamp 1 > stamp 2 ∧ stamp 2 > stamp 3 ∧ stamp 3 > stamp 4 ∧
    stamp 2 * 200 = 2600 ∧ stamp 4 * 200 = 1400 := by decide

-- The live timer advances once when no whole seconds remain. Its caller
-- discards elapsed time on prompt, focus loss or a speed change.
theorem due (t d hz : Nat) (h : 0 < hz) :
    d - t / hz = 0 ↔ d * hz ≤ t := by
  rw [Nat.sub_eq_zero_iff_le, Nat.le_div_iff_mul_le h]

theorem finalWinter {winter : Nat} (h : winter < 200) :
    684 + winter ≤ 883 ∧ (684 + winter = 883 ↔ winter+1=200) := by omega

theorem sideBooks {i : Nat} (hn : i < 15) :
    7760 ≤ 7760 + 2*i ∧ 7760 + 2*i + 2 ≤ 7800 ∧
    8060 ≤ 8060 + 8*i ∧ 8060 + 8*i + 8 ≤ 8192 := by omega

theorem sideSeparate (i j : Nat) (hne : i ≠ j) :
    (7760 + 2*i + 2 ≤ 7760 + 2*j ∨ 7760 + 2*j + 2 ≤ 7760 + 2*i) ∧
    (8060 + 8*i + 8 ≤ 8060 + 8*j ∨ 8060 + 8*j + 8 ≤ 8060 + 8*i) := by omega

-- The fourth battle map must finish before the residents' register.
def fieldMap (i : Nat) := 6760 + 58*i

theorem borders {i p : Nat} (hi : i < 4) (hp : p < 57) :
    6700 + 4*15 ≤ fieldMap i ∧ fieldMap i + p < fieldMap i + 57 ∧
    fieldMap i + 58 ≤ 7000 := by
  unfold fieldMap
  omega

theorem separateBattles (i j : Nat) (hne : i ≠ j) :
    fieldMap i + 58 ≤ fieldMap j ∨ fieldMap j + 58 ≤ fieldMap i := by
  unfold fieldMap
  omega

-- One decrement per annual account. An ally needed in the winter
-- printed beside its name will already have left before the battle.
theorem aidAtContact (duration turns : Nat) :
    0 < duration - turns ↔ duration > turns := by omega

theorem printedWinter (spring duration turns : Nat)
    (hd : 0 < duration) (ht : 0 < turns) :
    spring + turns - 1 < spring + duration - 1 ↔ duration > turns := by omega

#print axioms borders
#print axioms separateBattles
#print axioms aidAtContact
#print axioms printedWinter
#print axioms sideBooks
#print axioms sideSeparate
#print axioms leafSafe
#print axioms unique
#print axioms registers
#print axioms winterInverse
#print axioms separate
#print axioms order
#print axioms due
#print axioms finalWinter
end Cinnabar.Registers

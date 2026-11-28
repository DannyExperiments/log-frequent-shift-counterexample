import Std
namespace ShiftProfile
/-- Integer height above the complement of the plateau [s,s+j]. -/
def peak (s j n : Nat) := j-((s-n)+(n-(s+j)))

theorem local_slope (s j n : Nat) :
    peak s j (n+1) ≤ peak s j n + 1 ∧ peak s j n ≤ peak s j (n+1)+1 := by
  unfold peak; omega

def level (centers : Nat → List Nat) (j n : Nat) : Nat :=
  ((centers j).map (fun s => peak s j n)).foldr max 0

def scan (centers : Nat → List Nat) (n : Nat) : Nat → Nat
  | 0 => level centers 0 n
  | j+1 => max (scan centers n j) (level centers (j+1) n)

def height (centers : Nat → List Nat) (n : Nat) := scan centers n n

theorem level_le {c : Nat → List Nat} {j n b : Nat} (h : ∀ s ∈ c j, peak s j n ≤ b) :
    level c j n ≤ b := by
  unfold level
  generalize he : c j = xs at *
  clear he
  induction xs with
  | nil => simp
  | cons s t ih => simp only [List.map_cons,List.foldr_cons,Nat.max_le];exact ⟨h s (by simp),ih (by grind)⟩

theorem member_le {c : Nat → List Nat} {j n s : Nat} (m : s ∈ c j) : peak s j n ≤ level c j n := by
  unfold level
  generalize he : c j = xs at *
  clear he
  induction xs with
  | nil => simp at m
  | cons a t ih =>
    simp only [List.map_cons,List.foldr_cons]
    rcases List.mem_cons.mp m with rfl | mem
    · exact Nat.le_max_left _ _
    · exact Nat.le_trans (ih mem) (Nat.le_max_right _ _)

theorem stage_le (c : Nat → List Nat) (n j k : Nat) (h : j≤k) : level c j n ≤ scan c n k := by
  induction k with
  | zero =>
    have eq : j=0 := by omega
    subst j
    exact Nat.le_refl _
  | succ k ih =>
    by_cases eq : j=k+1
    · subst j;exact Nat.le_max_right _ _
    · exact Nat.le_trans (ih (by omega)) (Nat.le_max_left _ _)

theorem least_upper {c : Nat → List Nat} {n k b : Nat} (h : ∀ j, j≤k → ∀ s ∈ c j, peak s j n ≤ b) :
    scan c n k ≤ b := by
  induction k with
  | zero => exact level_le (h _ (by omega))
  | succ k ih => exact Nat.max_le.mpr ⟨ih (by grind), level_le (h _ (by omega))⟩

theorem dominates {c : Nat → List Nat} (far : ∀ j s, s ∈ c j → 2*j ≤ s) (j n s : Nat)
    (mem : s ∈ c j) : peak s j n ≤ height c n := by
  by_cases hj : j ≤ n
  · exact Nat.le_trans (member_le mem) (stage_le c n j n hj)
  · have := far j s mem; unfold peak; omega

theorem profile {c : Nat → List Nat} (far : ∀ j s, s ∈ c j → 2*j ≤ s) :
    (∀ n, height c (n+1) ≤ height c n+1 ∧ height c n ≤ height c (n+1)+1) ∧
    (∀ j s h, s ∈ c j → h ≤ j → j ≤ height c (s+h)) := by
  constructor
  · intro n
    constructor
    · apply least_upper
      intro j _ s mem
      exact Nat.le_trans (local_slope s j n).1 (Nat.add_le_add_right (dominates far j n s mem) 1)
    · apply least_upper
      intro j _ s mem
      exact Nat.le_trans (local_slope s j n).2 (Nat.add_le_add_right (dominates far j (n+1) s mem) 1)
  · intro j s h mem hh
    have hp : peak s j (s+h)=j := by unfold peak;omega
    simpa [hp] using dominates far j (s+h) s mem
end ShiftProfile
#print axioms ShiftProfile.profile

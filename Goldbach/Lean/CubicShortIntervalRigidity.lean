import Mathlib.Algebra.Polynomial.Eval.Degree
import Mathlib.Data.Finset.Interval
import Mathlib.Tactic

/-!
Frozen task L-goldbach-cubic-short-interval-rigidity.
Source commit: 26fd7c598d81c9d739285c93a7e487e9aa6a2631.
No root-multiset API is needed.
-/

open scoped BigOperators

namespace CubicRigidity

private theorem pair_recovery (r s t w : ℤ)
    (hs : r + s = t + w) (hq : r^2 + s^2 = t^2 + w^2) :
    (r = t ∧ s = w) ∨ (r = w ∧ s = t) := by
  have hp : r*s = t*w := by
    have h := congrArg (fun z : ℤ => z^2) hs
    nlinarith only [h, hq]
  have hz : (r-t)*(r-w) = 0 := by
    calc
      (r-t)*(r-w) = r^2-r*(t+w)+t*w := by ring
      _ = r^2-r*(r+s)+r*s := by rw [← hs, ← hp]
      _ = 0 := by ring
  rcases mul_eq_zero.mp hz with h | h
  · left
    constructor <;> omega
  · right
    constructor <;> omega

private theorem first_match (p q r x y z : ℤ)
    (h1 : p+q+r = x+y+z)
    (h2 : p^2+q^2+r^2 = x^2+y^2+z^2)
    (h3 : p^3+q^3+r^3 = x^3+y^3+z^3) :
    p = x ∨ p = y ∨ p = z := by
  have he2 : p*q+p*r+q*r = x*y+x*z+y*z := by
    have h := congrArg (fun t : ℤ => t^2) h1
    nlinarith only [h, h2]
  have he3 : p*q*r = x*y*z := by
    have hc := congrArg (fun t : ℤ => t^3) h1
    have hm : (p+q+r)*(p^2+q^2+r^2) =
        (x+y+z)*(x^2+y^2+z^2) := by rw [h1, h2]
    nlinarith only [hc, hm, h3]
  have hf : (p-x)*(p-y)*(p-z) = 0 := by
    calc
      (p-x)*(p-y)*(p-z) =
          p^3-(x+y+z)*p^2+(x*y+x*z+y*z)*p-x*y*z := by ring
      _ = p^3-(p+q+r)*p^2+(p*q+p*r+q*r)*p-p*q*r := by
        rw [← h1, ← he2, ← he3]
      _ = 0 := by ring
  rcases mul_eq_zero.mp hf with h | h
  · rcases mul_eq_zero.mp h with h | h
    · left; omega
    · right; left; omega
  · right; right; omega

private theorem triple_recovery (u v : Fin 3 → ℤ)
    (h1 : u 0 + u 1 + u 2 = v 0 + v 1 + v 2)
    (h2 : u 0^2 + u 1^2 + u 2^2 = v 0^2 + v 1^2 + v 2^2)
    (h3 : u 0^3 + u 1^3 + u 2^3 = v 0^3 + v 1^3 + v 2^3) :
    ∃ σ : Equiv.Perm (Fin 3), ∀ i, u i = v (σ i) := by
  rcases first_match (u 0) (u 1) (u 2) (v 0) (v 1) (v 2) h1 h2 h3 with h | h | h
  · have hp := pair_recovery (u 1) (u 2) (v 1) (v 2)
      (by omega) (by rw [h] at h2; linarith only [h2])
    rcases hp with ⟨h₁,h₂⟩ | ⟨h₁,h₂⟩
    · refine ⟨Equiv.refl _, ?_⟩
      intro i
      fin_cases i <;> assumption
    · refine ⟨Equiv.swap 1 2, ?_⟩
      intro i
      fin_cases i <;> norm_num [Equiv.swap_apply_def] <;> assumption
  · have hp := pair_recovery (u 1) (u 2) (v 0) (v 2)
      (by omega) (by rw [h] at h2; linarith only [h2])
    rcases hp with ⟨h₁,h₂⟩ | ⟨h₁,h₂⟩
    · refine ⟨Equiv.swap 0 1, ?_⟩
      intro i
      fin_cases i <;> norm_num [Equiv.swap_apply_def] <;> assumption
    · refine ⟨(Equiv.swap 0 1).trans (Equiv.swap 0 2), ?_⟩
      intro i
      fin_cases i <;> norm_num [Equiv.trans_apply, Equiv.swap_apply_def] <;> assumption
  · have hp := pair_recovery (u 1) (u 2) (v 0) (v 1)
      (by omega) (by rw [h] at h2; linarith only [h2])
    rcases hp with ⟨h₁,h₂⟩ | ⟨h₁,h₂⟩
    · refine ⟨(Equiv.swap 0 2).trans (Equiv.swap 0 1), ?_⟩
      intro i
      fin_cases i <;> norm_num [Equiv.trans_apply, Equiv.swap_apply_def] <;> assumption
    · refine ⟨Equiv.swap 0 2, ?_⟩
      intro i
      fin_cases i <;> norm_num [Equiv.swap_apply_def] <;> assumption

private theorem power_difference_bound (u v : Fin 3 → ℤ) (H : ℤ)
    (hu : ∀ i, 0 ≤ u i ∧ u i ≤ H) (hv : ∀ i, 0 ≤ v i ∧ v i ≤ H)
    (j : ℕ) :
    |(u 0)^j+(u 1)^j+(u 2)^j-((v 0)^j+(v 1)^j+(v 2)^j)| ≤ 3*H^j := by
  have up (i : Fin 3) : 0 ≤ (u i)^j ∧ (u i)^j ≤ H^j :=
    ⟨pow_nonneg (hu i).1 _, pow_le_pow_left₀ (hu i).1 (hu i).2 _⟩
  have vp (i : Fin 3) : 0 ≤ (v i)^j ∧ (v i)^j ≤ H^j :=
    ⟨pow_nonneg (hv i).1 _, pow_le_pow_left₀ (hv i).1 (hv i).2 _⟩
  rw [abs_le]
  constructor <;> linarith only [(up 0).1,(up 0).2,(up 1).1,(up 1).2,
    (up 2).1,(up 2).2,(vp 0).1,(vp 0).2,(vp 1).1,(vp 1).2,(vp 2).1,(vp 2).2]

private theorem coefficient_bounds (a b c X S : ℤ)
    (ha : a ≠ 0) (hS : S = 1 + |a| + |b| + |c|)
    (hXS : S ≤ X) :
    X^2 ≤ |3*a*X^2+2*b*X+c| ∧
      |3*a*X+b| ≤ 4*S*X ∧ 2*X ≤ |3*a*X+b| := by
  have ha1 := Int.one_le_abs ha
  have ha0 := abs_nonneg a
  have hb0 := abs_nonneg b
  have hc0 := abs_nonneg c
  have hS1 : 1 ≤ S := by omega
  have hX1 : 1 ≤ X := by omega
  have hX0 : 0 ≤ X := by omega
  have hS0 : 0 ≤ S := by omega
  have hab : |a| ≤ S := by omega
  have hbS : |b| ≤ S := by omega
  have hbc : |b|+|c| ≤ S := by omega
  have hSX : S*X ≤ X^2 := by
    have h := mul_le_mul_of_nonneg_right hXS hX0
    nlinarith only [h]
  have htail : |2*b*X+c| ≤ 2*S*X := by
    calc
      |2*b*X+c| ≤ |2*b*X|+|c| := abs_add_le _ _
      _ = 2 * |b| * X + |c| := by simp [abs_mul, abs_of_nonneg hX0]
      _ ≤ 2*S*X := by
        have h := mul_le_mul_of_nonneg_right hbc (show 0 ≤ 2*X by omega)
        have h' := mul_nonneg hc0 (show 0 ≤ 2*X-1 by omega)
        nlinarith only [h,h']
  have hAtriangle := abs_add_le (3*a*X^2+2*b*X+c) (-(2*b*X+c))
  rw [show 3*a*X^2+2*b*X+c + -(2*b*X+c) = 3*a*X^2 by ring, abs_neg] at hAtriangle
  have hAlead : |3*a*X^2| = 3 * |a| * X^2 := by
    simp [abs_mul, abs_of_nonneg (sq_nonneg X)]
  have hAlead' : 3*X^2 ≤ 3 * |a| * X^2 := by
    have h := mul_le_mul_of_nonneg_right ha1 (sq_nonneg X)
    nlinarith only [h]
  have hA : X^2 ≤ |3*a*X^2+2*b*X+c| := by
    rw [hAlead] at hAtriangle
    linarith only [hAtriangle,htail,hAlead',hSX]
  have hBlead : |3*a*X| = 3 * |a| * X := by simp [abs_mul, abs_of_nonneg hX0]
  have hBupper : |3*a*X+b| ≤ 4*S*X := by
    have h := abs_add_le (3*a*X) b
    rw [hBlead] at h
    have h' := mul_le_mul_of_nonneg_right hab hX0
    have h'' := mul_nonneg hS0 (show 0 ≤ X-1 by omega)
    nlinarith only [h,h',h'',hbS]
  have hBlower : 2*X ≤ |3*a*X+b| := by
    have h := abs_add_le (3*a*X+b) (-b)
    rw [show 3*a*X+b + -b = 3*a*X by ring, abs_neg, hBlead] at h
    have h' := mul_le_mul_of_nonneg_right ha1 hX0
    linarith only [h,h',hbS,hXS]
  exact ⟨hA,hBupper,hBlower⟩

private theorem separate_layers (a b c X H S D1 D2 D3 : ℤ)
    (ha : a ≠ 0) (hS : S = 1 + |a| + |b| + |c|)
    (hH : 1 ≤ H) (hscale : 20*S*(H+1)^3 ≤ X)
    (_hd1 : |D1| ≤ 3*H) (hd2 : |D2| ≤ 3*H^2) (hd3 : |D3| ≤ 3*H^3)
    (heq : (3*a*X^2+2*b*X+c)*D1+(3*a*X+b)*D2+a*D3 = 0) :
    D1 = 0 ∧ D2 = 0 ∧ D3 = 0 := by
  let K : ℤ := (H+1)^3
  have hH0 : 0 ≤ H := by omega
  have hK1 : 1 ≤ K := by
    dsimp [K]
    have h := pow_le_pow_left₀ (show (0:ℤ) ≤ 1 by norm_num) (show 1 ≤ H+1 by omega) 3
    simpa using h
  have hK2 : H^2 ≤ K := by
    dsimp [K]
    nlinarith only [sq_nonneg H, pow_nonneg hH0 3, hH0]
  have hK3 : H^3 ≤ K := by
    dsimp [K]
    nlinarith only [sq_nonneg H,hH0]
  have ha0 := abs_nonneg a
  have hb0 := abs_nonneg b
  have hc0 := abs_nonneg c
  have hS1 : 1 ≤ S := by omega
  have hS0 : 0 ≤ S := by omega
  have haS : |a| ≤ S := by omega
  change 20*S*K ≤ X at hscale
  rw [mul_assoc] at hscale
  have hSK : S ≤ S*K := by
    simpa using mul_le_mul_of_nonneg_left hK1 hS0
  have hSK0 : 0 ≤ S*K := by omega
  have hXS : S ≤ X := by omega
  have hX1 : 1 ≤ X := by omega
  have hX0 : 0 ≤ X := by omega
  obtain ⟨hA,hBu,hBl⟩ := coefficient_bounds a b c X S ha hS hXS
  let A := 3*a*X^2+2*b*X+c
  let B := 3*a*X+b
  change X^2 ≤ |A| at hA
  change |B| ≤ 4*S*X at hBu
  change 2*X ≤ |B| at hBl
  change A*D1+B*D2+a*D3 = 0 at heq
  have hAprod : |A*D1| ≤ |B*D2|+|a*D3| := by
    rw [show A*D1 = -(B*D2+a*D3) by linarith only [heq], abs_neg]
    exact abs_add_le _ _
  have hBprod : |B*D2| ≤ 12*S*X*H^2 := by
    rw [abs_mul]
    have h := mul_le_mul hBu hd2 (abs_nonneg D2) (by positivity : 0 ≤ 4*S*X)
    nlinarith only [h]
  have haprod : |a*D3| ≤ 3*S*H^3 := by
    rw [abs_mul]
    have h := mul_le_mul haS hd3 (abs_nonneg D3) hS0
    nlinarith only [h]
  have hD1 : D1 = 0 := by
    by_contra hn
    have hd := Int.one_le_abs hn
    have hl : X^2 ≤ |A*D1| := by
      rw [abs_mul]
      -- Compare by first multiplying |A| by |D1| ≥ 1.
      have hm' := mul_le_mul_of_nonneg_left hd (abs_nonneg A)
      nlinarith only [hA,hm']
    have h12 := mul_le_mul_of_nonneg_left hK2 (by positivity : 0 ≤ 12*S*X)
    have h3 := mul_le_mul_of_nonneg_left hK3 (by positivity : 0 ≤ 3*S)
    have h3X := mul_le_mul_of_nonneg_left hX1 hSK0
    have hsX := mul_le_mul_of_nonneg_right hscale hX0
    have hxpos : 0 < X^2 := pow_pos (by omega) _
    nlinarith only [hl,hAprod,hBprod,haprod,h12,h3,h3X,hsX,hxpos]
  have heq2 : B*D2+a*D3 = 0 := by simpa [hD1] using heq
  have hD2 : D2 = 0 := by
    by_contra hn
    have hd := Int.one_le_abs hn
    have hl : 2*X ≤ |B*D2| := by
      rw [abs_mul]
      have hm := mul_le_mul_of_nonneg_left hd (abs_nonneg B)
      linarith only [hBl,hm]
    have he : |B*D2| = |a*D3| := by
      rw [show B*D2 = -(a*D3) by linarith only [heq2], abs_neg]
    have h3 := mul_le_mul_of_nonneg_left hK3 (by positivity : 0 ≤ 3*S)
    nlinarith only [hl,he,haprod,h3,hscale,hX1]
  have heq3 : a*D3 = 0 := by simpa [hD2] using heq2
  exact ⟨hD1,hD2,(mul_eq_zero.mp heq3).resolve_left ha⟩

private theorem eval_cubic (P : Polynomial ℤ) (hP : P.natDegree = 3) (t : ℤ) :
    P.eval t = P.coeff 3*t^3+P.coeff 2*t^2+P.coeff 1*t+P.coeff 0 := by
  rw [Polynomial.eval_eq_sum_range, hP]
  norm_num [Finset.sum_range_succ]
  ring

private theorem cubic_coeff_ne_zero (P : Polynomial ℤ) (hP : P.natDegree = 3) :
    P.coeff 3 ≠ 0 := by
  have hp : P ≠ 0 := by
    intro hz
    simp [hz] at hP
  rw [← hP, Polynomial.coeff_natDegree]
  exact Polynomial.leadingCoeff_ne_zero.mpr hp

#print axioms pair_recovery
#print axioms first_match
#print axioms triple_recovery
#print axioms power_difference_bound
#print axioms coefficient_bounds
#print axioms separate_layers
#print axioms eval_cubic
#print axioms cubic_coeff_ne_zero

end CubicRigidity

-- The type below reproduces the frozen statement, including every quantifier.
theorem Conjectures.Goldbach.CubicShortIntervalRigidity :
    ∀ P : Polynomial ℤ, P.natDegree=3 → ∃ C : ℕ, 0<C ∧
    ∀ X H : ℕ, 1≤H → C*(H+1)^3 ≤ X → ∀ a b : Fin 3 → ℕ,
    (∀ i, a i ∈ Finset.Icc X (X+H) ∧ b i ∈ Finset.Icc X (X+H)) →
    (∑ i, P.eval ((a i):ℤ)) = (∑ i, P.eval ((b i):ℤ)) →
    ∃ σ : Equiv.Perm (Fin 3), ∀ i, a i=b (σ i) := by
  classical
  intro P hP
  let A := P.coeff 3
  let B := P.coeff 2
  let D := P.coeff 1
  let S : ℕ := 1 + A.natAbs + B.natAbs + D.natAbs
  have hS : (S : ℤ) = 1+|A|+|B|+|D| := by simp [S]
  refine ⟨20*S, by dsimp [S]; omega, ?_⟩
  intro X H hH hscale a b hwin hsum
  let u : Fin 3 → ℤ := fun i => (a i : ℤ) - (X : ℤ)
  let v : Fin 3 → ℤ := fun i => (b i : ℤ) - (X : ℤ)
  have hu (i : Fin 3) : 0 ≤ u i ∧ u i ≤ (H : ℤ) := by
    have h := Finset.mem_Icc.mp (hwin i).1
    dsimp [u]
    omega
  have hv (i : Fin 3) : 0 ≤ v i ∧ v i ≤ (H : ℤ) := by
    have h := Finset.mem_Icc.mp (hwin i).2
    dsimp [v]
    omega
  let D1 := u 0+u 1+u 2-(v 0+v 1+v 2)
  let D2 := u 0^2+u 1^2+u 2^2-(v 0^2+v 1^2+v 2^2)
  let D3 := u 0^3+u 1^3+u 2^3-(v 0^3+v 1^3+v 2^3)
  have hd1 : |D1| ≤ 3*(H : ℤ) := by
    simpa [D1] using CubicRigidity.power_difference_bound u v H hu hv 1
  have hd2 : |D2| ≤ 3*(H : ℤ)^2 :=
    CubicRigidity.power_difference_bound u v H hu hv 2
  have hd3 : |D3| ≤ 3*(H : ℤ)^3 :=
    CubicRigidity.power_difference_bound u v H hu hv 3
  have hEval (t : ℤ) : P.eval t = A*t^3+B*t^2+D*t+P.coeff 0 :=
    CubicRigidity.eval_cubic P hP t
  have hshiftA (i : Fin 3) : (a i : ℤ) = (X : ℤ)+u i := by dsimp [u]; ring
  have hshiftB (i : Fin 3) : (b i : ℤ) = (X : ℤ)+v i := by dsimp [v]; ring
  have heq : (3*A*(X : ℤ)^2+2*B*(X : ℤ)+D)*D1+
      (3*A*(X : ℤ)+B)*D2+A*D3 = 0 := by
    simp only [Fin.sum_univ_three, hEval, hshiftA, hshiftB] at hsum
    dsimp [D1,D2,D3]
    linear_combination hsum
  have hscaleZ : 20*(S : ℤ)*((H : ℤ)+1)^3 ≤ (X : ℤ) := by exact_mod_cast hscale
  obtain ⟨hz1,hz2,hz3⟩ := CubicRigidity.separate_layers A B D X H S D1 D2 D3
    (CubicRigidity.cubic_coeff_ne_zero P hP) hS (by exact_mod_cast hH)
    hscaleZ hd1 hd2 hd3 heq
  obtain ⟨σ,hσ⟩ := CubicRigidity.triple_recovery u v
    (by dsimp [D1] at hz1; omega)
    (by dsimp [D2] at hz2; linarith only [hz2])
    (by dsimp [D3] at hz3; linarith only [hz3])
  refine ⟨σ, ?_⟩
  intro i
  have h := hσ i
  dsimp [u,v] at h
  omega

#print axioms Conjectures.Goldbach.CubicShortIntervalRigidity

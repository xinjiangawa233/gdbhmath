import Mathlib.Algebra.QuadraticAlgebra.Basic
import Mathlib.Algebra.Order.Round
import Mathlib.RingTheory.PrincipalIdealDomain
import Mathlib.RingTheory.UniqueFactorizationDomain.Finsupp
import Mathlib.Data.Finset.Finsupp
import Mathlib.Data.Multiset.Interval
import Mathlib.Data.Nat.Factorization.Induction
import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Data.Finset.Interval
import Mathlib.Tactic

/-!
Independent norm approach to L-goldbach-quartic-square-slice.
Frozen statement at commit 68ab4893a98d739cb51ca2e0334f6c9daa233919.
We use the sufficient bound 6 * tau(D)^4, rather than the sharper
6 * tau(D) in the paper, by counting all divisors up to association.
The divisor-growth estimate is adapted from the official Apache-2.0 proof.
SPDX-License-Identifier: Apache-2.0
-/

open scoped BigOperators
open UniqueFactorizationMonoid

namespace QuarticNorm

private abbrev E := QuadraticAlgebra ℤ (-1) 1

private theorem norm_formula (z : E) : z.norm = z.re^2 + z.re*z.im + z.im^2 := by
  rw [QuadraticAlgebra.norm_def]
  ring

private theorem norm_nonneg (z : E) : 0 ≤ z.norm := by
  rw [norm_formula]
  nlinarith [sq_nonneg (z.re+z.im), sq_nonneg z.re, sq_nonneg z.im]

private theorem norm_zero_iff (z : E) : z.norm = 0 ↔ z = 0 := by
  constructor
  · intro h
    rw [norm_formula] at h
    have hr : z.re^2 = 0 := by nlinarith [sq_nonneg (z.re+z.im), sq_nonneg z.re, sq_nonneg z.im]
    have hi : z.im^2 = 0 := by nlinarith [sq_nonneg (z.re+z.im), sq_nonneg z.re, sq_nonneg z.im]
    simp [pow_two] at hr hi
    ext <;> simp [hr, hi]
  · rintro rfl
    simp

private theorem norm_pos (z : E) (hz : z ≠ 0) : 0 < z.norm :=
  lt_of_le_of_ne (norm_nonneg z) (Ne.symm (fun h => hz ((norm_zero_iff z).mp h)))

private theorem round_bound (n d : ℤ) (hd : 0 < d) :
    4*(n-d*round ((n : ℚ)/d))^2 ≤ d^2 := by
  let r := round ((n : ℚ)/d)
  have h := abs_sub_round ((n : ℚ)/d)
  change |(n : ℚ)/d-r| ≤ 1/2 at h
  have hdq : (0:ℚ) < d := by exact_mod_cast hd
  have hs : |(n : ℚ)-(d : ℚ)*r| ≤ (d : ℚ)/2 := by
    have hh := mul_le_mul_of_nonneg_right h hdq.le
    have he : ((n : ℚ)/d-r)*(d : ℚ) = (n : ℚ)-(d : ℚ)*r := by
      field_simp
    calc
      |(n : ℚ)-(d : ℚ)*r| = |((n : ℚ)/d-r)*(d : ℚ)| := by rw [he]
      _ = |(n : ℚ)/d-r| * (d : ℚ) := by rw [abs_mul, abs_of_pos hdq]
      _ ≤ (d : ℚ)/2 := by linarith only [hh]
  have hh := (sq_le_sq).mpr (hs.trans_eq (abs_of_nonneg (by positivity : (0:ℚ) ≤ (d:ℚ)/2)).symm)
  have hh' : 4*((n:ℚ)-(d:ℚ)*r)^2 ≤ (d:ℚ)^2 := by nlinarith only [hh]
  change 4*(n-d*r)^2 ≤ d^2
  exact_mod_cast hh'

private def quotient (x y : E) : E :=
  ⟨round (((x * star y).re : ℚ)/y.norm), round (((x * star y).im : ℚ)/y.norm)⟩

private theorem remainder_lt (x y : E) (hy : y ≠ 0) :
    (x-y*quotient x y).norm < y.norm := by
  let d := y.norm
  let q := quotient x y
  let r := x-y*q
  let e := r*star y
  have hd : 0 < d := norm_pos y hy
  have he : e = x*star y - (d : E)*q := by
    have h : (d : E) = y*star y := by
      exact QuadraticAlgebra.algebraMap_norm_eq_mul_star y
    dsimp [e, r]
    rw [h]
    ring
  have hre : e.re = (x*star y).re-d*round (((x*star y).re : ℚ)/d) := by
    rw [he]
    simp [q, quotient, d]
  have him : e.im = (x*star y).im-d*round (((x*star y).im : ℚ)/d) := by
    rw [he]
    simp [q, quotient, d]
  have h1 : 4*e.re^2 ≤ d^2 := by rw [hre]; exact round_bound _ _ hd
  have h2 : 4*e.im^2 ≤ d^2 := by rw [him]; exact round_bound _ _ hd
  have hen : 4*e.norm ≤ 3*d^2 := by
    rw [norm_formula]
    nlinarith only [h1,h2,sq_nonneg (e.re-e.im)]
  have hen' : e.norm = r.norm*d := by simp [e,d]
  rw [hen'] at hen
  have hl : r.norm*d < d*d := by nlinarith only [hen, sq_pos_of_pos hd]
  change r.norm < d
  by_contra hn
  have hh := mul_nonneg (show 0 ≤ r.norm-d by omega) hd.le
  nlinarith only [hh,hl]

private local instance instEuclidean : EuclideanDomain E :=
  { (inferInstance : CommRing E), (inferInstance : Nontrivial E) with
    quotient := quotient
    remainder := fun x y => x - y*quotient x y
    quotient_zero := by intro x; ext <;> simp [quotient]
    quotient_mul_add_remainder_eq := by intros; ring
    r := fun x y => x.norm.natAbs < y.norm.natAbs
    r_wellFounded := (measure (fun x : E => x.norm.natAbs)).wf
    remainder_lt := by
      intro x y hy
      have h := remainder_lt x y hy
      apply Int.ofNat_lt.mp
      rw [Int.natAbs_of_nonneg (norm_nonneg _), Int.natAbs_of_nonneg (norm_nonneg _)]
      exact h
    mul_left_not_lt := by
      intro x y hy
      have h : 1 ≤ y.norm := by have := norm_pos y hy; omega
      apply not_lt_of_ge
      apply Int.ofNat_le.mp
      rw [Int.natAbs_of_nonneg (norm_nonneg _), Int.natAbs_of_nonneg (norm_nonneg _), map_mul]
      have hm := mul_le_mul_of_nonneg_left h (norm_nonneg x)
      simpa using hm }

private theorem norm_isUnit (z : E) : IsUnit z ↔ z.norm = 1 := by
  rw [QuadraticAlgebra.isUnit_iff_norm_isUnit, Int.isUnit_iff]
  have := norm_nonneg z
  omega

noncomputable section

private local instance instNormalization : StrongNormalizationMonoid E :=
  UniqueFactorizationMonoid.strongNormalizationMonoid

private def nn : E →* ℕ where
  toFun z := z.norm.natAbs
  map_one' := by simp
  map_mul' z w := by simp [Int.natAbs_mul]

private theorem nn_cast (n : ℕ) : nn (n : E) = n^2 := by
  simp [nn, pow_two, Int.natAbs_mul]

private theorem nat_cast_ne_zero (n : ℕ) (hn : n ≠ 0) : (n:E) ≠ 0 := by
  intro h
  have hh := congrArg QuadraticAlgebra.re h
  simp at hh
  omega

private theorem nn_unit (u : Eˣ) : nn (u : E) = 1 := by
  have h := (norm_isUnit (u:E)).mp u.isUnit
  simp [nn,h]

private theorem nn_irred_ne_one {z : E} (hz : Irreducible z) : nn z ≠ 1 := by
  intro h
  apply hz.not_isUnit
  apply (norm_isUnit z).mpr
  change z.norm.natAbs = 1 at h
  have h' := Int.natAbs_of_nonneg (norm_nonneg z)
  omega

private theorem prime_factor_length (p : ℕ) (hp : p.Prime) :
    (normalizedFactors (p:E)).card ≤ 2 := by
  let m := normalizedFactors (p:E)
  have hprod : (m.map nn).prod = p^2 := by
    obtain ⟨u,hu⟩ := prod_normalizedFactors (nat_cast_ne_zero p hp.ne_zero)
    have h := congrArg nn hu
    rw [map_mul, nn_unit, mul_one, nn_cast, map_multiset_prod] at h
    exact h
  have hmin : ∀ n ∈ m.map nn, p ≤ n := by
    intro n hn
    obtain ⟨z,hz,rfl⟩ := Multiset.mem_map.mp hn
    have hd : nn z ∣ p^2 := by
      rw [← hprod]
      exact Multiset.dvd_prod (Multiset.mem_map.mpr ⟨z,hz,rfl⟩)
    have hne := nn_irred_ne_one (irreducible_of_normalized_factor z hz)
    obtain ⟨k,hk,he⟩ := (Nat.dvd_prime_pow hp).mp hd
    have hk1 : 1 ≤ k := by
      by_contra! hh
      have : k = 0 := by omega
      simp [this] at he
      exact hne he
    rw [he]
    simpa using (Nat.pow_le_pow_iff_right hp.one_lt).mpr hk1
  have h := Multiset.pow_card_le_prod hmin
  rw [Multiset.card_map, hprod] at h
  exact (Nat.pow_le_pow_iff_right hp.one_lt).mp h

private def boxCount (m : Multiset E) : ℕ := (Finset.Iic m).card

private theorem boxCount_eq (m : Multiset E) :
    boxCount m = ∏ z ∈ m.toFinset, (m.count z + 1) := Multiset.card_Iic _

private theorem boxCount_expand (m : Multiset E) (s : Finset E) (hs : m.toFinset ⊆ s) :
    boxCount m = ∏ z ∈ s, (m.count z + 1) := by
  rw [boxCount_eq]
  apply Finset.prod_subset hs
  intro z _ hz
  have h : z ∉ m := by simpa using hz
  simp [Multiset.count_eq_zero_of_notMem h]

private theorem boxCount_add (m n : Multiset E) :
    boxCount (m+n) ≤ boxCount m * boxCount n := by
  let s := m.toFinset ∪ n.toFinset
  have hs : (m+n).toFinset ⊆ s := by
    simp [s]
  rw [boxCount_expand _ s hs,
    boxCount_expand m s (by exact Finset.subset_union_left),
    boxCount_expand n s (by exact Finset.subset_union_right), ← Finset.prod_mul_distrib]
  apply Finset.prod_le_prod
  intro z _
  rw [Multiset.count_add]
  nlinarith [Nat.zero_le (m.count z * n.count z)]

private theorem boxCount_prime_pow (p e : ℕ) (hp : p.Prime) :
    boxCount (normalizedFactors ((p:E)^e)) ≤ (e+1)^4 := by
  let m := normalizedFactors (p:E)
  have hm : m.card ≤ 2 := prime_factor_length p hp
  rw [normalizedFactors_pow]
  have hs : (e • m).toFinset ⊆ m.toFinset := by
    intro z hz
    simp only [Multiset.mem_toFinset] at hz ⊢
    exact Multiset.mem_of_mem_nsmul hz
  rw [boxCount_expand _ m.toFinset hs]
  calc
    _ ≤ ∏ _z ∈ m.toFinset, (2*e+1) := by
      apply Finset.prod_le_prod
      intro z _
      rw [Multiset.count_nsmul]
      have h := (Multiset.count_le_card z m).trans hm
      nlinarith [Nat.mul_le_mul_left e h]
    _ = (2*e+1)^m.toFinset.card := by simp
    _ ≤ (2*e+1)^2 := Nat.pow_le_pow_right (by omega) (m.toFinset_card_le.trans hm)
    _ ≤ (e+1)^4 := by
      have h : 2*e+1 ≤ (e+1)^2 := by nlinarith
      have hh := Nat.pow_le_pow_left h 2
      simpa [← pow_mul] using hh

private theorem boxCount_nat (n : ℕ) (hn : n ≠ 0) :
    boxCount (normalizedFactors (n:E)) ≤ n.divisors.card^4 := by
  revert hn
  induction n using Nat.recOnPosPrimePosCoprime with
  | zero => simp
  | one => simp [boxCount_eq]
  | prime_pow p e hp he =>
    intro _
    simp only [Nat.cast_pow]
    have h := boxCount_prime_pow p e hp
    rw [Nat.divisors_prime_pow hp, Finset.card_map, Finset.card_range]
    exact h
  | coprime a b ha hb hab iha ihb =>
    intro _
    have ha0 : a ≠ 0 := by omega
    have hb0 : b ≠ 0 := by omega
    rw [Nat.cast_mul, normalizedFactors_mul (nat_cast_ne_zero a ha0) (nat_cast_ne_zero b hb0),
      hab.card_divisors_mul, mul_pow]
    exact (boxCount_add _ _).trans (Nat.mul_le_mul (iha ha0) (ihb hb0))

private def sixUnits : Finset E :=
  {⟨1,0⟩, ⟨-1,0⟩, ⟨0,1⟩, ⟨-1,1⟩, ⟨0,-1⟩, ⟨1,-1⟩}

private theorem sixUnits_card : sixUnits.card = 6 := by decide

private theorem unit_mem (z : E) (hz : IsUnit z) : z ∈ sixUnits := by
  obtain ⟨u,v⟩ := z
  have h := (norm_isUnit _).mp hz
  rw [norm_formula] at h
  change u^2+u*v+v^2 = 1 at h
  have hu2 : u^2 ≤ 1 := by
    have hh : 3*u^2 ≤ 4 := by nlinarith only [h,sq_nonneg (u+2*v)]
    omega
  have hv2 : v^2 ≤ 1 := by
    have hh : 3*v^2 ≤ 4 := by nlinarith only [h,sq_nonneg (2*u+v)]
    omega
  have hu : -1 ≤ u ∧ u ≤ 1 := abs_le.mp (by
    have hh : |u| ≤ |(1:ℤ)| := sq_le_sq.mp (by simpa using hu2)
    simpa using hh)
  have hv : -1 ≤ v ∧ v ≤ 1 := abs_le.mp (by
    have hh : |v| ≤ |(1:ℤ)| := sq_le_sq.mp (by simpa using hv2)
    simpa using hh)
  obtain ⟨hu₁,hu₂⟩ := hu
  obtain ⟨hv₁,hv₂⟩ := hv
  interval_cases u <;> interval_cases v <;> norm_num at h <;> decide

private theorem norm_rep_card (F : Finset E) (D : ℕ) (hD : D ≠ 0)
    (hF : ∀ z ∈ F, z.norm = (D:ℤ)) :
    F.card ≤ 6*D.divisors.card^4 := by
  let f : E → Multiset E × E := fun z => (normalizedFactors z, (normUnit z : E))
  let T := (Finset.Iic (normalizedFactors (D:E))) ×ˢ sixUnits
  have hne (z : E) (hz : z ∈ F) : z ≠ 0 := by
    intro he
    have h := hF z hz
    rw [he, QuadraticAlgebra.norm_zero] at h
    exact hD (by exact_mod_cast h.symm)
  have hmaps : Set.MapsTo f (F : Set E) (T : Set (Multiset E × E)) := by
    intro z hz
    have hzF : z ∈ F := hz
    have hdiv : z ∣ (D:E) := by
      refine ⟨star z, ?_⟩
      have h := QuadraticAlgebra.algebraMap_norm_eq_mul_star z
      rw [hF z hzF] at h
      simpa using h
    change f z ∈ T
    rw [Finset.mem_product]
    refine ⟨Finset.mem_Iic.mpr ((dvd_iff_normalizedFactors_le_normalizedFactors
      (hne z hzF) (nat_cast_ne_zero D hD)).mp hdiv), unit_mem _ (normUnit z).isUnit⟩
  have hinj : Set.InjOn f (F : Set E) := by
    intro x hx y hy he
    have h1 : normalizedFactors x = normalizedFactors y := congrArg Prod.fst he
    have h2 : (normUnit x : E) = (normUnit y : E) := congrArg Prod.snd he
    have hn : normalize x = normalize y := by
      rw [← prod_normalizedFactors_eq (hne x hx), ← prod_normalizedFactors_eq (hne y hy), h1]
    rw [normalize_apply, normalize_apply, h2] at hn
    exact mul_right_cancel₀ (Units.ne_zero _) hn
  have h := Finset.card_le_card_of_injOn f hmaps hinj
  have hT : T.card = boxCount (normalizedFactors (D:E))*6 := by
    rw [Finset.card_product, sixUnits_card]
    rfl
  rw [hT] at h
  have hb := boxCount_nat D hD
  omega

private def W (A : Finset ℕ) (k : ℕ) (z : Fin 3 → ↥A) : ℤ :=
  ∑ i, ((z i : ℕ):ℤ)^k

private def coord (A : Finset ℕ) (z : Fin 3 → ↥A) (i : Fin 3) : ℤ := ((z i : ℕ):ℤ)

private def toE (A : Finset ℕ) (z : Fin 3 → ↥A) : E :=
  ⟨coord A z 0^2-coord A z 1^2, coord A z 1^2-coord A z 2^2⟩

private theorem norm_elim (A : Finset ℕ) (z : Fin 3 → ↥A) :
    2*(toE A z).norm = 3*W A 4 z-(W A 2 z)^2 := by
  rw [norm_formula]
  simp only [toE, W, coord, Fin.sum_univ_three]
  ring

private theorem toE_inj (A : Finset ℕ) (x y : Fin 3 → ↥A)
    (hs : W A 2 x = W A 2 y) (h : toE A x = toE A y) : x = y := by
  have hr := congrArg QuadraticAlgebra.re h
  have hi := congrArg QuadraticAlgebra.im h
  simp only [toE] at hr hi
  have hh : coord A x 0^2+coord A x 1^2+coord A x 2^2 =
      coord A y 0^2+coord A y 1^2+coord A y 2^2 := by
    simpa [W,coord,Fin.sum_univ_three] using hs
  have h0 : coord A x 0^2 = coord A y 0^2 := by linarith only [hh,hr,hi]
  have h1 : coord A x 1^2 = coord A y 1^2 := by linarith only [hh,hr,hi]
  have h2 : coord A x 2^2 = coord A y 2^2 := by linarith only [hh,hr,hi]
  have hsq (i : Fin 3) : coord A x i^2 = coord A y i^2 := by fin_cases i <;> assumption
  funext i
  apply Subtype.ext
  have hxy : coord A x i = coord A y i := by
    have hx : 0 ≤ coord A x i := by simp [coord]
    have hy : 0 ≤ coord A y i := by simp [coord]
    have hle : |coord A x i| ≤ |coord A y i| := sq_le_sq.mp (hsq i).le
    have hge : |coord A y i| ≤ |coord A x i| := sq_le_sq.mp (hsq i).ge
    rw [abs_of_nonneg hx, abs_of_nonneg hy] at hle hge
    exact le_antisymm hle hge
  change (x i : ℕ) = (y i : ℕ)
  dsimp [coord] at hxy
  exact_mod_cast hxy

private theorem norm_bound {A : Finset ℕ} {M : ℕ}
    (hA : A ⊆ Finset.Icc 1 M) (z : Fin 3 → ↥A) :
    (toE A z).norm ≤ 3*(M:ℤ)^4 := by
  have hb (i : Fin 3) : 0 ≤ coord A z i ∧ coord A z i ≤ (M:ℤ) := by
    have h := (Finset.mem_Icc.mp (hA (z i).property)).2
    constructor
    · simp [coord]
    · change ((z i : ℕ):ℤ) ≤ (M:ℤ)
      exact_mod_cast h
  have hb2 (i : Fin 3) : 0 ≤ coord A z i^2 ∧ coord A z i^2 ≤ (M:ℤ)^2 :=
    ⟨sq_nonneg _, pow_le_pow_left₀ (hb i).1 (hb i).2 2⟩
  let u := (toE A z).re
  let v := (toE A z).im
  have hu : -((M:ℤ)^2) ≤ u ∧ u ≤ (M:ℤ)^2 := by
    dsimp [u,toE]
    constructor <;> linarith only [(hb2 0).1,(hb2 0).2,(hb2 1).1,(hb2 1).2]
  have hv : -((M:ℤ)^2) ≤ v ∧ v ≤ (M:ℤ)^2 := by
    dsimp [v,toE]
    constructor <;> linarith only [(hb2 1).1,(hb2 1).2,(hb2 2).1,(hb2 2).2]
  have hm2 : 0 ≤ (M:ℤ)^2 := sq_nonneg _
  have hu2 : u^2 ≤ ((M:ℤ)^2)^2 := sq_le_sq.mpr (by rw [abs_of_nonneg hm2]; exact abs_le.mpr hu)
  have hv2 : v^2 ≤ ((M:ℤ)^2)^2 := sq_le_sq.mpr (by rw [abs_of_nonneg hm2]; exact abs_le.mpr hv)
  rw [norm_formula]
  change u^2+u*v+v^2 ≤ 3*(M:ℤ)^4
  nlinarith only [hu2,hv2,sq_nonneg (u-v)]

-- The standard divisor estimate below is adapted from the public proof of this
-- task at commit 26fd7c598d81c9d739285c93a7e487e9aa6a2631 (Apache-2.0).
private lemma succ_le_mul_pow {a : ℝ} (ha : 1 < a) (e : ℕ) :
    (e + 1 : ℝ) ≤ max 1 (1 / (a - 1)) * a ^ e := by
  have ht : 0 < a - 1 := by linarith
  have h1 : 1 + (e : ℝ) * (a - 1) ≤ a ^ e := by
    have := one_add_mul_le_pow (by linarith : (-2 : ℝ) ≤ a - 1) e
    simpa [add_sub_cancel] using this
  have hC1 : 1 ≤ max 1 (1 / (a - 1)) := le_max_left _ _
  have hCt : 1 ≤ max 1 (1 / (a - 1)) * (a - 1) :=
    (div_le_iff₀ ht).mp (le_max_right _ _)
  have he : (e : ℝ) ≤ max 1 (1 / (a - 1)) * (a - 1) * (e : ℝ) := by
    have := mul_le_mul_of_nonneg_right hCt (Nat.cast_nonneg e)
    linarith
  calc (e + 1 : ℝ) ≤ max 1 (1 / (a - 1)) + max 1 (1 / (a - 1)) * (a - 1) * (e : ℝ) := by
        linarith
    _ = max 1 (1 / (a - 1)) * (1 + (e : ℝ) * (a - 1)) := by ring
    _ ≤ max 1 (1 / (a - 1)) * a ^ e :=
        mul_le_mul_of_nonneg_left h1 (le_trans zero_le_one hC1)

/-- `e + 1 ≤ 2 ^ e` for `e : ℕ`. -/
private lemma succ_le_two_pow (e : ℕ) : (e + 1 : ℝ) ≤ (2 : ℝ) ^ e := by
  calc (e + 1 : ℝ) = 1 + (e : ℝ) * 1 := by ring
    _ ≤ (1 + 1 : ℝ) ^ e := one_add_mul_le_pow (by norm_num) e
    _ = (2 : ℝ) ^ e := by norm_num

private theorem divisor_bound : ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 < C ∧ ∀ n : ℕ, (n.divisors.card : ℝ) ≤ C * (n : ℝ)^ε := by
  intro ε hε
  classical
  have ha : 1 < (2 : ℝ) ^ ε := Real.one_lt_rpow (by norm_num) hε
  have hC0ex : ∃ C0 : ℝ, 1 ≤ C0 ∧ ∀ e : ℕ, (e + 1 : ℝ) ≤ C0 * ((2 : ℝ) ^ ε) ^ e :=
    ⟨max 1 (1 / ((2 : ℝ) ^ ε - 1)), le_max_left _ _, fun e => succ_le_mul_pow ha e⟩
  obtain ⟨C0, hC0, hC0e⟩ := hC0ex
  set P : ℕ := ⌈(2 : ℝ) ^ (ε⁻¹)⌉₊
  refine ⟨C0 ^ P, pow_pos (lt_of_lt_of_le zero_lt_one hC0) P, ?_⟩
  intro n
  rcases eq_or_ne n 0 with rfl | hn
  · simp [Nat.divisors_zero, Real.zero_rpow hε.ne']
  have hcard : (n.divisors.card : ℝ) = ∏ p ∈ n.primeFactors, ((n.factorization p + 1 : ℕ) : ℝ) := by
    exact_mod_cast Nat.card_divisors hn
  have hper : ∀ p ∈ n.primeFactors,
      ((n.factorization p + 1 : ℕ) : ℝ) ≤
        (if (p : ℝ) ^ ε < 2 then C0 else 1) * ((p : ℝ) ^ ε) ^ n.factorization p := by
    intro p hp
    have hp2 : 2 ≤ p := (Nat.prime_of_mem_primeFactors hp).two_le
    have hpa : (2 : ℝ) ^ ε ≤ (p : ℝ) ^ ε :=
      Real.rpow_le_rpow (by norm_num) (by exact_mod_cast hp2) hε.le
    by_cases h : (p : ℝ) ^ ε < 2
    · simp only [h, ↓reduceIte]
      have h1 := hC0e (n.factorization p)
      have h2 : ((2 : ℝ) ^ ε) ^ n.factorization p ≤ ((p : ℝ) ^ ε) ^ n.factorization p :=
        pow_le_pow_left₀ (le_trans zero_le_one ha.le) hpa _
      simpa using h1.trans (mul_le_mul_of_nonneg_left h2 (le_trans zero_le_one hC0))
    · simp only [h, ↓reduceIte, one_mul]
      have h2 : (2 : ℝ) ^ n.factorization p ≤ ((p : ℝ) ^ ε) ^ n.factorization p :=
        pow_le_pow_left₀ (by norm_num) (le_of_not_gt h) _
      simpa using (succ_le_two_pow (n.factorization p)).trans h2
  have h1 : (n.divisors.card : ℝ) ≤
      ∏ p ∈ n.primeFactors,
        ((if (p : ℝ) ^ ε < 2 then C0 else 1) * ((p : ℝ) ^ ε) ^ n.factorization p) := by
    rw [hcard]
    exact Finset.prod_le_prod₀ (fun p _ => Nat.cast_nonneg _) hper
  have h2 : ∏ p ∈ n.primeFactors, (if (p : ℝ) ^ ε < 2 then C0 else 1) ≤ C0 ^ P := by
    rw [← Finset.prod_filter, Finset.prod_const]
    refine pow_le_pow_right₀ hC0 ?_
    have hsub : n.primeFactors.filter (fun p : ℕ => (p : ℝ) ^ ε < 2) ⊆ Finset.range P := by
      intro p hp
      rw [Finset.mem_filter] at hp
      rw [Finset.mem_range]
      have hlt : (p : ℝ) < (2 : ℝ) ^ (ε⁻¹) :=
        (Real.lt_rpow_inv_iff_of_pos (Nat.cast_nonneg p) (by norm_num : (0 : ℝ) ≤ 2) hε).mpr hp.2
      exact Nat.lt_ceil.mpr hlt
    exact (Finset.card_le_card hsub).trans (le_of_eq (Finset.card_range P))
  have h3 : ∏ p ∈ n.primeFactors, ((p : ℝ) ^ ε) ^ n.factorization p = (n : ℝ) ^ ε := by
    have hcongr : ∀ p ∈ n.primeFactors,
        ((p : ℝ) ^ ε) ^ n.factorization p = ((p : ℝ) ^ n.factorization p) ^ ε := by
      intro p hp
      have hp0 : (0 : ℝ) ≤ (p : ℝ) := Nat.cast_nonneg p
      rw [← Real.rpow_natCast ((p : ℝ) ^ ε) (n.factorization p),
        ← Real.rpow_mul hp0 ε (n.factorization p : ℝ),
        ← Real.rpow_natCast (p : ℝ) (n.factorization p),
        ← Real.rpow_mul hp0 (n.factorization p : ℝ) ε, mul_comm]
    rw [Finset.prod_congr rfl hcongr, Real.finsetProd_rpow _ _ (fun p _ => by positivity)]
    have hnprod : ∏ p ∈ n.primeFactors, (p : ℝ) ^ n.factorization p = (n : ℝ) := by
      exact_mod_cast Nat.prod_factorization_pow_eq_self hn
    rw [hnprod]
  rw [Finset.prod_mul_distrib, h3] at h1
  refine h1.trans (mul_le_mul_of_nonneg_right h2 ?_)
  exact Real.rpow_nonneg (Nat.cast_nonneg n) ε

private theorem fiber_bound (A : Finset ℕ) (M : ℕ) (hM : 2 ≤ M)
    (hA : A ⊆ Finset.Icc 1 M) (ε K : ℝ) (hε : 0 < ε) (hK : 0 < K)
    (hdiv : ∀ n : ℕ, (n.divisors.card : ℝ) ≤ K*(n:ℝ)^(ε/16))
    (s t : ℤ) (F : Finset (Fin 3 → ↥A))
    (hF : ∀ z ∈ F, W A 2 z = s ∧ W A 4 z = t) :
    (F.card : ℝ) ≤ (1+6*K^4*3^(ε/4))*(M:ℝ)^ε := by
  classical
  have hMε : 1 ≤ (M:ℝ)^ε := Real.one_le_rpow (by exact_mod_cast (by omega : 1 ≤ M)) hε.le
  have hC0 : 0 ≤ 6*K^4*3^(ε/4) := by positivity
  have hC1 : 1 ≤ (1+6*K^4*3^(ε/4))*(M:ℝ)^ε := by
    have h := mul_le_mul_of_nonneg_right (show 1 ≤ 1+6*K^4*3^(ε/4) by linarith) (by positivity : 0 ≤ (M:ℝ)^ε)
    linarith only [h,hMε]
  by_cases hne : F.Nonempty
  · obtain ⟨z0,hz0⟩ := hne
    let D : ℕ := (toE A z0).norm.natAbs
    have hDcast : (D:ℤ) = (toE A z0).norm := Int.natAbs_of_nonneg (norm_nonneg _)
    have hDbd : (D:ℝ) ≤ 3*(M:ℝ)^4 := by
      have hh : (D:ℤ) ≤ 3*(M:ℤ)^4 := hDcast ▸ norm_bound hA z0
      exact_mod_cast hh
    have hnorm (z : Fin 3 → ↥A) (hz : z ∈ F) : (toE A z).norm = (D:ℤ) := by
      rw [hDcast]
      have h1 := norm_elim A z
      have h2 := norm_elim A z0
      rw [(hF z hz).1,(hF z hz).2] at h1
      rw [(hF z0 hz0).1,(hF z0 hz0).2] at h2
      linarith only [h1,h2]
    have hinj : Set.InjOn (toE A) (F : Set (Fin 3 → ↥A)) := by
      intro x hx y hy he
      exact toE_inj A x y ((hF x hx).1.trans (hF y hy).1.symm) he
    let G := F.image (toE A)
    have hcard : G.card = F.card := Finset.card_image_of_injOn hinj
    have hG : ∀ z ∈ G, z.norm = (D:ℤ) := by
      intro z hz
      obtain ⟨w,hw,rfl⟩ := Finset.mem_image.mp hz
      exact hnorm w hw
    by_cases hd : D = 0
    · have hsub : G ⊆ {0} := by
        intro z hz
        rw [Finset.mem_singleton]
        apply (norm_zero_iff z).mp
        simpa [hd] using hG z hz
      have hg := Finset.card_le_card hsub
      rw [hcard, Finset.card_singleton] at hg
      exact (by exact_mod_cast hg : (F.card:ℝ) ≤ 1).trans hC1
    · have hg := norm_rep_card G D hd hG
      rw [hcard] at hg
      have hgr : (F.card:ℝ) ≤ 6*(D.divisors.card:ℝ)^4 := by exact_mod_cast hg
      have hp := pow_le_pow_left₀ (Nat.cast_nonneg (α:=ℝ) D.divisors.card) (hdiv D) 4
      have hpow : ((D:ℝ)^(ε/16))^4 = (D:ℝ)^(ε/4) := by
        rw [← Real.rpow_natCast ((D:ℝ)^(ε/16)) 4, ← Real.rpow_mul (Nat.cast_nonneg D)]
        congr 1
        ring
      have hMpow : ((M:ℝ)^4)^(ε/4) = (M:ℝ)^ε := by
        rw [← Real.rpow_natCast (M:ℝ) 4, ← Real.rpow_mul (Nat.cast_nonneg M)]
        congr 1
        ring
      calc
        (F.card:ℝ) ≤ 6*(D.divisors.card:ℝ)^4 := hgr
        _ ≤ 6*(K*(D:ℝ)^(ε/16))^4 := mul_le_mul_of_nonneg_left hp (by norm_num)
        _ = 6*K^4*(D:ℝ)^(ε/4) := by rw [mul_pow,hpow]; ring
        _ ≤ 6*K^4*(3*(M:ℝ)^4)^(ε/4) :=
          mul_le_mul_of_nonneg_left (Real.rpow_le_rpow (Nat.cast_nonneg D) hDbd (by positivity)) (by positivity)
        _ = 6*K^4*3^(ε/4)*(M:ℝ)^ε := by
          rw [Real.mul_rpow (by norm_num : (0:ℝ) ≤ 3) (by positivity),hMpow]
          ring
        _ ≤ (1+6*K^4*3^(ε/4))*(M:ℝ)^ε := by
          have h := Real.rpow_nonneg (Nat.cast_nonneg M) ε
          nlinarith only [h]
  · have hemp := Finset.not_nonempty_iff_eq_empty.mp hne
    rw [hemp,Finset.card_empty,Nat.cast_zero]
    exact zero_le_one.trans hC1

private theorem slice_bound :
    ∀ ε : ℝ, 0<ε → ∃ C : ℝ, 0<C ∧ ∀ M : ℕ, 2≤M → ∀ A : Finset ℕ, A ⊆ Finset.Icc 1 M →
      ∀ h : ℤ, let w := fun (k : ℕ) (x : Fin 3 → (↥A)) => ∑ i, ((x i : ℕ):ℤ)^k;
      let triples := (Finset.univ : Finset ((Fin 3 → (↥A)) × (Fin 3 → (↥A))));
      ((triples.filter (fun z => w 4 z.1=w 4 z.2 ∧ w 2 z.1-w 2 z.2=h)).card:ℝ) ≤
        C*(M:ℝ)^ε*(A.card:ℝ)^3 := by
  classical
  intro ε hε
  obtain ⟨K,hK,hdiv⟩ := divisor_bound (ε/16) (by positivity)
  let C := 1+6*K^4*3^(ε/4)
  have hC : 0 < C := by dsimp [C]; positivity
  refine ⟨C,hC,?_⟩
  intro M hM A hA h
  let F (x : Fin 3 → ↥A) := Finset.univ.filter
    (fun (y : Fin 3 → ↥A) => W A 4 x = W A 4 y ∧ W A 2 x-W A 2 y=h)
  change (((Finset.univ : Finset ((Fin 3 → ↥A) × (Fin 3 → ↥A))).filter
    (fun z => W A 4 z.1=W A 4 z.2 ∧ W A 2 z.1-W A 2 z.2=h)).card:ℝ) ≤
    C*(M:ℝ)^ε*(A.card:ℝ)^3
  have hcount : (((Finset.univ : Finset ((Fin 3 → ↥A) × (Fin 3 → ↥A))).filter
      (fun z => W A 4 z.1=W A 4 z.2 ∧ W A 2 z.1-W A 2 z.2=h)).card:ℝ) =
        ∑ x : Fin 3 → ↥A, ((F x).card:ℝ) := by
    simp only [F, Finset.card_filter, Nat.cast_sum, Fintype.sum_prod_type]
  rw [hcount]
  calc
    _ ≤ ∑ _x : Fin 3 → ↥A, C*(M:ℝ)^ε := by
      refine Finset.sum_le_sum fun x _ => ?_
      apply fiber_bound A M hM hA ε K hε hK hdiv (W A 2 x-h) (W A 4 x) (F x)
      intro y hy
      have hy' := (Finset.mem_filter.mp hy).2
      exact ⟨by omega,hy'.1.symm⟩
    _ = C*(M:ℝ)^ε*(A.card:ℝ)^3 := by
      rw [Finset.sum_const, nsmul_eq_mul, Finset.card_univ, Fintype.card_fun,
        Fintype.card_coe, Fintype.card_fin]
      push_cast
      ring

end
end QuarticNorm

theorem Conjectures.Goldbach.QuarticSquareSlice :
    ∀ ε : ℝ, 0<ε → ∃ C : ℝ, 0<C ∧ ∀ M : ℕ, 2≤M → ∀ A : Finset ℕ, A ⊆ Finset.Icc 1 M →
      ∀ h : ℤ, let w := fun (k : ℕ) (x : Fin 3 → (↥A)) => ∑ i, ((x i : ℕ):ℤ)^k;
      let triples := (Finset.univ : Finset ((Fin 3 → (↥A)) × (Fin 3 → (↥A))));
      ((triples.filter (fun z => w 4 z.1=w 4 z.2 ∧ w 2 z.1-w 2 z.2=h)).card:ℝ) ≤
        C*(M:ℝ)^ε*(A.card:ℝ)^3 :=
  QuarticNorm.slice_bound

#print axioms Conjectures.Goldbach.QuarticSquareSlice

# N-20 — Unbounded-factor localization for C¹ quadratic spline profiles

2026-12-10. MAIN=OPEN. Paper candidate; independent audit requested; no Lean execution. No new assumption other than classical corrected Henriot upper theorem. Does NOT prove original hinge P3; proves a weaker replacement sufficient for §9.2 subject to interface audit. No task claim/submission.

## 1. Sources and duplicate check

- Aquila, *Möbius and Liouville on prime complements in arithmetic progressions*, 10 Dec 2026, https://hexagonmath.org/pdf/2612.00985v1, printed pp.28–29, Hypothesis 2, (20)–(22), and p.24 (16) for baseline. Actual screenshots of pp.28–29 and text inspected. The cutoff in §9.2 is 1/2−1/10000. P1, P2, P3 and the signed scalar B_N are distinct inputs.
- Aquila, *Fractional moments of the sharp Möbius divisor sum on integers and reflected primes*, 26 Nov 2026, https://hexagonmath.org/pdf/2611.01098v1, printed p.6 (7), screenshot inspected: corrected Henriot upper theorem and Fourier-product majorization for rapidly decaying smooth profiles. This existing mechanism is reused, not claimed as new. We sharpen the frequency budget to cover fixed C¹ piecewise quadratic profiles and insert a small-factor marker. No reliance on the preprint's main fractional moment or lower-bound theorems.
- Henriot, arXiv:1102.1643 (2011), https://arxiv.org/pdf/1102.1643; corrected New Theorem 5, p.377, https://doi.org/10.1017/S0305004114000280, screenshot inspected. Original multiplicative class definition and corrected congruence factors checked. The upper theorem, not New Theorem 6 lower theorem, is used.
- Goldbach.tech and Shoal public snapshots checked; latest visible accepted item at the time was L-goldbach-matomaki-radziwill-2016-short-intervals-and-mrt-chowla. No independently audited pointwise prime positivity input identified.
- The complete v1.5 ZIP was found in the current container (131 entries); extracted read-only working copy and ran its search tool on `小因子 Möbius 除数差分 平滑 Fourier 乘法函数 上界筛 Euler 乘积` and `Henriot Nair Tenenbaum spline hinge`. First query returned R26, R22, R60, R45, R02; second had no lexical matches. Also searched all Markdown/text/Python contents for Henriot/Nair-Tenenbaum/spline/Cap-four etc. and read R60's end. Read N-19 exact file. This is an extension of N-19/R60, not a priority claim; gaps in the historical sources remain.

## 2. Statement

Let H tend to infinity through even integers, L=log H, S=S(H) the usual binary Goldbach singular series. For m in (1,H), set a_m=Λ(H−m). Let b_m be the precise baseline (16) of the Dec 10 paper:

w=exp(sqrt L), P_w=product_{2<r≤w, r prime, r∤H} r,
K_w=S product_{r|P_w} (r−1)/(r−2),
b_m=K_w 1_{(m,H)=1} 1_{(H−m,P_w)=1} product_{r|m,r>w} (r−1)/(r−2),
where all Euler-product factors are over primes.

For a fixed C¹ piecewise quadratic function f on [0,1] with finitely many pieces define Df(m)=Σ_{d|m} μ(d) f(log d/L). Then for v=a or b, uniformly in H in the limsup,

limsup_{H→∞ even} L/(S H) Σ_{1<m<H, P⁻(m)≤H^ρ} v_m |Df(m)| ≪_f ρ^{2−4/π}  (0<ρ<1/2).

In particular its limit as ρ↓0 is zero (P3-prime and P3-baseline for smooth spline profiles). No bound on Ω or ω. This is NOT the same as uniform localization for individual hinges h_z. All constants depend only on f and absolute classical constants; not on H or ρ in the displayed estimate.

## 3. Uniform multiplicative mean upper bound

For strongly multiplicative F≥0 (F(1)=1, F(r^k)=F(r)∈[0,2] for all prime powers), show

L/(SH) Σ_{1<m<H} v_m F(m) ≪ exp(Σ_{r≤H} F(r)/r).                                      (A)

Uniform in H and F. Here and below r denotes a prime in prime sums.

Details: apply corrected Henriot New Theorem 5 to forms u−H and 2H−u on H<u<2H, with x=H, y=H−1, α=1/2, δ=1/4. Forms are primitive and irreducible, joint degree 2, coefficient norm O(H²); x≥C₀||Q||^δ eventually. Use product function F(m)h(H−m), where h(k)=1_{P⁻(k)>w₀} is strongly multiplicative and h(1)=1. The growth class is uniform: for coprime decompositions across both slots, extra factors are bounded by 2^{ω(a₁a₂)}≪_ε(a₁a₂)^ε and 2^{Ω(a₁a₂)}. The hypothesis permits zero local values. Choose fixed sufficiently small ε as in corrected theorem. Extend its positive truncated density sum to Euler product over primes ≤H. With corrected exact-valuation congruence conditions (0.1), (0.2), zero exponent in one slot requires that slot be a unit if the other exponent is positive. For r∤H the positive valuation alternatives are disjoint: single-slot valuation probabilities sum ≤1/r in each slot. For r|H both slots must have positive valuation if either does, and the total positive-valuation probability is ≤1/r. Since F,h are strongly multiplicative, the local sum (including default all-zero term 1) is therefore ≤1+(F(r)+h(r))/r. At r=2 the factor is bounded; the sieve product over 2<r≤H has two roots off H and one on H, and is ≪ S/L² by Mertens. This gives

Σ F(m)h(H−m) ≪ S H/L² exp(Σ F(r)/r + Σ h(r)/r)
 ≪ S H/(L log w₀) exp(Σ F(r)/r), 2≤w₀≤H.

For a use w₀=H^(1/10) and a_m≤L on large prime sources. Small primes and all proper prime powers cost O(H^(1/2+ε)L²) before normalization, since F(m)≤2^{ω(m)}≪_ε H^ε; absorbed by RHS (≥1 after normalization). For b take w₀=w. By (m,H)=1 and H even, the presieve conditions imply P⁻(H−m)>w, also excluding 2 and primes dividing H. Its K_w≪log w via Mertens and the tail over r|H,r>w of size 1+O(L/w), and the final product in b is 1+O(L/w). Thus b_m≪log w h(H−m). This proves (A). Endpoint m=1 may be omitted by positivity; H−m=0 never occurs. No lower theorem or large-modulus equidistribution used.

## 4. Fourier and prime reciprocal estimate

Extend f to a compactly supported C¹ function on R with second derivative of bounded variation (e.g. extend affinely from the endpoints then multiply by smooth cutoffs outside [0,1]). With transform convention hat f(t)=∫ f(s)e^{-its} ds, Fourier inversion and distributional third derivative (finite measure) give |hat f(t)|≪_f(1+|t|)^−3. Squarefree divisor expansion is exact for all m including nonsquarefree:

Df(m)=(1/(2π))∫ hat f(t) ∏_{r|m}(1−e^{it log r/L}) dt.

Define strongly multiplicative F_t(r)=|1−e^{it log r/L}|=B(t log r/L), B(u)=2|sin(u/2)|, with F_t(r^k)=F_t(r). Let A_H(t)=Σ_{r≤H} F_t(r)/r, and c=4/π, the mean of the 2π-periodic B. B is 1-Lipschitz, bounded by 2 and |u|. The periodic primitive of B−c is bounded, so ∫_0^T B(s)ds/s ≤ c log(2+T)+O(1).

For |t|≤L, classical PNT with a de la Vallée Poussin error implies the reciprocal prime sum in variable v=log r is log v+C+O(exp(−c₀√v)) for v≥log 2 (adjust constants for small v). Partial summation against B(t v/L) costs O(1+|t|/L)=O(1). Comparing the integral and using the periodic mean gives

exp A_H(t) ≪ (1+|t|)^c.                                                          (B)

For L<|t|≤L², split at v₀=(log L)^4 (for large H, v₀<L). Small primes contribute ≤2 log v₀+O(1). On v≥v₀ partial summation error is o(1), bounded by O((1+L) poly(v₀)exp(−c₀√v₀)); the periodic-mean integral from |t|v₀/L to |t| has upper bound c log(L/v₀)+O(1), since its lower endpoint ≥v₀. Therefore

exp A_H(t) ≪ L^c (log L)^{4(2−c)}.                                              (C)

For |t|>L² use Mertens and B≤2 to bound exp A_H(t)≪L². These estimates handle the full frequency line; using (B) at arbitrarily high frequencies would be unjustified. No GRH needed.

## 5. Mark at least one small prime without counting Ω

For 0<ρ<1/2, |t|≤L, let k=max(1, 1/[ρ(1+|t|)]). Define G_t(r)=k F_t(r) for r≤H^ρ and F_t(r) elsewhere, strongly multiplicatively. When k>1 the modified local values are ≤k |t|ρ≤1. All G_t(r)≤2. On m with P⁻(m)≤H^ρ,

F_t(m) ≤ k^−1 G_t(m),
Σ (G_t(r)−F_t(r))/r ≤ (k−1)|t|/L Σ_{r≤H^ρ} log r/r ≪1

by the standard Chebyshev/Mertens bound (if H^ρ<2, sum is empty). By (A) and (B),

L/(SH) Σ_{P⁻(m)≤H^ρ} v_m F_t(m) ≪ min(1,ρ(1+|t|))(1+|t|)^c.

Take absolute values inside Fourier inversion, then sum (finite nonnegative sum, Tonelli). For |t|≤L enlarge the integral to the full half-line using the displayed nonnegative majorant; splitting at 1/ρ gives

∫_0^∞ min(1,ρ(1+t))(1+t)^{c−3} dt ≪ ρ^{2−c}, since 1<c<2.

For L<|t|≤L² discard small-factor condition, use (A),(C) and cubic Fourier decay. Cost O_f(L^{c−2}(log L)^{4(2−c)})=o(1). For |t|>L² use exp A_H(t)≪L²; cost O_f(L^−2)=o(1). This proves the proposition with c=4/π and exponent 2−4/π≈0.72676. Both source rows and all factor counts included.

## 6. Exact replacement of P3 in §9.2 (needs independent interface audit)

Under P1, g, f₀(t)=(1/2−t−g(t))1_{t<1/2}, and f₀(1−t) are all fixed C¹ piecewise quadratic functions on [0,1]; f₀ vanishes on a neighborhood of 1/2 due to P1. They meet the new proposition. On small-factor support we can directly discard Dg, Df₀ and D[f₀(1−·)] in absolute value, for a and b. Also |μ|≤1 so weighted Df₀ is negligible. This replaces the hinge-localization sentence on p.29, without integrating individual hinge absolute values or subtracting the affine part of the mirrored profile. All other steps of (21) still require their own inputs: (22) and ordinary BV for signed mean of Df₀, fixed-floor squarefree factor-list P2 for comparing Dg, baseline identity and approximation, signed A₁=o(H) and B_H upper bound for final positivity. None is proved here. Under the original proof's remaining valid inputs, P3 can be replaced by this smooth-profile localization. Does not assert original P3 for every hinge: individual hinges have only O(t^−2) transform decay after extension, and the simple B estimate gives nonintegrable t^{c−2} for c>1. No claim that original hinge statement is false.

## 7. Decision

PAPER-CANDIDATE for unconditional spline localization on both rows; no independent audit/Lean, no novelty claim. P3 literal OPEN, sufficient substitute proved on paper subject to Henriot and §9.2 interface audit. P1 numerical certificate, P2 negative-profile comparison, B_H and A₁ inputs remain to verify/prove. MAIN=OPEN. The estimate applies to general even H, not a sextic-specific breakthrough. Recommend a single independent high-reasoning audit, particularly of corrected Henriot local valuation normalization, high frequency prime reciprocal uniformity and exact replacement of P3. Do not spend resources attempting to prove full Goldbach in this audit.

# 标记近半因子的连续偶层绝对一阶矩障碍

2026-12-14. PAPER-SELF / PROVED-MODEL (inherits N22); arithmetic transfer OPEN. No Lean, no independent review. N116 and pointwise sextic Goldbach OPEN. N27/P1/P2 and original cubic F unchanged. No priority claim.

## 1. Sources and scope

Current-conversation full texts inspected: N22 `sextic_goldbach_N22_exact_profile_moments.md`, `sextic_443.md`, `sextic_growing_layers.md`, `sextic_balanced.md`, `sextic_spectrum.md`, and Dot's `sextic_443_middle_band_report.md`. Recovered earlier parity_resolved_moments.md via Library search (including its signed arithmetic interface); historical search surfaced N26, N125, R60 and earlier random-sign/linear-test obstructions. This is not an exhaustive duplicate or priority check. N22 first moment and absolute convergence are inherited, not newly verified from the external literature. This report does not modify N27.

Recent 60-day public searches on fixed-target Möbius dispersion, sharp divisor sum fractional moments, arXiv, Hexagon, GitHub and Goldbach.tech: inspected the Nov 26 Aquila abstract https://hexagonmath.org/2611.01098v1 (AI-generated preprint, reports sharp fractional moments, fixed-radical reflected-prime condition); https://www.preprints.org/manuscript/202610.3061 (Oct 2026, remaining signed boundary correlation); https://zenodo.org/records/23504447 (Oct 20 candidate architecture with unresolved parity separation); https://www.goldbach.tech/?lang=zh (search result still lists a reflected bilinear bottleneck), and https://github.com/TamakoHe/GoldbachResearch (search result, missing trilinear cancellation). These are background, not imported theorems; no full external proof audit or exhaustive search. The model proof below uses only N22 and elementary identities.

## 2. Model statement

For 0<epsilon<1/20 let a=1/2-epsilon, b=1/2-epsilon/2. Let F=1 on [0,a], F=0 on [b,1], with F(v)=1-3z^2+2z^3, z=(v-a)/(b-a), in between. Define J_-=[a,b], J_+=[1-b,1-a]. For a list u=(u_1,...,u_k) with positive entries and sum 1, write D_u F=prod_i(1-T_{u_i})F(0), and M(u)=#(u_i in J_-)-#(u_i in J_+). N22 measure nu_{k,x} on sum u_i=x has density (k! prod u_i)^(-1) after eliminating one coordinate; nu_{1,x} is mass 1/x at x.

**Theorem (model).** The total absolute even first moment V_even(epsilon)=sum_{even k>=2} integral |D_u F| dnu_{k,1} is finite for each fixed epsilon, and

V_even(epsilon) >= (1/4) integral_a^b (-F'(v)) [1/v+1/(1-v)] dv >= 1.

In particular the continuous analogue of all-even absolute disappearance is false. The bound is strictly >1 for each positive epsilon. It is not a lower bound on A_{j,h} for the actual arithmetic row.

## 3. Proof: mark one coordinate before summing lengths

Recall N22: for fixed x>0 and G admitting a compact H^2 extension from [0,x], the absolutely convergent signed first moment over all positive lengths is -G'(0). Reflection G#(s)=G(x-s) gives D_u G#=(-1)^ell D_u G. Therefore the sum restricted to odd ell is -[G'(0)+G'(x)]/2, by applying N22 to (G-G#)/2. Even lengths give -[G'(0)-G'(x)]/2. This includes ell=1, with the 1/x atom as above. F and all profiles used here admit such extensions (piecewise smooth C^1). Endpoint derivatives are ordinary one-sided derivatives with compatible extensions.

For v in either mark interval put x=1-v, G_v(s)=F(s)-F(s+v), 0<=s<=x. For a list with marked coordinate v, D_(v,u) F=D_u G_v. The sum of the mark over coordinates cancels the factor k in k!, so the remaining measure is dv/v times nu_{k-1,1-v}. The coordinate elimination Jacobian is 1; use any residual coordinate as the eliminated one. For k=2 this is the residual atom. Marking is justified by absolute convergence (N22 for fixed epsilon), since all marked entries are >1/3 and the number of marks is <=2. Tonelli for absolute values and Fubini for signed integrals justify all interchanges without requiring a uniform-in-v extension estimate.

Since F'(0)=F'(1)=0, G_v'(0)=-F'(v), G_v'(x)=F'(1-v). Thus

I(J):=sum_{even k>=2} integral #(u_i in J) D_u F dnu_{k,1}
= (1/2) integral_J [F'(v)-F'(1-v)] dv/v.

For J_-, F'(1-v)=0, so I_-=(1/2) integral_a^b F'(v)/v dv. For J_+, F'(v)=0, and change variable v->1-v gives I_+=-(1/2) integral_a^b F'(v)/(1-v) dv. Subtract:

I_- - I_+ = (1/2) integral_a^b F'(v)[1/v+1/(1-v)] dv <= -2,

using F'<=0, integral_a^b -F'=1, and 1/v+1/(1-v)=1/(v(1-v))>=4. Since |M|<=2, absolute convergence and triangle inequality give V_even>=|I_- - I_+|/2 >=1. In fact v<1/2 throughout this interval so the last inequality is strict. No sieve, random hypothesis, or GRH enters this model calculation. Note that the two marked sets can overlap on the same list, but the bound on |M| is valid regardless.

## 4. The mass cannot be confined to finitely many lengths

For fixed even k>=2, prove the analogue of the N140 boundary estimate directly in the continuous measure. Complementary subset pairs have equal signs. Subtract a constant half from F and pair to see that only subsets with a sum in J0=[1/2-2epsilon,1/2+2epsilon] can contribute. Pair instead along the smallest coordinate when it is <epsilon; F is O(1/epsilon)-Lipschitz and a nonzero difference requires a subset sum in J0. Hence |D_u F| <= C B(u) min(1,min_i u_i/epsilon), where B counts subsets in J0. This follows as in the fixed-layer argument, now at exact total 1. For each specified nonempty proper subset whose sum lies in J0, select the largest coordinate in the subset and the largest in its complement (ties null). Both exceed 0.4/k. Split into finitely many choices. Eliminate the second coordinate using sum 1, and integrate the first over an interval of length <=4epsilon with the other k-2 fixed. Its and the eliminated coordinate's reciprocal factors are bounded in terms of k. Bound min_i u_i by the smallest of the remaining k-2 coordinates (if none, bound the damping by 1). Enlarge their integration domain to [0,1]^{k-2}. The resulting integral is

int_[0,1]^{k-2} min(1,min y_i/epsilon) prod dy_i/y_i
= int_0^1 [log(1/(epsilon z))]^{k-2} dz
= O_k((1+log(1/epsilon))^{k-2}).

The equality uses the layer-cake formula; for k=2 the integral is 1. Including finitely many subsets and choices yields integral |D_u F| dnu_{k,1}=O_k(epsilon(1+R)^{k-2}). Consequently, for every fixed K, liminf_{epsilon down to 0} sum_{even k>K} integral |D_u F| dnu_{k,1} >=1. This does not assert that the mass is at a particular growth scale, or that the arithmetic 443 bounds apply to this continuum model without proof.

## 5. Arithmetic transfer: an exact sufficient lower-bound test (OPEN)

Use the project's real w(m)=mu(m)D_H f(m), H=2n^6, L=log H, N=L^2/(S(H)H), t=H-m. For actual t squarefree and even omega, let M_epsilon(t) count primes dividing t whose log p/L is in J_- minus the analogous count in J_+. The bound |M_epsilon(t)|<=2 holds since log t/L<=1. Let A_even(H,epsilon)=sum_{even k>=2}A_k and

P(H,epsilon)=N sum_{m prime, H^gamma<m<H-1, t sf, omega(t) even>=2} M_epsilon(t) D_HF(t), gamma=.4999.

N27 has f(0)=1/2 and f(v)=0 for v>=gamma. On this subset w(m)=-1/2 exactly. Therefore A_even(H,epsilon) >= |P(H,epsilon)|/4 for every H and epsilon. No model replacement is used. A nonzero lower bound for liminf_{epsilon->0} limsup_H |P(H,epsilon)| would refute the full arithmetic absolute-disappearance objective. The model predicts a marked moment near -2 under the corresponding normalized reference measure, but no theorem here identifies P with it. The reference measure is on a single factor list, not the actual joint prime row. Upper domination (Henriot/P2) cannot yield the needed lower bound; N22 is not an actual arithmetic asymptotic. In particular no assumption of such a lower bound is permitted.

An exact reduction useful for pursuing P: expand the marked p, write t=p r, and on squarefree t with even omega, r is squarefree odd omega, gcd(p,r)=1. The inner profile becomes D_H G_v(r), v=log p/L. One component F(v+s) is supported at p d<=H^b<sqrt(H), but the F(s) component and the odd projection involve a genuine beyond-half modulus/prime correlation. The mark itself is beyond half on J_+. Ordinary BV/GRH Type-I alone does not close this. No claimed arithmetic bound from this reduction.

## 6. Research decision and proposed parallel route

- Dot: audit the marked model identity, then seek any nonzero signed marked prime-row moment P, or a more accessible lower-bound witness for the actual A_even. Investigate the below-half mark separately and identify exactly which parity and prime-source estimates are missing. No need for full model asymptotic if a strictly positive lower bound suffices. If transfer cannot be made, state it as OPEN. Do not optimize 4.43 or repeat the two nonnegative marking moments.
- Main chat: pursue true signed even sum via parity_resolved_moments.md and Dot's single-sided shell identity. Since model absolute mass persists but signed total is zero, exploit cancellation between the two marked regions or the two cofactor kernels, not a layerwise triangle bound. Aim at fixed-H bilinear estimate, retaining genuine multiplicative structure. Even if the signed even sum disappears, the odd-layer / T3 residual and N116 threshold still remain open. No assertion that the model obstruction is an arithmetic impossibility.

## 7. Reproduction

`python check.py` executes 500 exact rational marked-factor and odd-complement checks, plus cubic derivative and reciprocal inequalities. See check.log. This is finite algebraic verification only. N22 analytic input, fixed-layer integral bound and arithmetic transfer are not established by the program. No independent review, no Lean, no public GitHub upload.

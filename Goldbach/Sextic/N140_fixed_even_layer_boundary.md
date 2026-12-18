# N140 — Fixed even layers: absolute critical-divisor boundary bound

PAPER-SELF, 2026-12-14. MAIN and N116 OPEN. Uses the corrected Henriot upper theorem and the Fourier estimates of N20, in the same form as the previously reviewed Balanced §4. The new boundary estimate does not require GRH; its application to Balanced does. No independent review, Lean, or priority claim. No public repository change. P1/N27 unchanged.

## 1. Statement and limits

Let H=2n^6, L=log H, S=S(H) be the binary Goldbach singular series, f the fixed N27 profile, D_f(m)=sum_{d|m} mu(d) f(log d/L), w(m)=mu(m)D_f(m), t=H-m, Ncal=L^2/(SH). Let F=F_epsilon be exactly Balanced §1: one up to 1/2-epsilon, zero from 1/2-epsilon/2, and cubic transition 1-3x^2+2x^3 between them. 0<epsilon<1/20. For each fixed integer k>=2, define B_k(epsilon) to be the squarefree t with omega(t)=k and some divisor a of t satisfying H^(1/2-2epsilon)<=a<=H^(1/2+2epsilon). All sums have 1<m<H.

Claim:

limsup_{H -> infinity} Ncal sum_{t in B_k(epsilon)} |w(H-t) D_F(t)|
    <= C_{f,k} epsilon (1+log(1/epsilon))^(k-2).                 (B)

The constant is independent of epsilon and of any roughness floor on either variable. In particular for each fixed **even** k>=2,

lim_{epsilon -> 0} limsup_{H -> infinity} Ncal sum_{t sf, omega(t)=k} |w(H-t) D_F(t)|=0. (E)

The same estimate holds if additional restrictions are imposed (e.g. the Balanced B_eta). No uniformity in k is claimed; one cannot sum (E) over all even k or exchange the limits in Balanced. This is a fixed-layer improvement, not a proof of the signed triple correlation or of N116.

## 2. Weighted prime sum with an arbitrary fixed-factor coefficient

Fix k and c=1/(4k). Let B be squarefree with at most k-1 distinct prime factors, Y=floor(H/B)>=H^c (or >=H^c/2, which is equivalent for the estimates below). Then

sum_{q prime, H^c<=q<=Y, 1<H-Bq} |w(H-Bq)| <<_{f,k} S H/(B L^2). (W)

This extends the single-prime coefficient estimate of Balanced §4. It is important not to discard all coefficients B sharing a prime factor with H, since the fixed k-2 auxiliary factors may be small.

Write g=gcd(B,H), B'=B/g, H'=H/g. For m=H-Bq with w(m) nonzero, m=g m' is squarefree, (g,m')=1. By the Fourier expansion of N20,

|w(m)| <= (2^omega(g)/(2pi)) integral |hat f(v)| prod_{r|m'} |1-r^(iv/L)| dv.

Here and throughout r denotes a prime in prime sums. For an upper bound drop the condition (g,m')=1 and use the indicated nonnegative strongly multiplicative weight on m'. The factor 2^omega(g)<=2^(k-1) is uniform. We do not assert this Fourier factorization without the squarefree condition on m; terms with mu(m)=0 were removed first.

Apply the corrected Henriot New Theorem 5 to H'+B'Y-B'u and u-Y on Y<u<=2Y, omitting endpoint m'=0 and m<=1. The forms are primitive, distinct, linear; their product coefficient norm is O(H^2), and the length Y is >=H^c/2, hence the coefficient parameter may be fixed at delta=c/4 and the interval parameter alpha=1/2. Use a sufficiently small fixed growth-class parameter depending on k. The first-slot local weights are <=2. In the second slot majorize the primes q>=H^c by the strongly multiplicative indicator P^-(q)>Y^(c/2). Its reciprocal local sum is O_k(1). Off primes dividing B' the two roots merge exactly when r|H'; at primes dividing B' only the q slot has a root. The latter exceptional factors cost O_k(1) because omega(B')<=k-1; the factors from H' are bounded by those from H. The prime 2 can be omitted from the upper sieve product as in N20. The local exact-valuation contribution is bounded by 1+(u_r+v_r)/r, including merged roots since u_r v_r<=u_r+v_r for 0<=u_r<=2 and 0<=v_r<=1. Therefore the corrected theorem bounds the sum of the multiplicative product by

O_k(S Y/(log Y)^2) exp(sum_{r<=H} |1-r^(iv/L)|/r).

The normalized Fourier integral is bounded uniformly by N20 §§4–5 (three frequency ranges); log Y>=c L+O(1), and Y<=H/B. This proves (W). For a possible endpoint with m'=1 the strongly multiplicative weight equals 1; the bound includes it, or it can be discarded separately. No GRH input in this upper bound. External theorem inherited from the previous review, not re-audited here.

## 3. Smallest-factor damping

For squarefree t=product_{i=1}^k p_i with log coordinates u_i=log p_i/L,

D_F(t)=product_i(1-T_{u_i})F(0).

F takes values in [0,1] and its Lipschitz constant is 3/epsilon (the maximum derivative of the cubic transition is 3/2, divided by width epsilon/2). Isolate any one difference, then expand the other k-1. Thus

|D_F(t)| <= 2^(k-1) min(1, (3/epsilon) min_i u_i).             (D)

Unlike a bound by 2^k alone this prevents auxiliary small primes from producing a divergent reciprocal-prime sum. It uses the actual smooth F_epsilon, not a sharp discontinuous indicator.

## 4. Proof of the boundary bound

First discard t<H/L^10. Since |D_F(t)|<=2^k, Cauchy and sum_{m<H}tau(m)^2 << H L^3 show this costs O_{f,k}(H L^(-7/2)) before normalization, hence o(1). For remaining t with a boundary divisor a, write t=ab. Both a and b are >=H^(.4)/L^10 (as epsilon<.05). Each has at most k prime factors, so choose a prime p|a and q|b with p,q>=H^c for sufficiently large H. The factors are distinct. Sum over all ordered splittings of the k-2 remaining primes r_1,...,r_{k-2} between a and b, overcounting by a constant depending only on k. Write A for the product assigned to a and R=product r_i. Then a=pA, t=pqR, and p must be in

[H^(1/2-2epsilon)/A, H^(1/2+2epsilon)/A] intersect [H^c,H].

The reciprocal mass of primes in this interval is O_k(epsilon)+o_k(1) uniformly in A: in logarithmic coordinates the interval has width <=4epsilon, lies above c, and Mertens' prime reciprocal formula has a uniform o(1) error at endpoints >=H^c. For fixed p,R, use (W) with B=pR; retain q>=H^c, drop other constraints and apply nonnegative majorization. In doing so B is squarefree because t is squarefree; retain that restriction until (W) is applied. Then drop distinctness when summing the nonnegative reciprocal-prime products. Damping (D) can be bounded by the same expression with the minimum taken only over the r_i, dropping p and q; for k=2 use 1. After normalization the upper bound is

O_{f,k}(epsilon+o_k(1)) * sum_{r_1,...,r_{k-2}<=H} [1/(r_1...r_{k-2})] min(1, (3/epsilon) min_i log(r_i)/L).

For k=2 the sum is 1. Otherwise the last minimum equals integral_0^1 prod_i 1_{log r_i/L >= epsilon v/3} dv (up to null endpoints). Uniformly for 0<v<=1,

sum_{H^(epsilon v/3)<=r<=H} 1/r <= log(3/(epsilon v))+O(1).

For H^(epsilon v/3)>=2 this follows from the bounded error version of Mertens, and otherwise log(3/(epsilon v))>=log L-O(1), which covers the full prime harmonic sum. Thus the last multiple sum is bounded by integral_0^1 (C+log(3/epsilon)+log(1/v))^(k-2) dv <<_k (1+log(1/epsilon))^(k-2), using the finite moments integral_0^1 log(1/v)^j dv=j!. This proves (B) with an epsilon-independent constant after taking H->infinity. The restriction on P^-(m) or P^-(t) was never needed.

## 5. Complementary divisor cancellation and scope

For t>=H/L^10 and no critical divisor, each complementary divisor pair has one exponent below 1/2-2epsilon and the other above 1/2+2epsilon for sufficiently large H, or at least lies on opposite sides of the constant portions of F. More explicitly: every divisor exponent is outside the critical interval. Two low exponents sum to <1-4epsilon, contradicting log t/L>=1-10log L/L, and two high exponents sum to >1+4epsilon, contradicting t<=H. Thus F values are exactly 1 and 0. If k is even, mu(d)=mu(t/d). Pairwise, sum mu(d)F(log d/L)=1/2 sum mu(d)=0. This is the pointwise identity in Balanced; the new contribution is an absolute critical-band estimate at fixed k with no roughness-floor dependence. Together with the small-t bound, (B) proves (E).

For every fixed K, one may remove all even layers k<=K at cost O_{f,K}(epsilon (1+log(1/epsilon))^max(K-2,0)) in the Balanced relation. But the tail k>K is not uniformly bounded as epsilon->0. The dual limit in Balanced first fixes epsilon and then sends eta down, while the number of permitted factors grows as eta decreases. (E) alone therefore does NOT justify an all-odd-layer formula. A uniform-in-epsilon tail bound or a summable refinement of (B) is still required. Nor does this give a sign or magnitude bound for the three-prime term with w on the other side.

## 6. Sources and checks

Reopened `sextic_balanced.md`, its independent review and N20 `sextic_goldbach_N20_spline_localization.md`. Library search retrieved N135's metric obstruction and the Balanced review; neither retrieved passage gave (B). Not an exhaustive historical or priority search. Public searches in the last 60 days: https://www.goldbach.tech/research-changes?lang=en ; https://github.com/AndrewHoSMU/Goldbach ; https://zenodo.org/records/23215115 ; https://zenodo.org/records/23504447 . The retrieved abstracts/statuses describe related fixed-target and central P3 barriers; no new theorem imported. The corrected Henriot theorem (DOI 10.1017/S0305004114000280) is used via N20 and the reviewed Balanced interface, not claimed freshly independently verified. See finite checks.py for the divisor and damping identities; tests do not verify the analytic bounds.

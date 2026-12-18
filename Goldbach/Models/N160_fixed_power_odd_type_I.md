# SG-ROW-0160-A / SG-RED-0160-B — Fixed-power odd marking: unsifted Type I and a local-mass Type II interface

Date: 2026-12-15. PAPER-SELF, pending adversarial independent review. Main N116 and pointwise sextic Goldbach OPEN. Type I below uses classical PNT/BV only; the Type II estimates are **new sufficient targets, not proved bounds**. No Work/Codex/Lean or public submission. This note concerns the two fixed-power prime marks (three-factor complement), not the 26 subpower marks of Taylor's theorem. No novelty claim.

## 1. Target and scope

Let H=2n^6, L=log H, S=S(H)=2 C2 prod_{p|H,p>2}(p-1)/(p-2). Define disjoint bands B1=(H^(1/100),H^(1/50)] and B2=(H^(1/40),H^(1/20)] of primes, excluding divisors of H. A is the set of products a=p1 p2 with p_i in B_i. Then H^.035<a<=H^.07, (a,H)=1, each product uniquely marked, and sum_{a in A}1/a -> (log 2)^2 by Mertens (the excluded divisors cost O(L H^(-.01))). Use J=H/4<k<=H/2 and

    G(k)=sum_{a in A} 1_{k<H, a|(H-k), (H-k)/a prime}.

On J, q=(H-k)/a >= H^.93/2, so q lies outside both bands and is greater than every prime factor of H (at most max(2,n)). Thus G(k) is 0 or 1, and G(k)>0 implies gcd(k,H)=1. Indeed a is coprime to H and q cannot divide H. For any e dividing k, gcd(e,aH)=1. The representation H=k+p1 p2 q is squarefree on the complement, with all three factors >H^.01. Write Theta=sum_{k in J} Lambda(k)G(k). The prime-powers k with exponent >=2 contribute O(sqrt(H)L^2) to Theta, since G<=1 on J. The desired count is Q=sum_{p in J, p prime} G(p). If Theta has a positive lower bound of order SH/L then Q has a positive lower bound of order SH/L^2.

## 2. Exact unsifted Vaughan decomposition

U=V=floor(H^(1/5)); write beta_V(r)=sum_{b|r,b>V} Lambda(b) (0<=beta_V(r)<=log r). By the convolution identity in N152 (no rough sieve is applied here), for k>V,

    Lambda(k)=sum_{d|k,d<=U} mu(d) log(k/d)
       - sum_{db|k,d<=U,b<=V} mu(d)Lambda(b)
       + sum_{dr=k,d>U,r>V} mu(d) beta_V(r).

Multiplying by G(k) and summing on J gives Theta=T1-T2+TII, with the terms defined by the three displayed sums. We prove

    T1-T2 = M_H + O_A(H L^(-A))   for every fixed A>0,       (I)
    M_H = sum_{a in A} S(aH)/a * integral_{H/4}^{H/2} dt/log((H-t)/a).

Here A in the error subscript denotes a log-saving exponent, not the mark set. Constants can depend on the fixed band endpoints. In particular

    (L/(SH)) Theta = kappa_* + (L/(SH)) TII + o(1),
    kappa_*=(1/4) integral_{.01}^{.02} integral_{.025}^{.05} dx dy/[x y (1-x-y)].    (II)

This is a weighted identity; no unweighted asymptotic is asserted when TII is uncontrolled. Either TII=o(SH/L) or the weaker liminf L*TII/(SH)>-kappa_* suffices for a positive macro prime–odd-factor count. The former gives Q*L^2/(SH)->kappa_* by log p=L+O(1). All limits may be restricted to H=2n^6.

## 3. Uniform deleted-prime prefixes

For even J0<=H^2 and X in [H^c,H] with c>0 fixed, set P_j(X;J0)=sum_{d<=X,(d,J0)=1} mu(d)(log d)^j/phi(d), j=0,1. Then uniformly

    P_0=O_A(L^-A),   P_1=-S(J0)+O_A(L^-A).                  (3)

For clarity, the classical PNT consequences for the unrestricted mu(d)/d prefix are 0 and -1 in the limit, respectively, with arbitrary inverse-log errors. The first follows by partial summation from the PNT Möbius error and the value of 1/zeta(1+s) at s=0. The second follows by another partial summation (or differentiation, justified by uniform tails for the first sum), since the derivative at s=0 is 1. Use the convolution from

    sum_{(d,J0)=1} mu(d)/(phi(d)d^s)=R_{J0}(s)/zeta(1+s),
    R_{J0}(s)=sum_b r_{J0}(b)b^-s.

For p not dividing J0 the local factor is (1-p^-s/(p-1))/(1-p^(-1-s)); its coefficient at p^j for j>=1 is -1/((p-1)p^j). For p|J0 the local factor is (1-p^(-1-s))^-1. At s=0 the product equals S(J0). Put xi=1/log(3+L). The norm sum_b |r_{J0}(b)|b^xi is <=(log(3+L))^C uniformly: off J0 the Euler product converges absolutely uniformly for xi<=1/4; on J0 split p<=L (p^xi<=e, Mertens) and p>L (at most O(L/log L) such p, p^(-1+xi)<=e/L). The finitely many small primes cost bounded constants. Expand P_j as the convolution with mu(m)/m, log(bm)=log b+log m. For b<=sqrt(X) apply the classical prefixes at X/b>=sqrt(X); the factors log b<=L and the coefficient norm are harmless. For b>sqrt(X) use the crude inner absolute bounds O(L^2) and the b^xi tail, exponentially small in L/log L. For the constant -sum_b r_{J0}(b), the discarded tail is equally small. This proves (3). The same proof works for any fixed polynomial bound on J0, so the use of J0=aH or p*aH below is allowed. This is a prefix estimate, not a prime-distribution statement with a growing residue.

## 4. Proof of Type I

Fix a in A, X=H/a, J0=aH. For k in J with G's a-summand nonzero, q=(H-k)/a is prime in [X/2,3X/4). The exact e|k congruence is q=H a^-1 mod e, necessarily a unit class with (e,J0)=1 as established in section 1. For any e<=UV<=H^.4,

    X>=H^.93,  e<=X^(1/2-delta)   with delta=1/20,

since .93*.45=.4185>.4. Apply the standard maximal-endpoint BV theorem for prime counts (rather than von Mangoldt counts, by partial summation) at X. Let E_e(X) be the maximum prime progression remainder versus li/phi(e) over unit classes and endpoints <=X, with modulus e. Uniformly in a, sum_{e<=UV} E_e(X)=O_A(X L^-A). Weighted versions with tau(e) also hold: E_e(X)<< XL/e by the trivial progression count, phi(e)^-1<< L/e and e<=X, and sum_{e<=UV} tau(e)^2/e << L^4 from tau^2<=tau_4. Cauchy bounds sum tau(e)E_e by (sum E_e)^1/2(sum tau(e)^2 E_e)^1/2. Taking the unweighted BV exponent large proves arbitrary log saving even with a fixed power of L. Using endpoints X/2 and 3X/4, open or closed as required by k in J, costs O(1) per modulus, absorbed since UV<=H^.4 << X. The first sum's factor log(k/d) has supremum O(L) and total variation O(1) on J, so partial summation is legitimate. In T2, the combined coefficient at e=db has magnitude <= L*tau(e), with fixed d,b limits, and the same weighted estimate applies. Sum the uniform errors O_A((H/a)L^-A) over a using sum 1/a=O(1). This yields arbitrary log savings for both Type I errors.

The BV main terms after change of variable q=(H-t)/a are

    sum_a (1/a) integral_J [log(t) P_0(U;J0)-P_1(U;J0)-C(U,V;J0)] dt/log((H-t)/a),
    C(U,V;J0)=sum_{d<=U,b<=V,(db,J0)=1} mu(d)Lambda(b)/phi(db).

By (3) the first two terms in brackets equal S(J0)+O_A(L^-A). We show C=O_A(L^-A) as well. Only b=p^j with p not dividing J0 occur. For these b, split d into p-free and p-divisible squarefree d=p e. Exact identity:

    sum_{d<=U,(d,J0)=1} mu(d)/phi(db)
      = P_0(U;pJ0)/phi(p^j)
        - P_0(U/p;pJ0)/((p-1)p^j).                        (4)

Indeed for p-free d the totient splits; for p|d, phi(p^(j+1)e)=p^j(p-1)phi(e) and mu(pe)=-mu(e). The first terms summed with log p are negligible by (3), since sum_{b<=V}Lambda(b)/phi(b)<<L^2. For p<=sqrt(U), the second prefix has U/p>=sqrt(U) so (3) again applies, with total weight <=sum_p log p/(p-1)^2<infinity. For p>sqrt(U), use |P_0(U/p;pJ0)|<<L^2 and sum_{p>sqrt(U),j>=1} log p/((p-1)p^j) <= sum_{m>sqrt(U)} log m/(m-1)^2 << L/sqrt(U). This is negligible to every inverse-log order. Thus C is small and (I) follows. No roughness cutoff, arbitrary-weight Type II, or QRH assumption has been used.

Finally log((H-t)/a)=L(1-log a/L)+O(1) for t in J. **Unlike subpower marking, the factor (1-log a/L)^-1 cannot be replaced by 1.** Evaluate the kappa_* in (II) as follows. PNT/Mertens and uniform S(aH)/S(H)=1+o(1) give

    kappa_* = (1/4) integral_{.01}^{.02} integral_{.025}^{.05}
                     dx dy/[x y (1-x-y)],                 (5)
    L M_H/(SH) -> kappa_*.

In particular (log2)^2/4 < kappa_* < (log2)^2/(4*.93). This denominator is essential at fixed powers. The simpler sufficient threshold may safely use kappa_0=(log2)^2/4=.12011325347955035..., with strict margin; no claim of an exact product constant. The actual asymptotic (if TII=o) is kappa_*. Formula (5) follows from weak convergence of reciprocal prime measures on the two compact bands, after deleting p|H. The positive power-series expansion and rational log(2) bounds in check.py certify .126509252871157 < kappa_* < .126509252871158 (outward-rounded decimal endpoints).

## 5. A concrete sufficient reflected Type II energy

Define a nonnegative fixed smooth dyadic partition psi(a/Y), Y=2^j>0, supported in 1<a/Y<4, whose sum over Y is 1. Put m_Y=sum_a psi(a/Y)/a. Then sum_Y m_Y=sum_a 1/a=O(1), and m_Y<<1/L uniformly: fix p1, the possible p2 are restricted to a ratio-4 interval with lower endpoint at least H^.025/4, and Chebyshev gives their reciprocal sum O(1/L); sum over p1 costs O(1). At most O(L) dyads are active.

Split d>U,r>V into dyadic boxes (M,2M], (N2,2N2], starting at U,V; restrict d,r<=H harmlessly. Only O(L) boxes intersect dr in a fixed enlarged interval [H/5,3H/5] since MN2~H. Write alpha(d)=mu(d) and gamma(r)=beta_V(r)/L, with box restrictions (both bounded by 1 on d,r<=H). For each box, dyad Y, and real t, define the **raw** square

    E(M,N2,Y;t)=sum_{h>=1}|sum_{a in A} psi(a/Y)
                      sum_{d,r in box, dr+ah=H}
                        alpha(d) gamma(r) exp(i t log(dr/H))|^2.

No primality imposed on h in E. In the original TII, h is prime; Cauchy over those h costs (#primes <=H/Y)^1/2 <<(H/(Y L))^1/2 since Y<=H^.07. Note E includes no product-of-band-masses normalization; that global factor is bounded above and below by constants for these fixed bands.

To isolate the interval dr in J, use a trapezoid of width delta=L^-8 in log(dr/H), equal to 1 on the interval and zero off its delta-enlargement. Open left endpoint treated separately. The smoothing error is O(H L^-6+sqrt(H)L) by L*sum_{k in short boundary intervals} tau(k) and the elementary hyperbola bound sum_{k in interval}tau(k)<< length*L+sqrt(H). G<=1 there since h prime and k stays near J. Choose Fourier convention exp(it x); trapezoid transform has L1=O(log L) and tail beyond T=L^16 bounded O(delta^-1/T). Restrict boxes to those meeting the enlarged interval; on these boxes k=dr~H. For truncation error after separating the phase, the absolute unweighted sum with h prime is O(H L^2): sum_{k~H,k<H} L tau(k)G(k), and G(k) is bounded by 100^2 (each marked prime >H^.01 divides H-k, so at most 100 choices per mark). Partition weights sum to 1. Hence Fourier truncation error O(H L^-6). This avoids any unproved uniform estimate at arbitrary Mellin frequencies.

For |t|<=L^16, it now suffices to prove either of the following **OPEN** bounds, uniform on the indicated boxes/dyads:

    E <= C H Y L^(-B),  B>7;                              (E-global)
    E <= C H Y m_Y^2 L^(-B), B>5.                        (E-local)

Indeed Cauchy plus the factor L from beta_V gives the contribution per box/dyad <=C H L^(1/2-B/2), times m_Y for E-local. Summing O(L) boxes and O(L) dyads in E-global gives O(H L^(5/2-B/2) log L)=o(H/L) for B>7. In E-local sum m_Y=O(1) instead; cost O(H L^(3/2-B/2) log L)=o(H/L) for B>5. Thus the numerical exponent 5.2 of Taylor would suffice **if one proves the stronger local-mass-normalized bound in this different macro regime and coefficient class**. It does not follow from his existing formal statement, which normalizes by global band masses. A third sufficient aggregate target, uniform in |t|<=L^16, is sum_{boxes,Y} sqrt(E/(HY))=o(L^-3/2/(log L)). These estimates are sufficient, not necessary. E may contain large h outside the prime set; an estimate for the signed prime h sum alone, or a one-sided bound as in (II), would also suffice.

## 6. Why the original RE proof does not transfer automatically

Actual source `batchatco/omega27-lean`, blob 372a4c62e0e2f181872a02eeee23801de9bdf894, `lean/ConcreteOmega27RE2.lean`, theorem `concreteOmega27_RE_combined_unit` uses `omega27Z L=exp(L^.24)` and `omega27MarkSet N L` with 26 fixed subpower bands; its square Q_Y_sgn uses normalization by the squared inverse global band mass product. The actual `ConcreteOmega27MinorArc.lean` blob 9b4eae9fc49cf290eed88f8f48435414bcf189de (lines 414–430, 6331–6399 in fetched text) proves an active dyad bound Y<=exp(52 L^.002) and explicitly requires 5Y<Z. With fixed-power marks, Y>=H^.035/4 and Z=exp(L^.24), so 5Y<Z fails for all active dyads as H grows. Replacing Z by a power cutoff >Y changes the sifting and coefficient-class arguments. The unsifted Type I above bypasses that issue on the first two Vaughan terms but does not supply the needed Type II estimate for the larger unsifted class. Do not infer macro RE1/RE2 from reparameterization of L (the original theorem requires exp L<=x, x~H in its application). The previous choice of 5.2 does not even pay for O(L) macro dyads without a refined local-mass bound or other saving.

## 7. Implications, N116 visibility, and parallel file

If either E-bound holds, (I)–(5) imply Q*L^2/(SH)->kappa_*>0, and the prime–three-factor compact row excludes N158's specific canonical parity coupling, with min exponent >.01. This does not imply prime-prime positivity. Moreover this particular macro sector is still exactly invisible to N156 flat cutoff and the frozen N27 profile: the sum of the two marked exponents <=.07 lies inside their constant/affine region, and q exponent>=.93-o(1) lies beyond their support. The twofold difference of a polynomial of degree at most one vanishes, by N159 escaping-mass lemma. Thus this is a parity-sensitive joint test, not a direct improvement of the N116 scalar. Any stronger use must supply a genuine coupling between sectors; simply optimizing the two mark bands would not do so.

Read new parallel file `N159_parity_transfer.md` in full; it is a distinct MODEL/PAPER-SELF manuscript about N155 W_psi, with proposed model transfer d(W)=0 and v(W)=integral lambda'(q)psi(1-q)dq. This note neither proves nor depends on it. Keep the two N159 files separate by full file name and unique card IDs. No new independent review of the Taylor escaping-mass note surfaced in the Library listing. The archive `N159_review.zip` was inspected by listing its members: it contains the parallel manuscript, its finite check, earlier N152/N155–158 notes and the existing 13:12:47 and 15:26:17 reviews. It contains no separately named new review of either N159 manuscript. No new independent review status is assigned. Inherited N156–N158 separate AI review remains scoped.

Recent web search 60 days: Taylor Hexagon 2612.00982v1; Arneth SSRN 7701112; Goldbach.tech current registry, related prime-marking and signed-correlation work. No new analytic theorem imported from recent literature. Actually fetched official research/gaps.json blob 805593cfb584dc81c2bf0717b61cd744f3c6df86 (1453 entries); targeted macro marks/cofactor and Type II query found Chowla major/minor arcs, B11 cofactor and rough-fifth candidates but no directly matching verified local-mass estimate imported; this is not an exhaustive theorem audit. The original source comparison is from actual GitHub reads, not independent Lean compilation. Old N132 marked short-divisor balance differs: it treats sums of divisor probes under a total modulus budget, not a prime cofactor q. N160 Type I proof is elementary/classical, not a claim of novel priority over published sieve reductions. N116 OPEN.

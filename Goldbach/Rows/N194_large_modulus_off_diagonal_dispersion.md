# N194 — Large-modulus near overlap and exact diagonal separation

2026-12-15. PAPER-SELF (large sieve deductions and finite identities); PAPER-CONDITIONAL (arithmetic application inherits N193 Dirichlet GRH and N188A row estimates, both pending independent audit). N116 OPEN. No Lean, Work/Codex, public submission or modification of the knowledge base. No priority claim for the classical additive large sieve or divisor identity.

## 1. Sources and scope

Read the entire N193_grh_localized_near_overlap.md (Library), and consulted the N188A_opposite_parity_overlap.md row bound and normalization (already available in the conversation). The latest Library listing at the start of the turn showed N193 as the latest main manuscript and N192A as the latest parallel manuscript; no newer A-file was returned. Actual fresh web search: https://www.goldbach.tech/ ; https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/research/ROADMAP.md ; https://github.com/CGandGameEngineLearner/goldbach-proofs/pulls ; searches over the preceding 60 days for fixed-target reflection/dispersion. Found Yong Li, *Cofactor projections for correlations of primes with almost primes*, 14 Dec 2026, https://hexagonmath.org/pdf/2612.02050v1. Read abstract, Theorems 1–2, parts of sections 4–5 and discussion of remaining mean-square input; visually checked first two pages. Its localized harmonic variance lower bound is 2(b-a)|E|^2-o(1) in its own variables and weights, and a prime-interchange test improves its full-range bound. These results are not imported: the fixed 2/3-factor Lipschitz weights and its cofactor variable differ from N188A, and it does not supply the needed upper bound. Search not exhaustive; no external Lean claims verified.

Keep H=2n^6, L=log H, S=Goldbach singular series, T dyadic in [H^.983,H^.987], A=H/T and rough U as in N193. D_m,E_m are the TRUE prime hit counts of the two coefficient families, extended by zero off U. Let mu_D,mu_E be their U means, asymp S A/L^2. N188A gives D_m<=K mu_D and E_m<=K mu_E. Set R=H^.982. Let I be any fixed (before averaging q) subinterval of [T,1.1T) of length B in [R,2R]; endpoints can be rounded. The q=2 case of N193 yields

  d_I=sum_{m in I} D_m asymp B mu_D/L,
  e_I=sum_{m in I} E_m asymp B mu_E/L.

This is the only use of the GRH-localized marginal theorem below. No overlap assumed. Put C=d_I e_I>0, Z=sum_{m in I}D_m E_m, and for positive integer q define

  C_q=sum_{m,m' in I, m=m' mod q}D_m E_m'.

All counts are weighted by the number of actual marks, not mere pairs of distinct row indices. C counts ordered pairs of hits with one hit from each family. All statements about C_q are about actual prime hits, not a random or composite proxy.

## 2. Mean absolute large-sieve estimate

For Q>=3 with Q growing and [Q,2Q) contained below H, let P_Q be its primes and b_Q=|P_Q| asymp Q/log Q by PNT. Then uniformly in I, T, Q,

  (1/b_Q) sum_{q in P_Q} |q C_q/C - 1|
      << L log Q (1/Q + Q/B).                         (1)

Proof. Set F_D(alpha)=sum_{m in I}D_m exp(2 pi i m alpha), similarly F_E. Exact orthogonality gives

  q C_q-C = sum_{a=1}^{q-1} F_D(a/q) conj(F_E(a/q)).

The fractions a/q for distinct primes q are reduced and distinct, with circular spacing at least 1/(4Q^2). By Cauchy over all the fractions and the classical additive large sieve (translation of the summation interval is harmless),

  sum_q |q C_q-C| << (B+Q^2)(sum D_m^2 sum E_m^2)^{1/2}.

The row caps imply sum D_m^2<=K mu_D d_I and analogously for E. Consequently the square-root factor divided by C is <=K sqrt(mu_D mu_E/(d_I e_I)) << L/B. Divide by b_Q. This proves (1). The large sieve itself does not use GRH. The marginal hypotheses are important for the relative estimate.

In particular take Q=R/L^6. For each I, (1) is O(L^-4). Markov at tolerance L^-1 gives all but O(L^-3) of primes q in [Q,2Q) satisfying

  C_q = (C/q)(1+O(L^-1)).                           (2)

A single such q need not satisfy the estimate for every interval I. For a fixed partition of each box into intervals I of lengths [R,2R], let C_tot=sum_I C(I), C_q,tot=sum_I C_q(I). Averaging the same estimate with weights C(I)/C_tot gives (1) for these totals. There are O(L) dyadic boxes, so union bound gives (2) for the aggregate in EVERY box for all but O(L^-2) of these q. No union bound over a polynomial number of individual cells is claimed.

## 3. Removing ALL zero differences

By the row cap and marginal lower bound,

  Z/C <= K mu_D/e_I << L/B.

For Q=R/L^6 and q in [Q,2Q), therefore q Z/C=O(L^-5) uniformly, regardless of the unknown true overlap. Subtracting Z from (2) gives

  C_q-Z=(1+O(L^-1)) C/q                              (3)

for all but O(L^-3) of the primes in the interval, for each fixed I. The same applies to the box totals with the above exceptional set. Every pair counted on the left has a NONZERO row difference m-m' divisible by q and |m-m'|<B<=2R. Hence m-m'=j q for a nonzero integer |j|<=2 L^6. Since both rows are odd, j must be even for these odd q. It follows by averaging over these possible j that some nonzero shift j q has actual mixed-hit count >> C/B (not the diagonal scale). This is a genuine off-diagonal estimate; it holds without a lower bound on Z.

For sufficiently large H, Q^2>B. A nonzero difference of magnitude <B has at most one distinct prime divisor in [Q,2Q). Thus summing (3), with the bad q included by using the mean absolute error (1) directly rather than assuming a bound on their counts, gives the asymptotic

  sum_{m != m' in I} D_m E_m' 1_{exists q in P_Q: q | (m-m')}
    = sum_q (C_q-Z)
    = (1+O(L^-4)) C sum_{q in P_Q}1/q.

Indeed the absolute summed error from (1) is << C b_Q L^-4/Q and the relative diagonal subtraction is O(L^-5). By partial summation of PNT, sum_{q in P_Q}1/q ~ log 2/log Q. This is a true weighted count of pairs with a large prime factor in their row difference. It does not say that every difference is so represented, and does not imply anything positive about Z. Same conclusion for within-cell pairs aggregated over a fixed partition.

## 4. Exact divisor-budget reduction

Take integer B0>=B, B0=B+O(1), and write Lambda for von Mangoldt. For m!=m', sum_{d| |m-m'|} Lambda(d)=log|m-m'|. For m=m', all d divide the difference zero. Finite double counting yields the EXACT identity

  sum_{d<=B0} Lambda(d) C_d
    = psi(B0) Z + sum_{m!=m'} D_m E_m' log|m-m'|.    (4)

In particular it is <= C log B0 + (psi(B0)-log B0) Z. Since psi(B0)~B0, a lower bound on the left >= C log B0 + eta C L for fixed eta>0 implies Z >> C L/B, i.e. Z >> B mu_D mu_E/L, the natural N188A diagonal scale. This is only a sufficient condition; no such lower bound is proved. Conversely when Z has that scale, its contribution in (4) has scale C L and cannot be neglected. The log weight emphasizes the boundary of modulus ranges where (1) no longer supplies relative control.

One can evaluate the contribution of intermediate prime moduli without diagonal input. For primes L^6<q<=R/L^6, sum dyadic ranges using (1) with each q weight log q: total error in replacing C_q by C/q is O(C L^-4) (end ranges can use whole dyadic sums of absolute errors; geometric sums of 1/Q and Q/B). The diagonal contribution of this restricted sum is <= Z psi(R/L^6) << C L^-5. Hence the off-diagonal contribution on these primes equals C sum_{L^6<q<=R/L^6} log q/q + O(C L^-4). By classical Mertens this is C(log R-12 log L+O(1)), which is already asymptotic to C log B. This is compatible with the off-diagonal log budget and gives no fixed positive excess. It shows why merely adding many moduli whose product/range is not near the row scale does not yield the required excess. No estimates for the missing prime powers and boundary moduli are claimed. The divisor identity is not a claim that its sufficient condition is strictly easier than estimating the original diagonal.

## 5. Decision and next input

The original N193 small-modulus near-overlap is now extended, on average over large primes, to q~H^.982/L^6. More importantly the nonzero shifts alone explain the asymptotic in (3); N193's local means cannot force the diagonal by just counting these near pairs. This is a structural diagnosis using genuine primes, not a constructed parity counterexample. To obtain the exact overlap requires an estimate sensitive to the last modulus range or another genuinely new arithmetic coupling. The new Li cofactor-projection paper suggests a separate line: test its weighted Vaughan/interchange mechanism against the actual compact 3/5-factor or original N116 weights and audit the allowed coefficient support before importing any theorem. Do not optimize N194 near-shift exponents or treat near pairs as exact prime overlap. N188A mixed overlap and N116 remain OPEN; no independent audit or total archive merge.

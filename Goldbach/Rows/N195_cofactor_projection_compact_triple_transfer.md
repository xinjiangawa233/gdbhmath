# N195 — Cofactor projection transfer to a compact three-prime witness
2026-12-15. PAPER-ADAPTATION / pending independent review. Conditional on the validity of Yong Li's preprint Lemmas 3–7 and the standard estimates they invoke; central cutoff extension checked below. No new GRH assumption in this interface. N173 normalization inherits N172-CAP. N116 OPEN. No Lean, Work/Codex, public submission, or archive merge. No claim of priority.

## Sources and scope
Yong Li, *Cofactor projections for correlations of primes with almost primes*, 14 Dec 2026, https://hexagonmath.org/pdf/2612.02050v1 (13 pages). Actual web retrieval: PDF text, screenshots of printed pp. 2,7,11; examined Lemma 3 distribution/prefix estimate, Lemmas 5–6 transfer, Lemma 7 Gram kernel, Theorem 1, Theorem 2, Proposition 8 and section 6. This is an interface check, not an independent proof of every analytic lemma or cited Graham estimate. Search also checked https://www.goldbach.tech/ and public GitHub roadmap/pulls/issues, recent literature. Library search consulted N173_joint_divisors_and_rough_chowla.md, N194_large_modulus_off_diagonal_dispersion.md, N166_orthogonal_macro_bands.md. N166 is a different variance based on marked Ramanujan residuals and is not imported. Latest Library listing in this round had N194 as newest main manuscript, N192A as newest A manuscript; no more recent A file was visible. Search not exhaustive.

## 1. Compact triple witness
H=2n^6, L=log H, S the singular series including 2. Define three nonnegative continuous piecewise-linear bumps f_i, bounded by 1, zero outside their support intervals, equal to 1 on the indicated plateaus, linear on the two connecting intervals:

| i | support | plateau |
|---|---|---|
| 1 | [.011,.019] | [.012,.018] |
| 2 | [.26,.48] | [.28,.46] |
| 3 | [.50,.74] | [.52,.72] |

For n'=p1 p2 p3 with primes in the corresponding bands define B0(n')=log(n') prod_i f_i(log_H p_i), else zero. Distinct bands imply unique ordering and squarefree product. Use B(n')=B0(n') 1_{H/2<=n'<3H/4}. All these weights are nonnegative <=L. Notation B0 here means the unmasked almost-prime weight, NOT N173's Selberg-square mass; below call that mass M_sel.

The unmasked B0 is in Li's allowed linear span: if B_{3,f} denotes his symmetric 3-prime weight, B0=sum_{J subset {1,2,3}} (-1)^(3-|J|) B_{3,sum_{i in J}f_i}. Inclusion-exclusion selects terms using all three distinct bumps, and disjoint supports leave exactly one surviving product on every supported integer. All f vanish on [0,.01]. No factor 6 is necessary. Li's simplex mass functional yields h0=integral_{x>0,y>0,x+y<1} f1(x)f2(y)f3(1-x-y)/(xy(1-x-y)) dx dy. This follows by symmetry of the six permutations and cancellation of 3!. On [.012,.018] x [.28,.46], third exponent lies in [.522,.708], inside plateau. Therefore h0>= .006*.18/(.018*.46*.708) and h=h0/4>=125/2714=.0460574797347. The factor 1/4 is the ordinary length fraction of central n' window, not an extra logarithmic normalization. Exact rational calculation checked with Python fractions.

Write Q_B=(HS)^(-1) sum_{1<n'<H} B(n') theta(H-n'), E_B=Q_B-h. This Q_B>=0. Each nonzero term with prime k=H-n' has a=p1 in (H^.011,H^.019), hrow=p2p3=n'/a in [H^.98,H^.99/3] eventually, since hrow>=.5H^.981 and hrow<=.75H^.989. Prime k in (H/4,H/2] implies gcd(n',H)=1 (k>all prime factors of H). Thus (a,hrow) is an N173 legal mark, lambda(hrow)=+1 and W_0(hrow)=1 since both factors exceed H^.05. Each such k has a unique mark in this witness. N173 P_+=sum_P W_0(hrow)theta(k)1_{lambda(hrow)=+1}/(S M_sel). Since B<=L, Q_B <= (L M_sel/H) P_+. Inherit M_sel~H log2/(.2 L) from N172-CAP: Q_B <= (5 log 2+o(1)) P_+. In particular a P_+->0 subsequence forces E_B=-h+o(1). This is a transfer to N173, not N116 or two-prime positivity.

## 2. Central window extension of Li projection interface
Use Li's notation at target H, with v=.02, U0=H^v, Rmax=H^(1-v). For r in [1,Rmax] define
Y_B(r)=r/(HS) sum_{U0<s<H/r} Lambda(s) B(H-rs),
W(r)=1_{(r,H)=1} prod_{p|r,p>2}(p-1)/(p-2),
b_B(r)=W(r)/H sum_{1<n'<H-rU0} B(n'), Z_B=Y_B-b_B,
V_B(alpha,beta)=sum_{H^alpha<r<=H^beta} |Z_B(r)|^2/r.
Do not divide V_B by L. Li's theorem as printed uses unmasked weights, so direct invocation for B is not justified without the following adaptation.

* Prefix: by Lemma 3 for B0, masked prefix is the difference of two clipped unmasked prefixes. Uniformly P_B(y)=h0 length([H/2,3H/4) intersect (1,y))+O(H/L). Absolute mass O(H). Moving endpoint/strict boundary conventions change at most O(L) per endpoint. The normalized total tends to h0/4=h. The BV prefix discrepancy in (7) is bounded by twice the unmasked maximal discrepancy, by the same clipping, so retains arbitrary logarithmic savings. No smoothness in n'/H is required for this operation.
* Row capacity (Lemma 4): 0<=B<=B0, Y_B<=Y_B0, and 0<=b_B<=b_B0. Thus sum (Y_B^2+Z_B^2)/r over any interval is O(1+log ratio), via Z_B^2<=2Y_B^2+2b_B^2 and the unmasked bound (or b_B0^2<=(Y_B0-Z_B0)^2). E_B bounded similarly. The prefix is nondecreasing and total variation O(H), hence its normalized version has uniformly bounded variation.
* Lemma 5 is independent of B. In Lemma 6 weighted Vaughan identity is unchanged; every AP use involves only the prefix BV bound above, possibly by summation by parts against log(H-n'). The Type-I principal term becomes S times total masked B, which after normalization is h+O(1/L). The short Lambda term and prime-power corrections are bounded by those for B0; the tail depends on s through a clipped prefix, still independent of the cutoff divisor d as required. Centering proof uses bounded variation of normalized prefix, and the early-r replacement cost is no larger than O(L*rU0/H) times the divisor weight bound; thus remains valid. Consequently the same transfer holds with E_B. This verifies the structural modifications, conditional on the original estimates being correct; does not independently prove them.
* Lemma 7 Gram kernel depends only on divisor test coefficients, not B. Its cutoff overshoot argument needs only the row capacity already inherited above. Theorem 1's Cauchy-Schwarz argument thus yields V_B(alpha,1/2+b)>=2(b-alpha)|E_B|^2-o(1) for fixed 0<alpha<b<1/2-v. No new asymptotic for individual Y_B rows is asserted.

## 3. Explicit variance target
Choose alpha=.01, b=.47, v=.02 (strictly b<.48). Then V_B(.01,.97)>=(23/25)|E_B|^2-o(1). If P_+->0, liminf along this subsequence V_B(.01,.97)>=(23/25)h^2>=625/320252=.00195158812435207. Therefore any eventual uniform strict limsup bound V_B(.01,.97)<625/320252 implies liminf P_+>0, conditional on the listed analytic interfaces. Example sufficient target .0019. More generally Q_B>=h-sqrt(V_B/(.92)+o(1)) (interpret o(1) as nonnegative error as needed), so P_+ has a positive uniform lower bound if the variance target holds. No need to optimize constants now.

The variance is harmonic and includes all permitted integer cofactors r, not only the N188A large rough rows m. Its reference b_B is an explicit almost-prime prefix, not a local approximation to an actual single row. Squared rows include cross terms of B evaluated at H-rs1,H-rs2; sign cancellation after centering remains genuinely analytic. Li's Lemma 4 only yields O(L) over a fixed exponent range, not the required O(1), much less .0019. The new target and N188A overlap are different sufficient routes to N173 P_+; neither is claimed easier or equivalent. No proof of this upper bound, no direct transfer to N116.

## 4. Next step
Attack the centered variance by splitting diagonal, off-diagonal and reference cross term, preserving the compact triple weight. First quantify which r ranges can be controlled by the BV input and whether the remaining range admits cancellation from the sixth-power target. Do not confuse uncentered row bounds with centered estimates or reuse N166 variance without a proof of comparison. Independent review of original Li lemmas and this masked extension needed before treating as accepted input.

# N159 — Taylor marked odd-factor mass and escape from macro-profile tests

2026-12-15. PAPER-SELF / EXTERNAL-CONDITIONAL for the arithmetic asymptotic; elementary finite-difference lemma and abstract compatibility MODEL-PROOF / PAPER-SELF. N116 and pointwise sextic Goldbach OPEN. No Work/Codex, no Lean build, no submission. The new arithmetic assertion below is a deduction **conditional on the correctness and applicability of Taylor's cited formalized weighted approximation**; this note has not independently audited or replayed its entire proof. The analytic assumptions of that source are retained, not silently removed.

## 1. Source and updated status

Read independent_review(20261214-152617).md and N158_canonical_parity_model.md in full. The review accepts N156 A/B as PASS-PAPER with classical inputs, C as PASS-MODEL; N157 synthetic lift and quantile criterion PASS-MODEL, canonical integral PASS-PAPER, exact canonical feasibility OPEN; N158 function identities PASS-PAPER and pairing model PASS-MODEL. These are separate AI paper reviews, not human refereeing. Historical N121 large-prime parity model and N132 marked profile balance were read; neither is replaced here. This note addresses the specific external Taylor input, not a new ordinary divisor-distribution parity counterexample.

Taylor, A Formalized Proof of Prime Representations N=p+m with Fixed Odd Omega(N-p)=27 in Lean 4, fixed version https://hexagonmath.org/2612.00982v1 (manuscript dated Dec 9). Actually read PDF §§2,6, including rendered pages 4,9. Repo https://github.com/batchatco/omega27-lean. Read the following actual source blobs on main via GitHub connector (blob SHAs identify contents, not independent compilation):

- lean/ConcreteOmega27Theorem.lean, eb628e64dfb62325dd70b2cc280a5b4d103cab55: definitions omega27ThetaN, omega27PN, statements omega27_theta_approx and omega27_PN_lower_bound.
- lean/ConcreteOmega27TypeI.lean, b88c90abafea9eb5cac7e4f5eb7f06aed51492ba: omega27GN, omega27MN and described indicator property.
- lean/ConcreteOmega27AnalyticIngredients.lean, 394e559206cf07a0b9dca9b6988013407c5b83dd: band exponent definition.
- lean/ConcreteOmega27AnalyticSources.lean, fda031a71f01ae7253be6f7d71976c1c03334145: singular series definition.
- lean/ConcreteOmega27Perron.lean, 9df1670902f6aa1f9068daaa40769ee8f2e5f920: top-level GRH route with explicit external hypotheses QRHStrong(1/2), DeLaValleePoussinMobius, EHP2022Theorem1Psi, RHPsiBound, and construction of Omega27ClassicalInputs. No claim that any GRH theorem is established unconditionally. Alternatively the corresponding QRH(θ), classical Möbius PNT and BV input route may be retained. We assume Omega27ClassicalInputs θ with 1/2≤θ<1 exactly as in the weighted theorem. No new conjecture introduced in the elementary deductions below.

Actual 60-day web search also retrieved Arneth SSRN 7701112, Aquila 2612.00985v1 (subpower rough parity), Karalis–Cleveland prose claims referenced by Taylor; no latter theorem imported. Official research/gaps.json read through GitHub: blob 805593cfb584dc81c2bf0717b61cd744f3c6df86, 1453 entries, targeted odd/rough queries, no directly matching compact odd lower bound identified; not a full audit.

## 2. Conditional normalized asymptotic for the actual marked sector

For H even put x=H/4, ell=log x, L=log H, a_i=1/1000+i/27000 (1≤i≤26), and

    B_i(H)={p prime : exp(ell^a_i)<p≤exp(2 ell^a_i), p∤H}.

Let A(H) be products of one prime from each band. For sufficiently large H bands are pairwise disjoint (ell^(1/27000)>2). All marked primes are distinct. For a∈A(H), log a≤52 ell^.002=o(L), and for H/4<p≤H/2 the quotient q=(H-p)/a if integral is ≥H/(2 exp(52 ell^.002))>H^.9 eventually. If prime, q is distinct from all marks. Every such p has exactly one marking, by unique factorization, since q is outside all bands and there is exactly one factor in each band. Let E_H denote these primes and Q_H=#E_H. Then the actual source's G_H(p)=1_E_H(p) on this interval.

Taylor's omega27_theta_approx, under the above external input package, has weighted error O_θ(x ell^-1.05) for y∈(x,2x], and at y=2x its main term is precisely

    M_H = Σ_{a∈A(H)} S(aH)/a ∫_x^{2x} [log((H-u)/a)]^-1 du,
    Θ_H = Σ_{p∈E_H} log p = M_H+O_θ(x ell^-1.05).

The source singular series S is the usual 2 C2 Π_{p|H,p>2}(p-1)/(p-2), bounded below by a positive constant. Since each marked prime is coprime to H and tends uniformly to infinity, S(aH)/S(H)=Π_{r|a}(r-1)/(r-2)=1+o(1), uniformly in a. Also log((H-u)/a)=L+O(1+ell^.002) uniformly in a,u; hence the integral is (1+o(1))x/L.

By Mertens, the sum of reciprocal primes in (exp(ell^a_i),exp(2ell^a_i)] is log 2+o(1). Removing the primes dividing H costs at most (L/log 2)exp(-ell^a_i)=o(1). The 26 bands are fixed in number and disjoint, so unique factorization gives exactly

    Σ_{a∈A(H)}1/a=Π_i Σ_{r∈B_i(H)}1/r → (log 2)^26.

Consequently M_H=(1+o(1)) S(H) H (log 2)^26/(4 L). Since S(H)≳1, the stated weighted error is o(S(H) H/L), even when S(H) grows. On the prime interval log p=L+O(1); positivity and G_H∈{0,1} imply Θ_H=(L+O(1)) Q_H. We deduce

    LIMIT: L²/(S(H)H) Q_H → κ=(log 2)^26/4 >0.           (A)

This is a conditional consequence of the actual weighted theorem, not an assertion that Taylor only proved existence. No uniform upper bound on S(H) was used. Restricting H=2n^6 is immediate. Do not claim this is the first proof of (A); it is an extraction from Taylor's main term.

## 3. Exact invisibility lemma for the existing divisor probes

Let t=a q where q prime does not divide a and a is squarefree with K distinct prime factors r_i. Define z_i=log r_i/L and Z=Σ z_i, Q=log q/L. Suppose F is a fixed function on [0,∞) that is a polynomial of degree <K on [0,Z] and vanishes on [Q,∞). Then

    D_F(t)=Σ_{d|t} μ(d) F(log d/L)
          = Σ_{I⊆[K]}(-1)^|I| F(Σ_{i∈I} z_i) =0.       (B)

Proof: the q-containing divisors vanish by support. Remaining sum is (-1)^K times the K-fold forward finite difference with increments z_i at zero. Each difference lowers the degree of a polynomial by at least one. This identity holds exactly, not merely asymptotically. More generally it suffices that F be polynomial of degree <K separately on [0,Z] and [Q,Q+Z], because the q-containing sum is the same difference based at Q. For F with r continuous derivatives on the first interval, 1≤r≤K, iterative fundamental theorem of calculus gives |D_F|≤2^(K-r) sup|F^(r)| Π_{i=1}^r z_i when the second interval vanishes; same bound added for the second interval if not zero. No assumption that derivatives of nonsmooth F exist globally is made.

For Taylor's witnesses K=26, Z≤52 ell^.002/L→0, Q→1 uniformly. All fixed N156 flat-near-zero cutoffs satisfy (B) for large H. The frozen N27/N116 profile f is affine (1/2-t) near zero because the spline g is compactly supported near 1/2, and f vanishes at and above 0.4999. It also satisfies (B) exactly for every witness eventually. Multiplication by any exterior μ(t), Λ(p), or other finite weight does not undo exact zero. The N116 scalar is thus insensitive to this sector; there is no subtraction estimate for the remaining prime row in this observation. The exact property is stronger than just the N20 small-factor upper bound on the weighted mass.

## 4. Explicit compact-test escape construction

For any fixed η>0, the witnesses in (A) have min prime exponent≤2 ell^.002/L<η eventually. All their normalized mass is therefore outside each fixed macro floor. The rescaled profiles approach (0,...,0,1), which is not the k=1 prime atom in the disjoint-union profile space. Collapsing the zero coordinates would lose the distinction between prime and composite.

We give a precise model compatibility statement, not a model for the full arithmetic sequence. Let M be the N158 canonical parity coupling (PASS-MODEL). For each H sufficiently large choose an abstract 27-coordinate profile e_H with 26 positive distinct coordinates in the prescribed bands' log-exponent intervals (e.g. midpoints in exponent scale divided by L) and last coordinate 1 minus their sum. The last coordinate is positive and tends to one. Define symmetric nonnegative measures

    M_H = M + κ (δ_P⊗δ_{e_H} + δ_{e_H}⊗δ_P).

For every fixed compact-profile source test X (supported at min coordinate≥ρ>0, including the prime atom), and every fixed target rough cutoff R_u or finite marked shell, the added term makes zero contribution for sufficiently large H, because e_H lies outside both supports. All N158 unsigned inequalities on these tests retain exactly the same values eventually. Similarly M_H(X,A_{F,η})=M(X,A_{F,η}) for fixed η eventually. For the unlocalized signed tests A_F of N156, and each such fixed X, the new term vanishes exactly for large H by (B), even without truncation at η. Yet M_H(P,P)=0, while M_H(P,{e_H})≥κ. Thus a moving boundary mass of precisely the size (A) can coexist with the limiting compact-test constraints and zero prime-prime mass. The added mass does not preserve every finite-H progression or every boundary-source constraint, and d_can is a reference density, not the global finite marginal of M. This is an abstract compatibility result only: e_H need not correspond to an actual pair of integers, and a true arithmetic joint distribution has not been constructed. The limits here are H first at fixed support/η, then η↓0; do not replace them with a uniform moving cutoff.

## 5. Decision

Taylor's quantitative odd mass is not the compact macro odd lower bound needed to refute N158. The missing input is parity-sensitive positive mass with all factor exponents bounded below by one fixed positive constant, or a different arithmetic coupling that links escaped and compact sectors. Merely improving the constant in (A), increasing the number of subpower bands, or optimizing N157's artificial exact marginals does not supply this. Keep Taylor's verified source interfaces as candidates for adapting the Type II argument to fixed-power marks, but that adaptation requires a new proof, particularly control of products and spectral returns when band exponents no longer tend to zero. No such extension is claimed. Do not infer a Goldbach lower bound or a universal impossibility result. All three new cards pending independent review; N116 OPEN.

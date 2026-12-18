# SG-MODEL-0158-A — Canonical parity coupling, exact Buchstab–Dickman rows and signed annihilation

Date: 2026-12-14. MODEL-PROOF / PAPER-SELF; independent audit requested. N116 and pointwise sextic Goldbach OPEN. This resolves a **weaker but arithmetic-relevant** question than N157 §5: retain the actual one-variable macro-profile density, all specified half-level rough and marked-shell inequalities of N154, and every N156 localized signed row, but do not impose N154's artificial exact independent rough totals. The prescribed least-factor pushforward of the N154 coupling (and the exact feasibility question of N157 §5) is NOT resolved. No Work/Codex/Lean, no claim of novelty across the literature.

## 1. Model and precise result

Use the canonical profile measure d=d_can of N157 §4: prime atom P with mass 1; for k≥2, positive sorted log-exponents of sum 1 with density dx_1...dx_(k-1)/(x_1...x_k). Equivalently the unordered simplex measure with factor 1/k!. Use k(P)=1; finite least-factor cutoff u has support k≤floor(u). Define

    h(x)=(-1)^(k(x)-1),   v=h d,
    M=d⊗d-v⊗v=(1-h(x)h(y)) d⊗d.

Thus M has density 2 on opposite factor-count parity and 0 on equal parity. It is symmetric, nonnegative, locally finite on compact rough-profile rectangles, and M(P,P)=0. For any finite-mass bounded source test X, define d(X)=∫X dd and v(X)=∫X dv. For nonnegative X, |v(X)|≤d(X). This is a pairing relaxation, not a joint asymptotic law of real reflected integers; d is a prescribed one-variable source reference density, not a finite full marginal of the sigma-finite M.

Let R_u contain the prime atom and all profiles with minimum coordinate ≥1/u, and C_u=R_u\{P}. At boundary equality the composite simplex has zero mass; u≥2 in the sieve statements. Write ω for Buchstab, ρ_D for the Dickman function (not a cutoff parameter), w(u)=uω(u), c(u)=w(u)-1. Then the exact signed rough mass is

    v(R_u)=ρ_D(u-1),                                      (1)
    M(X,R_u)=d(X) w(u)-v(X)ρ_D(u-1).                      (2)

For every bounded nonnegative finite-d-mass X, every u≥2 and 2<a<b<∞, this M satisfies the N154 rough and raw marked-shell bounds

    d(X)V(u)≤M(X,R_u)≤d(X)U(u),
    d(X)J^-(a,b)≤M(X,(a,b])≤d(X)J^+(a,b),

where U(u)=u e^-γ F_lin(u/2), V(u)=u e^-γ f_lin(u/2), and J^± are the raw integrals in N154 §1. These are exactly the specified unsigned inequalities, not all possible higher-level arithmetic restrictions or Chen switching.

For every N156 cutoff F (and more generally any real compactly extended C¹ piecewise cubic cutoff constant near 0 and 1), let A_F=Σ_I(-1)^|I| F(Σ_{i∈I} x_i) on each profile, including k=1. For the N156 family F(0)=1,F(1)=0 so A_F(P)=1. Let A_{F,η} retain only profiles with minimum coordinate>η (retaining P for η<1). Then

    d(A_F)=v(A_F)=0,
    |M(X,A_{F,η})|≪_{F} d(|X|) η^(2-4/π).              (3)

These limits hold simultaneously for the entire cutoff family, with constants allowed to depend on F. No uniformity as ε→0 is asserted. In particular a positive lower bound for PP cannot follow from the listed inequalities and rows alone, even with the true one-variable profile density. The exact strengthened rough totals of N154 are not imposed; (2) quantifies their discrepancy.

## 2. Signed least-factor distribution is exactly Dickman

Temporarily define R_u for 1≤u≤2 as the prime atom only, up to the null endpoint. Put b(u)=v(R_u), W(u)=d(R_u). Both equal 1 on [1,2]. We derive their delay equations directly from the canonical simplex measure.

Mark the unique least coordinate a=1/u (ties in k≥2 have zero coordinate measure). The k! symmetrization becomes (k-1)! after the choice of the least coordinate. In a fixed finite u interval only finitely many k contribute. Differentiation in the lower cutoff is equivalently the disintegration obtained by integrating over a first; |da/du|/a=1/u. Scale the remaining coordinates, whose sum is 1-a, by 1/(1-a). Their new sum is 1 and new minimum bound is a/(1-a)=1/(u-1); their measure scales by (1-a)^-1 (k-2 free coordinates and k-1 denominator factors). This gives the common factor 1/(u-1). The rest may have k-1=1, in which case its measure is the prime atom at coordinate 1. Since h on the full profile is the negative of h on the rest, for a.e. u>2,

    W'(u)=W(u-1)/(u-1),
    b'(u)=-b(u-1)/(u-1).                               (4)

The functions are locally absolutely continuous above 2 and continuous at 2. The unsigned equation gives W(u)=w(u), as already known. Set t=u-1; then b(t+1) satisfies tρ_D'(t)=-ρ_D(t-1) for t>1 and is 1 on [0,1]. Uniqueness by integrating on successive unit intervals proves (1).

For completeness, ρ_D satisfies tρ_D(t)=∫_(t-1)^t ρ_D(s)ds for t≥1: differentiate both sides and use equality at t=1. This implies strict positivity for every finite t≥0 (a first zero would contradict the integral of the preceding positive interval). The DDE implies monotonic decrease for t>1. At integers j≥1, ρ_D(j)≤ρ_D(j-1)/j, hence ρ_D(j)≤1/j!. Thus the departure of (2) from exact rough totals is at most d(|X|)/floor(u-1)! for u≥2, but is nonzero for the prime source at every finite cutoff. This establishes precisely why this construction does not solve the N157 prescribed marginal problem.

## 3. Unsigned sieve bounds: exact identities with the sieve functions

There is a direct way to check every rough and marked shell inequality without making a prime-pair distribution claim. For s≥1,

    e^-γ F_lin(s) = ω(s)+ρ_D(s-1)/s,
    e^-γ f_lin(s) = ω(s)-ρ_D(s-1)/s.                    (5)

Indeed for 1≤s≤2 both equations follow from ω(s)=1/s, ρ_D(s-1)=1 and the sieve initial conditions. Differentiating s times the two proposed functions gives the opposite proposed function at s-1 by (4). This is the linear sieve system for s>2. On 2<s≤3 the upper derivative vanishes, hence F_lin=2 e^γ/s there as well; successive unit intervals yield uniqueness. On 0<s<1 use the standard upper continuation 2 e^γ/s and f_lin=0, not the formula with ρ_D outside its domain. We use the usual monotonicities F_lin nonincreasing, f_lin nondecreasing, which are standard properties of the dimension-one linear sieve functions used in N153/N154.

By |v(X)|≤d(X), (1),(2) and (5),

    d(X) u e^-γ f_lin(u) ≤ M(X,R_u) ≤ d(X) u e^-γ F_lin(u).

These are already the stronger u-parameter bounds (rather than u/2). Since u/2≤u, the required N154 rough inequalities follow. For the marked-shell density, differentiate (2) using (4). The extrema over |v(X)|≤d(X) are

    d(X)[ω(u-1)±ρ_D(u-2)/(u-1)]
      =d(X)e^-γ {f_lin(u-1), F_lin(u-1)}.

Here the minus sign gives f and plus gives F. As u-1≥u/2-1>0 for u>2, monotonicity again gives the raw N154 marked-shell integrand bounds, including 2<u≤4. Integrate over (a,b]. This proves all specified inequalities; no numerical ODE solver needed. In fact the model saturates the stronger full-level one-dimensional sieve envelopes for sources of pure parity, with opposite extrema for the marked derivative. This is a continuous analogue of the classical Selberg/Liouville parity examples; (5) is classical, not a novelty claim.

## 4. The signed test family still vanishes: Laplace proof

Reuse N157 §4 for the Fourier conventions, compact cubic extension, and absolute estimates, including the bound on the |A_F| integral over min≤η. Its hypotheses concern d, not the coupling, so |h|=1 gives the same bound for v. For clarity, let f_ξ(t)=(1-e^(iξt))/t for t>0, continuously extended at zero. For real s>0,

    L(f_ξ)(s)=log((s-iξ)/s),

with the continuous branch from ξ=0. The ordinary and alternating convolution exponentials, both locally uniformly convergent by |f_ξ|≤|ξ|, have Laplace transforms

    L(Σ_(k≥1) f_ξ^{*k}/k!) = exp(L(f_ξ))-1 = -iξ/s,
    L(Σ_(k≥1) (-1)^(k-1) f_ξ^{*k}/k!)
       =1-exp(-L(f_ξ)) = -iξ/(s-iξ).

Transform exchange holds for sufficiently large s by the convolution bounds; uniqueness then proves respectively the functions -iξ and -iξ e^(iξt) for t>0. Evaluating at t=1 gives exactly the unordered simplex integrals for the ordinary and signed measures. The N157 absolute bound 2 exp(B), B≤(4/π) log(2+|ξ|)+O(1), is integrable against |Fhat(ξ)|≪_F(1+|ξ|)^-3. Thus Fourier inversion and Fubini give

    d(A_F)=-F'(0)=0,    v(A_F)=-F'(1)=0.                 (6)

The prime term k=1 is INCLUDED in these sums; omitting it would break the cancellation. The sign convention is h(P)=1, not (-1)^k. With N157's absolute cutoff estimate, and |h|=1, we get

    |d(A_{F,η})|, |v(A_{F,η})| ≪_F η^(2-4/π),
    |M(X,A_{F,η})|≤d(|X|)|d(A_{F,η})|+|v(X)||v(A_{F,η})|.

This proves (3). The same computation applies to finite linear combinations of F and all source tests in the specified class. Also A_F and h A_F are both annihilated, and M(A_F,A_G)=0, by absolute integrability; these are model identities, NOT additional proved arithmetic rows. No limit involving increasing k or ε-dependent Fourier constants was interchanged.

## 5. Quantitative comparison with N153

From (1), v(C_u)=ρ_D(u-1)-1. For Z=M(C8,C9),

    Z=c(8)c(9)-(1-ρ_D(7))(1-ρ_D(8)).

Since 0<ρ_D(7)≤1/5040, 0<ρ_D(8)≤1/40320, N153's independently rerun interval c8c9≤14.1523718241 gives

    Z ≤14.1523718241-1+1/5040+1/40320 < 13.153.

The reviewed sufficient threshold T=c8 U9−V8≥13.3635987449>13.363. Thus this stronger canonical model is still below the threshold by more than 0.210. It is not a model that satisfies Z>T; it shows the existing constraints do not force that sufficient condition. All numeric inequalities here use the inherited reviewed interval, not a new computation of c8,c9 or the linear sieve. `check.py` verifies the rational comparison.

## 6. Implications and strict limitations

- N154 excluded no additional constraints beyond its listed unsigned relaxation. N156 excludes the particular shell-constant rank-one lift having the exact N154 pushforward. N157 supplies an artificial full-profile extension that preserves this pushforward, and leaves its canonical exact feasibility open. N158 differs: it fixes the true one-variable profile measure and satisfies the *actual* unsigned bounds plus all N156 rows, while changing the particular N154 pushforward. Neither N157 §5's exact prescribed conditional means nor all arbitrary-coupling feasibility questions are settled.
- The deviation in rough totals is positive for the prime source at every finite u: M(P,R_u)=w(u)-ρ_D(u-1). It is factorially small when u is large. Hence approximate independence at large rough cutoffs, unless quantified beyond this scale, need not remove this obstruction. Exact independence at a specified cutoff would exclude this particular model but is not a currently proven arithmetic input.
- A genuine parity-sensitive new condition that would exclude this model is any normalized positive lower bound on prime–odd-factor macroscopic pairs, e.g. for some fixed u and δ>0,

    liminf_(H=2n^6→∞) L²/(SH) # {p+t=H: p prime, t squarefree,
                         P^-(t)>H^(1/u), Ω(t) odd} ≥ δ.

  In the model the prime atom has h=+1 and every odd-k profile has h=+1, so this mass is identically zero. This proposed new arithmetic input does not follow from the note, and even proving it would not on its own force prime–prime mass. A mere existence theorem for fixed odd Ω, or an unweighted whole-integer Chowla o(H), does not necessarily contradict a normalized compact-profile model: quantitative H/log²H mass and macroscopic support must be checked. The latter scope distinction is essential.
- No model result rules out Dirichlet GRH or the sextic arithmetic structure, and the model does not implement all arithmetic congruences or the N152–N155 signed remainder. Do not infer a logical independence theorem for the actual Goldbach conjecture. Main/N116 OPEN. Prefer looking for parity-sensitive quantitative arithmetic constraints over continued synthetic exact-pushforward optimization, unless that stronger exact rough information can itself be proved.

## 7. Source checks and dependency record

Read N157_hidden_pro[内部编号略].md in full and checked current Library listing: no N156/N157 independent review yet surfaced. N154's unsigned inequalities inherit the 2026-12-14 13:12:47 review. N157 §4 is PAPER-SELF; used its absolute estimates explicitly and retained its status. This note's finite checks do not verify analytic integral convergence or sieve function identities. Classical Buchstab/Dickman delay equations and linear sieve monotonicities; N157 §4 (absolute estimate and Fourier conventions); N153 reviewed numerical intervals (quantitative comparison only).

Actual recent web search over 60 days: Borros Arneth, Prime Factor Marking and Signed Correlations in Binary Goldbach (Nov 12, SSRN 7701112); A Coupled Sieve and Correlation Approach (Oct 22, Zenodo 23568986); Directed Buchstab Quadrature (Dec 7, Hexagon 2612.00670v1); Taylor (Dec 10, Hexagon 2612.00982v1). Search abstracts only for Taylor; the abstract's fixed Ω=27 existence claim does not supply the quantitative compact-profile lower bound needed here. Its actual formal theorem, dependencies, and stronger intermediate estimates remain to be checked before import. Classic comparison: Kevin Ford linear sieve notes https://ford126.web.illinois.edu/Sieve_methods_notes_part6.pdf ; search result only, not a full audit of notes. No new recent external theorem imported.

Actually read live CGandGameEngineLearner/goldbach-proofs `research/gaps.json`, blob 805593cfb584dc81c2bf0717b61cd744f3c6df86 (1453 entries), filtered odd-factor/rough/parity candidate entries. No directly applicable verified quantitative compact-profile odd lower bound identified by this targeted search; not a full theorem/proof audit. Prior registry and N157's exact feasibility criterion preserved. No Work, Codex or platform submission.

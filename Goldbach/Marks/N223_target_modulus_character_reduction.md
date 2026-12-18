# N223 — Exact target-modulus multiplicative spectrum of the super-half separator
2026-12-15. PAPER-CONDITIONAL on Dirichlet GRH and standard character explicit-formula/Perron and one-dimensional upper-sieve inputs. N222's actual Q remains OPEN, N116/N195 OPEN. No Work/Codex, Lean, independent audit, or archive merge. Not a priority claim.

## 0. Scope and source checks
Read N222_multimark_and_canonical_separator.md in full from Library. Targeted Library search for earlier target-modulus multiplicative Fourier, character projections and rough marks surfaced N218, N136, N119, and N213/sixth_power_conductor (different moduli or objectives); not exhaustive. Recovered N158's signed Dickman mass identity (section 2) from Library; its elementary delay equation is also summarized below. Recent-60-day actual public search: https://www.goldbach.tech/ (six open Type-II x Type-II tasks in index); https://hexagonmath.org/2612.00985v1 (actual abstract read, titled *Möbius and Liouville on prime complements in arithmetic progressions*, 10 Dec, stronger claims have additional determinant/affine inputs); https://zenodo.org/records/23504447 (fixed-target parity-separation). Older related Banks–Shparlinski, https://doi.org/10.1093/qmath/haaf049 (abstract only); not an input. No external new theorem imported. The standard GRH shifted logarithmic-derivative bound is stated explicitly in section 2 and is the main external analytic dependency to audit. All statements here hold for every even H, not specifically sixth powers.

## 1. Exact unit-group convolution
Write H=2n0^6 for the application, L=log H, S=S(H), z=H^rho, 0<rho<.01 fixed. Let I=[H^.30,H^.31], J=[H^.33,H^.34], and R_z(n)=1_{P^-(n)>z}, with R_z(1)=1. On G=(Z/HZ)^*, represented by 1<=n<H, set
  a(n)=1_{2<=n<=H-2} R_z(n) sum_{p prime in I,q prime in J,pq|n} 1,
  b(n)=1_{2<=n<=H-2} R_z(n) mu(n).
Since bands are disjoint and both above z, a(n) equals the coefficient of the product of their prime polynomials with the rough integer sequence (n=pqj), for n in this interval. No squarefree condition on a is introduced. The b sequence is signed squarefree. Put A(chi)=sum_{n in G} a(n)chi(n), B(chi)=sum_{n in G} b(n)chi(n). For u in G, define
  Q_u = (rho L^2/(S H)) sum_{m,t in G, t=-u m mod H} a(m)b(t).
With N=rho L^2/(SH), exact character orthogonality gives
  Q_u = N/phi(H) sum_{chi mod H} chi(-u) A(chi) overline(B(chi)).   (1)
Since m,t are in [2,H-2], t=-m mod H is precisely m+t=H. Q_1 is exactly N222's separator (taking the same harmless endpoints 1<m,t<H-1); no averaging or model replacement at this step. For u !=1 the congruence is not the original additive equality, a crucial restriction.

## 2. GRH square-root prefix for exact rough weights
**Lemma.** For fixed rho>0 and every eta>0, uniformly for all nonprincipal characters mod H,
  |A(chi)|+|B(chi)| <<_{rho,eta} H^(1/2+eta).                    (2)
No claim of a square-root bound for principal rough sums, or uniformity in moving rho. Proof details follow to avoid incorrectly using a GRH bound for ordinary mu after rough truncation.

Standard Dirichlet GRH input: for a nonprincipal chi mod H, on .5+delta<=Re w<=2 (fixed delta>0),
  |L'/L(w,chi)| <<_delta log(H(2+|Im w|)),
up to increasing the implied logarithmic power without changing the proof. For primitive chi this follows from the usual local-zero partial fraction formula and zero counting: all nontrivial zeros have Re=.5, so each term with |Im w-gamma|<=1 has denominator >=delta, and there are O(log(H(2+|Im w|))) of them; the remaining term is logarithmic. There is no principal pole. Induction from primitive conductor adds deleted Euler terms bounded by sum_{p|H} log p/(p^(1/2+delta)-1)=O_delta(log H). This is an explicitly inherited standard analytic input, not a new L-function theorem.

Apply truncated Perron to -L'/L(s+iv,chi) from c=2 to c'=.5+delta, at half-integer cutoff X+1/2, X<=H, for real |v|<=H^C with C fixed. Use height T=H^(C+10). At c=2 the series has coefficients of modulus <=Lambda(n); the usual Perron truncation error is O(H^3/T) since min(1,1/(T|log((X+1/2)/n)|))<<H/T and sum Lambda(n)n^-2<infinity. No poles crossed. Horizontal integrals are O_delta,C(H^2 log^O(1) H/T); vertical integral O_delta,C(X^(.5+delta) log^O(1) H) (for X>=1). Subtracting prime powers costs O(sqrt(X) log^2 H), independently of v. Partial summation removes log p. Thus uniformly on prefixes and |v|<=H^C,
  sum_{p<=X} chi(p)p^(-iv) <<_delta,C X^(.5+delta) log^O(1) H.
Another partial summation gives, for any prime interval contained in [2,H], and .5+2delta<=Re s<=2, |Im s|<=H^C,
  |sum_{p in interval} chi(p)p^(-s)| <<_delta,C log^O(1) H.     (3)
This controls imaginary twists through the shifted logarithmic derivative, NOT by a factor |v| from naive partial summation of the untwisted prime sum.

Let K=floor(1/rho). Use a formal variable w, take coefficients through degree K of
  F_+(s,w)=prod_{z<p<=H} (1-w chi(p)p^(-s))^(-1),
  F_-(s,w)=prod_{z<p<=H} (1-w chi(p)p^(-s)).
Let F_±(s) be the sum of these coefficients. They are finite Dirichlet polynomials. For n<=H the coefficient (with the character factored in) is R_z(n) or R_z(n)mu(n) respectively: Omega(n)<=K on the rough set. For n>H coefficients are still bounded by 1 in modulus. The formal logarithms through degree K are respectively sum_{j=1}^K w^j P_j(s)/j and its negative, with P_j(s)=sum_{z<p<=H} chi(p)^j p^(-js). The j=1 term satisfies (3); j>=2 is absolutely bounded by sum_{n>=2} n^(-1-4delta) for Re s>=.5+2delta. Hence every coefficient through K, and F_±(s), is bounded by log^O_rho(1) H on the strip (constants depend on delta,C,rho). No absolute bound on an untruncated product for arbitrary w is needed.

For B use F_-(s), and for A use P_I(s)P_J(s)F_+(s), where P_I,P_J are the two prime polynomials. The latter coefficients are bounded by (K+2)^2 at all n (there are at most K+2 prime factors with multiplicity). For n<=H the coefficients are exactly the desired marked rough counts, including repeated primes in j. All chi(n) vanish automatically on nonunits. Both polynomials obey the same polylog bound on the strip by (3). Apply Perron to the finite polynomial at H-3/2 (floor H-2), shift c=2 to .5+2delta at height H^10; no poles crossed. Truncation error O_rho(H^3/T) by coefficient bounds, and the horizontal integral is negligible. Excluding n=1 costs at most 1. Vertical integral is O(H^(.5+2delta)log^O_rho(1) H). Choose 2delta<eta. This proves (2), conditional on the standard GRH log derivative estimate and classical Perron. In particular the use of two prime marks does not require GRH for a new multiple Dirichlet series. This proof is for fixed rho; none of its constants are asserted uniform as rho->0.

## 3. Principal term is factorially small in the ordered rough limit
Put Q_pr=N A(chi0) B(chi0)/phi(H). First A(chi0) << H/(rho L) with an absolute constant for sufficiently small fixed rho and all sufficiently large H: for each p,q in the bands the cofactor j<=H/(pq) is z-rough, with H/(pq)>=H^.35; the classical one-dimensional upper sieve gives O(H/(pq log z)), uniformly because rho<.01. Sum reciprocal primes over the two fixed bands using Mertens; unit/end restrictions only reduce the count.

For B(chi0), the ordinary one-variable rough signed count has, at fixed rho,
  (L/H) B(chi0) -> -D(1/rho-1),                              (4)
where D is Dickman. Here is a direct justification of the arithmetic-to-one-variable-profile step, not a two-variable arithmetic asymptotic. Write the mu sum as a finite alternating sum of distinct prime products >z with k<=K factors, plus n=1 (negligible). Dropping unit restriction costs O_rho(H/z+1): at most 1/rho primes dividing H exceed z, and a rough common divisor must contain one of them. Endpoints cost O(1). Repeated primes in ordered tuples cost O_rho(H/z) by sum_{p>z} H/p^2, since k! bounds their representations. For k=1 use PNT directly. For k>=2 fix the first k-1 primes, d their product <=H/z, count final primes using pi(H/d)-pi(z). PNT uniformly for H/d>=z gives main term H/(d L(1-log_H d)). The sum of pi(z) over the allowed tuples is O_rho(H/L^2): the count of ordered (k-1)-tuples with product <=H/z is O_rho(H/(z L)), by fixing k-2 primes and applying the prime upper bound to the last (whose upper endpoint is >=z), and using bounded reciprocal prime sums at fixed rho. For k-1=1 the same estimate is just PNT upper bound. Mertens and product weak convergence of reciprocal prime measures on [rho,1] then give the limit of (L/H) times the ordered k-tuple count as
  integral_{u_i>=rho, sum_{i<k}u_i<=1-rho} du_1...du_{k-1}/[(1-sum_{i<k}u_i) prod_{i<k}u_i].
The integrand is bounded at fixed rho and the domain boundary has zero Lebesgue measure. Divide by k! to obtain canonical d_rho layer mass. This includes possible degenerate boundary at k*rho=1, which contributes zero for k>=2. Thus the signed limit is int (-1)^k dd_rho. N158's elementary signed least-factor delay identity gives -D(1/rho-1): with u=1/rho and h=(-1)^(k-1), c(u)=int h dd_(1/u) has c=1 on 1<=u<=2 and c'(u)=-c(u-1)/(u-1) for u>2. Mark the least factor 1/u and scale the remainder (total 1-1/u) to verify the equation; uniqueness by integration over unit intervals yields c(u)=D(u-1). This is a one-variable PNT result, not an assumption that the actual reflected pair has the canonical joint law.

For even H, H/(S phi(H)) <=1/C2 where C2=prod_{p>2}(1-1/(p-1)^2)>0: expand H/phi(H) and S=2 C2 prod_{p|H,p>2}(p-1)/(p-2). Therefore
  limsup_H |Q_pr| << D(1/rho-1),                              (5)
with absolute implied constant for sufficiently small rho. This tends to zero faster than any fixed power of rho. For fixed rho this is not a zero limit. Incorrectly applying square-root GRH to B(chi0) with the moving power rough cutoff would lose this genuine main term.

## 4. Removal of sparse character families, including low conductors
For any fixed delta>0, let E_H be any set of nonprincipal chars with #E_H<=H^(1-delta+o(1)). From (1),(2) and phi(H)=H^(1-o(1)),
  sup_u |N/phi(H) sum_{chi in E_H} chi(-u) A(chi) conj(B(chi))|
     <<_{rho,delta} H^(-delta+o(1)).                          (6)
Here H^o(1) follows because eta in (2) is arbitrary at fixed rho. Equivalently an explicit H^(-delta/2) bound holds for all sufficiently large H with small fixed eta. S is bounded below. In particular all nonprincipal chars with conductor <=H^(1-delta) are negligible, since their number is <=sum_{d|H,d<=H^(1-delta)} phi(d)<=H^(1-delta+o(1)). For every fixed positive integer r, the same applies if cond(chi^r)<=H^(1-delta), excluding chi0. Indeed the homomorphism chi->chi^r has fibers of cardinality <=r^(omega(H)+1)=H^o(1) (odd prime-power unit groups cyclic; 2-power group has at most two generators). This includes r=6. It is a theorem for arbitrary even H; not a special sixth-power gain. At u=1 the target is thereby reduced, in the ordered H then rho limits, to a high-conductor aggregate, not shown small. No claim that each such character is individually large.

## 5. Multiplicative average, including sixth-power shifts
Orthogonality on G applied to (1) yields the exact variance identity
  (1/phi(H)) sum_{u in G} |Q_u-Q_pr|^2
    = N^2/phi(H)^2 sum_{chi != chi0} |A(chi) B(chi)|^2.
By (2), uniformly at fixed rho, this is <= H^(-1+o(1)). More explicitly for every eta>0 it is O_{rho,eta}(H^(-1+eta)). For fixed threshold tau>0 the number of u with |Q_u-Q_pr|>=tau is O_{rho,eta,tau}(H^eta) for every eta>0. For the subgroup G^6 of sixth powers, its index is |ker(u->u^6)|<=6^(omega(H)+1)=H^o(1). The average of the nonnegative squared deviations over G^6 is at most the full-group mean times that index, and hence also H^(-1+o(1)). Equivalently averaging over b in G with u=b^6 gives the same bound because fibers have equal size. These conclusions involve multiplicative congruence shifts, not additive averaging over even targets. In particular the element u=1 may be exceptional for every H=2 n0^6. Even a singleton exceptional set is compatible with this variance bound. No pointwise cancellation inferred.

A precise sufficient new task is to control the aggregate at u=1 of the nonprincipal spectral coefficients above the sixth-power conductor cut:
  N/phi(H) sum_{chi != chi0, cond(chi^6)>H^(1-delta)} chi(-1) A(chi) conj(B(chi)).
Need its limsup absolute value to tend to zero as rho down to zero, for some fixed delta>0. Existing GRH pointwise bounds control each normalized term by H^(-1+o(1)); there are up to H terms, so triangle inequality yields only H^o(1). Parseval gives a sparse exceptional set of multiplicative shifts, not exclusion of u=1. Thus the actual super-half signed separator remains OPEN. New input would have to exploit the phase correlation in the dense high-conductor spectrum or the distinguished reflection. This is not a proof of the N116 threshold or of equivalence to zeta-zero pair correlation.

## 6. Reproducibility / limitations
The companion Python script checks exact finite group convolution, low-modulus projection by unit fibers, and restriction of variance to sixth powers with rational arithmetic, plus the principal singular-series factor algebra and exponent budget. These checks do not verify GRH, Perron, PNT, sieve, or asymptotic statements. All analytic arguments await independent audit. No archive merge performed. Do not optimize the cutoff delta or infer a new pointwise theorem from the multiplicative average.

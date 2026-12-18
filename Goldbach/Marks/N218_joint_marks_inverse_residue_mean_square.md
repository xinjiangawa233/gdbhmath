# N218 — Inverse-residue character mean square for joint rough divisor marks
2026-12-15. PAPER-CONDITIONAL (Dirichlet GRH, classical dimension-two fundamental lemma of sieve). Independent review pending. No Lean, Work/Codex, submission, or archive merge. N116 and N195 OPEN. Applies to all even H; no sextic-specific gain.

## 0. Inputs and novelty scope
Read full N217_joint_rough_marked_sieve.md (Library [内部编号略]). Its statement, GRH prefix input, exact rough mask, sieve hypotheses and harmonic majorant are inherited. Search Library for inverse residue mean square and joint rough marks returned N208 (different prime-cofactor operator) and N217; not an exhaustive priority check. Actual web searches of the recent 60-day literature and research desk: https://www.goldbach.tech/ (search index reported six Type-II x Type-II open targets); https://zenodo.org/records/23504447 (fixed target parity separation remains an explicit research goal); https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/ (fundamental lemma). Only search results inspected, no new external analytic theorem adopted. This is a new improvement of the N217 interface, not a claim of originality of classical character orthogonality or sieving.

## 1. Statement
H even, L=log H, S=S(H) the Goldbach singular series; fix alpha,beta>=0, sigma>0 with
  alpha+beta+2sigma<1, beta+sigma<1/2.
Fix rho>0 sufficiently small relative to sigma and let z=H^rho, D=H^alpha, E=H^beta, S0=H^sigma (S0 denotes sieve level, not singular series). Let R_z(m)=1_{min(P^-(m),P^-(H-m))>z}. All d,e marks squarefree, P^-(de)>z, gcd(d,e)=gcd(de,H)=1, d<=D,e<=E. The mark 1 is allowed. Arbitrary coefficients a_{d,e} of modulus at most one can depend on H, rho and the joint pair (d,e), but not m. Define
  T=(L^2/(S H)) sum_{1<m<H-1,(m,H)=1} mu(m) R_z(m) sum_{d|m,e|H-m} a_{d,e}.
Then uniformly in all such coefficients,
  limsup_{H->infty}|T| <= C rho^-4 exp(-c sigma/rho).
Consequently the iterated limit rho down to zero is zero. Constants c,C are from the dimension-2 sieve and harmonic rough reciprocal bounds. All power-saving errors below can depend on the fixed exponents and rho. No zero limit for fixed rho, no two-sign theorem.

More explicitly, choose fixed kappa>0 with beta+sigma+kappa/2<1/2 and K=ceil(H^kappa). The new signed sieve expansion bound before normalization is
  H^(1/2+sigma+o(1)) (sqrt(D E)+E sqrt(K)),
instead of N217's H^(1/2+alpha/2+beta+sigma+o(1)). The complete unnormalized error also includes O(H^(1-kappa+o(1))+H^(alpha+beta+o(1))+H^(alpha+beta+sigma+o(1))) and O_rho(H/z+1). All are power-saving under the displayed hypotheses.

## 2. Preparatory replacements on the exact rough mask
On doubly z-rough rows the number of squarefree divisors of either slot is at most 2^(1/rho). Dropping gcd(m,H)=1 incurs O_rho(H/z+1): a common prime p|H must exceed z, at most 1/rho such primes exist. Marks still retain gcd(de,H)=gcd(d,e)=1. Restore the mask only on the original exact rough sum; do not remove this condition on an unsigned sieve error by pretending the sieve envelope is exact.
For each d|m, write m=dn. If gcd(d,n)=1, mu(m)=mu(d)mu(n) exactly. Otherwise p^2|m for a prime p>z on the rough mask. The number of such m is at most sum_{z<p<=sqrt H} floor(H/p^2) <= H/(z-1). Including all marks, replacing mu(m) by mu(d)mu(n) costs O_rho(H/z) in the full exact rough sum. This is critical: the character sum below has no dependence on d through excluded Euler factors. No replacement made on a sieve surrogate prior to bounding its error.

## 3. Freeze variable prefix lengths
Partition d into dyadic ranges D0<=d<2D0 with D0<=D. Split each such range into at most K+1 consecutive blocks of length <=D0/K+1 (if D0<K use singleton blocks). For a block with largest d=dmax, replace n<=(H-2)/d by n<=X_b=floor((H-2)/dmax). On singleton blocks no error. On others the missing interval of n has length O(H/(D0 K)+1). For each d,e, n is in one residue class H*inverse(d) mod e. Ignoring roughness and signs, the change is <=O(H/(D0 K e)+1) per d,e (floor error absorbed). Sum over d,e and dyadic ranges: O(H L^2/K+D E L). The lower restriction m>1 excludes at most one n for d=1; treating it as an additional O(E) error is enough. No GRH estimate for arbitrary short intervals is asserted; only fixed prefixes are used. X_b<=H/D0. Signed coefficients remain independent of n.

## 4. Fundamental lemma envelope
As N217, let nu(p)=1 if p|H, 2 otherwise; p=2 divides H. Let lambda^-,lambda^+ be upper/lower combinatorial sieve weights of dimension 2 supported on squarefree s|P(z), s<=S0, |lambda_s|<=1, with pointwise Lw<=R_z<=U and weighted gap O(V(z)exp(-c sigma/rho)), V(z)=prod_{p<=z}(1-nu(p)/p)<<S/(rho L)^2. As d,e rough, (s,de)=1. For each fixed d,e block the unsigned gap on n<=X_b, dn=H mod e, is at most
  C X_b/e V(z)exp(-c sigma/rho)+H^(sigma+o(1)),
by CRT root count nu(s) and one O(1) endpoint error per class. Bound X_b<=H/d. Because |mu(d)mu(n)|<=1, the exact rough signed sum differs from its U-envelope signed sum by at most this unsigned gap. After summing over d,e the normalized main error is O(rho^-4 exp(-c sigma/rho)), using N217's sum_{rough d<=D}1/d<<1/rho, and the unnormalized endpoint error is H^(alpha+beta+sigma+o(1)). No assumption of independence between mu and the sieve error.

## 5. GRH mean square for inverse residues (new)
Fix a dyadic D0, e, s. Put q=e s. CRT gives nu(s) residue classes a mod q of m with m=H mod e and m=0 or H mod each prime in s. The class a depends on e,s,H, NOT on d. Since (e,H)=1, g=gcd(a,q) divides s, and q'=q/g>=e. For d coprime q, n= a inverse(d) mod q. Write n=g v; the new class of v is (a/g) inverse(d) mod q', a unit residue. If q'=1 use the one-element group, including a=0 if appropriate. Since g squarefree, mu(gv)=mu(g)mu(v)1_{(v,g)=1}. Thus the prefix is a constant mu(g) times the AP sum
  B_b(c)=sum_{v<=X_b/g, v=c mod q'} mu(v) 1_{(v,g)=1}.
N217's standard Dirichlet GRH input, for each character chi mod q', bounds the corresponding character sum by (X_b/g)^(1/2) H^o(1) (if X_b/g<1 the sum is zero). Orthogonality over all characters, including imprimitive and principal, yields
  sum_{c in U(q')} |B_b(c)|^2 = (1/phi(q')) sum_chi |sum_{v<=X_b/g} mu(v)chi(v)1_(v,g)=1|^2 <= (X_b/g) H^o(1).
The inverse map d -> (a/g) inverse(d) mod q' is a bijection on U(q'). Over any block of d of length Y_b<=O(D0/K+1), each residue occurs at most O(1+Y_b/q') <= O(1+Y_b/e) times. Only d coprime q are used, so removing roughness or the squarefree restriction for this upper bound cannot decrease the available bound. Cauchy gives, with n_b the number of admissible d in that block,
  sum_{d in b} |B_b((a/g) inverse(d))| <= H^o(1) sqrt(n_b (1+Y_b/e) H/D0).
Sum over blocks by Cauchy, using sum n_b<=O(D0), sum Y_b<=O(D0+K) (actual singleton lengths included), #blocks<=O(K). This gives
  sum_{d in dyadic} |prefix_d| <= H^(1/2+o(1)) sqrt(K+D0/e).
The factor mu(d) and arbitrary a_{d,e} of modulus <=1 do not affect this estimate; there is no separability requirement. Each of the nu(s) CRT roots obeys the same bound. For s<=S0, sum nu(s)<=sum 2^omega(s)<=S0 H^o(1). Finally sum_{e<=E} sqrt(K+D0/e) <= E sqrt(K)+2 sqrt(D0 E), and sum O(L) dyadic ranges. This proves the bound in Section 1.

## 6. Exponent audit and application
The signed terms have exponents 1/2+sigma+(alpha+beta)/2 and 1/2+sigma+beta+kappa/2. Both <1 by the new conditions and choice of kappa. Unsigned endpoint exponent alpha+beta+sigma<1. Freezing errors have exponents 1-kappa and alpha+beta<1. Exact-mask replacements cost H^(1-rho) times a rho-dependent constant. Normalization L^2/(S H) makes all power errors o(1) for fixed rho. Main envelope error is unchanged from N217. QED conditional on its classical sieve and GRH prefix inputs.
For alpha=.4999 and any fixed beta<.5, choose sufficiently small positive sigma and kappa. Example alpha=.4999,beta=.499,sigma=.0002,kappa=.0002 gives signed exponents .99965 and .9993, unsigned .9991, freezing .9998. For alpha=.4999 N217 permits only beta+sigma<.25005. This is a genuine enlarged rectangle for arbitrary joint coefficients on the real rough rows.
Application to the original central shell: for any fixed delta>0 and alpha=.4999, the portion e<=H^(1/2-delta) with arbitrary bounded joint marks can be removed in the iterated rough limit. This does NOT by itself remove the entire shrinking central region e~sqrt H, nor the upper flank e>sqrt H. N217 and older Balanced already remove various unmarked/subcritical portions; do not count the overlap as a new N116 result. Complementary divisors on the upper flank introduce mu(H-m) for squarefree t and hence a second genuine sign. Neither the character mean square here nor this replacement controls it. The strip of fixed positive exponents near and above 1/2 remains an OPEN target. This is an expanded one-sign transfer lemma, not an estimate of N195 variance or N116's final scalar.

## 7. What remains (including unification)
The same technique also works for reflected pairs with a translated target so long as the roots and mark coprimalities used above hold. No use of H=2n^6 is made. The method has identified a further elementary error-loss mechanism: summing pointwise prefix bounds was artificial; character orthogonality recovers the loss. This gives a useful control case for distinguishing removable technical loss from the actual two-sign obstacle. It does not prove that different research routes share an intrinsic common obstruction, and does not verify the group member's Shannon or zero classification claims. Keep the two-sign, near-root / super-root correlation as the next genuine target rather than optimizing sigma.

Finite check script verifies inverse-residue CRT, exact mu splitting on coprime pairs and power-budget inequalities. Finite diagnostics are not evidence for the analytic GRH prefix estimate or sieve fundamental lemma. Independent paper audit needed.

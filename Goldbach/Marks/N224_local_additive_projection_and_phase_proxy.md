# N224 — Local additive projection at sixth-power targets, and a real-mark spectral proxy
2026-12-15. PAPER-CONDITIONAL on the N223 GRH rough-character lemma and its one-variable principal estimates; finite algebra unconditional. N222 actual Q, N116 and N195 OPEN. No Work/Codex, Lean, independent audit, repository or Library mutation. No claim of priority.

## 0. Inputs and scope
Read the complete N223_target_modulus_character_reduction.md. Its finite Euler-polynomial GRH proof appears consistent on paper: the first prime power sum is controlled by shifted log derivative, powers j>=2 absolutely on Re s>1/2, nonprincipal only. No independent audit of analytic inputs. Read the earlier N222 in preceding turn; use the same true arithmetic arrays. Targeted Library search for additive conditional projections and reflected proxies returned N223 and a different cell decomposition, not an exhaustive search. Actual recent-60-day web search: https://www.goldbach.tech/ (six open Type-II x Type-II targets), https://www.goldbach.tech/?lang=en (single-target parity-capacity target), https://www.preprints.org/manuscript/202610.3061 (boundary correlations); no new theorem adopted. The relevant new result is a uniform average on ADDITIVE residue classes of cyclic or ordinary sums with the original weights, rather than another conductor cutoff.

## 1. Definitions
H=2n^6, L=log H, S=S(H), z=H^rho, fixed 0<rho<.01. N=rho L^2/(SH). G=(Z/HZ)^*, represented by [1,H-1]. Define a(m)=1_{2<=m<=H-2}1_{P^-(m)>z} sum_{p|m,q|m}1 over primes p in [H^.30,H^.31], q in [H^.33,H^.34]; b(t)=1_{2<=t<=H-2}1_{P^-(t)>z}mu(t). Let A(chi)=sum a(m)chi(m), B(chi)=sum b(t)chi(t); A0,B0 are principal values, Qpr=N A0 B0/phi(H). N223 proves for each eta>0 uniformly nonprincipal |A|+|B|<<_{rho,eta}H^(1/2+eta); A0<<H/(rho L) and (L/H)B0 -> -Dickman(1/rho-1); hence limsup_H |Qpr|<<Dickman(1/rho-1) with an absolute constant. The actual Q=N sum a(m)b(H-m) is unchanged.

## 2. Uniform additive residue projection
For D|H and a residue s mod D, define
  M_D(s) = N phi(D)/phi(H) sum_{m,t in G; m+t=s mod D} a(m)b(t).
Then for any fixed rho and any eta>0, uniformly in D|H and s,
  M_D(s) = Qpr K_D(s)/phi(D) + O_{rho,eta}(H^eta sqrt(D/H)),
where K_D(s)=#{r in U_D: s-r in U_D}. For s=0 mod D the error improves to O_{rho,eta}(H^eta D/H). The same stronger bound holds when every prime dividing D divides s. D=1 uses the trivial group. Here and below errors are at fixed rho, not uniform as rho goes to zero.

Proof. The unit reduction G->U_D is surjective (CRT and prime-power lifting) with equal fibers. Define a_D(r), b_D(r) as sums of a,b over the fiber of r; extend by zero on nonunits of Z/DZ. Characters mod D pull back to characters mod H, preserving nonprincipality by surjectivity. Subtract the constant A0/phi(D), B0/phi(D) on units, defining e_a,e_b, zero on nonunits. Finite character orthogonality gives
  sum_{r in U_D}|e_a(r)|^2 = 1/phi(D) sum_{psi != 1 mod D}|A(psi lifted)|^2 <= H^(1+o(1)),
and the identical estimate for e_b. Here H^o(1) is shorthand for every positive exponent loss at fixed rho. No independence assumption.
Expand sum_r a_D(r)b_D(s-r) as the product constant K_D(s) A0 B0/phi(D)^2, two cross terms, and sum_r e_a(r)e_b(s-r). The last has modulus <= ||e_a||_2 ||e_b||_2 <= H^(1+o(1)) because r->s-r permutes ALL residues and the zero extensions remove nonunits. Cross terms are at most (|A0|+|B0|) sqrt(K_D(s))/phi(D) H^(1/2+o(1)) <= H^(3/2+o(1))/sqrt(phi(D)), using bounded a,b. On multiplying by N phi(D)/phi(H), phi(H)=H^(1-o(1)), S bounded below and phi(D)<=D, the errors become O(H^o(1)(D/H+sqrt(D/H))). The main is exactly Qpr K_D(s)/phi(D). If every prime p|D divides s then r->s-r permutes U_D itself, so both cross terms vanish by the exact zero sums of e_a,e_b. This proves the improved bound. CRT gives K_D(s)/phi(D)=prod_{p|D,p not|s}(p-2)/(p-1), with empty product 1, including p=2 (zero for odd s). For every fixed delta>0 and D<=H^(1-delta) the errors tend to zero uniformly in s; the remaining principal term is factorially small in the ordered rough limit. This conclusion follows from N223 but is not a claim of pointwise signed cancellation.

## 3. Specialization to actual additive targets spaced by 2n^5
Let D=2n^5, so phi(D)/phi(H)=1/n exactly. Define Qadd(r)=N sum_{m,t in G, m+t=r} a(m)b(t), for 2<=r<=2H-2 (weights have smaller true support). Then
  M_D(s) = (1/n) sum_{r=2..2H-2; r=s mod D} Qadd(r).
For s=0 (and any s divisible by rad(D)),
  (1/n) sum_{r=s mod D} Qadd(r) = Qpr + O(H^(-1/6+o(1))).
For general s,
  (1/n) sum_{r=s mod D} Qadd(r) = Qpr prod_{p|D,p not|s}(p-2)/(p-1) + O(H^(-1/12+o(1))).
In particular the sum at s=0 contains r=H, but also ~2n other targets. The normalizing factor 1/n is the exact unit-fiber factor, NOT 1/(number of additive targets). No weight is recomputed at r: z, bands, coprimality, and S all stay frozen at H. Alternatively cyclic addition mod H groups the two ordinary targets in each residue; there are precisely n cyclic residue classes s+jD. Thus this is an average of true weighted additive correlations, not an average of the original N222 Q evaluated separately at distinct H. No inference for Qadd(H). More generally D=2n^k, fixed 1<=k<=5, gives H^(-(6-k)/6+o(1)) error in the zero class and H^(-(6-k)/12+o(1)) in all classes. These exponents depend only on the modulus tower, not cancellation specific to sixth powers.

For the exact group connection let K=ker(G->U_D), and Q_u=N sum_{m in G}a(m)b(-um mod H), as N223. Then (1/|K|)sum_{u in K}Q_u=M_D(0), because every unit pair with m+t=0 mod D determines exactly one u=-t/m in K. More generally coset u=v mod D gives t+vm=0 mod D. This is the precise local character projection, not replacement of u=1 by a typical shift. All such projections omit the fine phase.

## 4. A proxy using the actual marked array (a limitation, not an arithmetic counterexample)
N223's single-character bounds and multiplicative-shift variance cannot by themselves exclude an exceptional point at u=1, even if the unsigned marked array a is EXACTLY the arithmetic array above and the principal value B0 is prescribed. Construct a real bounded surrogate for b, not claimed to be Mobius or rough-supported.

First a(m)<=9 (each marked prime has exponent >=.30, so <=3 distinct such primes in either band), and A0>=c H/L for sufficiently large H with absolute c>0. Indeed choose p,q in their respective bands, both coprime H; choose a third prime r between H/(2pq) and 3H/(4pq), coprime H. The last interval has lower endpoint >=H^.35/2, hence r is distinct from p,q and above z. Its prime count is >=c H/(pq L) uniformly by PNT; removal of primes dividing H costs O(log H), negligible. All products lie in [H/2,3H/4], are rough, and are counted by a; different triples give different products since r lies outside both bands. Removing p or q dividing H costs o(1) in reciprocal sums. Mertens gives positive limits log(.31/.30) and log(.34/.33). Summing proves the lower bound. N223 upper bound yields A0/phi(H)=o(1) for fixed rho (using H/phi(H)<<log log H). Thus with abar=A0/phi(H), V=sum_{m in G}(a(m)-abar)^2=sum a^2-A0^2/phi(H)>= A0(1-abar)>=cH/(2L), as a is a nonnegative integer. In particular V>0 eventually.

Let beta=B0/phi(H) and c_H=1/(N V). Define
  b_+(t)=beta+c_H(a(-t mod H)-abar),
  b_-(t)=beta-c_H(a(-t mod H)-abar).
Then both have exact principal total B0, and |b_±|<=1 for all sufficiently large H at fixed rho: c_H<< S/(rho L)=o(1), S<<log log H, and beta=o(1) by N223. Both even have l1 norm <= |B0|+2c_H A0, which is O_rho(H/L) using S<<log log H and c_H A0<=O(SH/(rho L^2)) from V>=A0/2. For each nonprincipal chi,
  B_±(chi)=± c_H chi(-1) A(chi).
Hence the two proxies obey the N223 nonprincipal GRH-size bound, sparse-conductor disappearance and full-group/sixth-power shift variance (indeed direct substitution proves these). Yet exactly
  Q_1(a,b_±)=Qpr ± 1,
by sum a(a-abar)=V. So the given magnitude/mean-square constraints, even when combined with the genuine a and matching B0, do not force the distinguished reflected value. This uses real m on the true unit group, but b_± need NOT vanish on nonrough or nonsquarefree integers or at endpoints, are not restricted to {-1,0,1}, and do not obey actual multiplicativity. They also need not match the true full one-variable profile law. They are NOT actual counterexamples to Dirichlet GRH, N116, or the N222 detector. Their only purpose is to rule out inference from the listed spectral constraints alone. In particular the new additive residue projection of section 2 also holds for these proxies; it does not rule them out.

## 5. Decision
N224 yields uniform true additive residue-class averages at a modulus as large as 2n^5, retaining original marked weights, and an explicit real-mark phase-alignment proxy showing that these projections and N223 magnitudes/variance do not control the fine reflection. It does not obtain a saving for the actual u=1. Do not optimize the modulus tower or proxy constant. Next attack should exploit genuine rough Mobius multiplicativity or actual p,q,j factorization in an estimate of the joint phase, rather than just taking more projections. A possible precise new input: bound the signed p,q,j sum against the rough Mobius at H-pqj, after removing any prescribed small-conductor components, with logarithmic saving at the H/L^2 scale. This remains OPEN, not implied by individual GRH estimates. N116 and N195 remain OPEN. No independent audit; the finite script checks algebra/CRT/group identities only.

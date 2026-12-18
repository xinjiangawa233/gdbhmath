# N226 — Removing moving rough masks in the primitive quadratic Gram
2026-12-15. PAPER-SELF (classical fixed-dimensional fundamental lemma, Mertens, Brun–Titchmarsh, and N225's pooled inequality). No new signed cancellation; N222 actual separator, N116, N195 OPEN. No Work/Codex, Lean, independent review or repository/archive merge. Applies to every even H; no sextic-specific saving. This is a sufficient-condition transfer, not a new Chowla estimate.

## 0. Sources and scope
Read N225_pooled_quadratic_rough_mobius.md in full from Library. Historical Library search for quadratic rough sieve envelopes returned N225, not an exhaustive duplicate search. Actual recent-60-day web search: https://arxiv.org/abs/2612.15815 (Hughes, Dec 9; abstract read in full: fixed positive-slope affine forms, claimed double-Mobius O(X log(X)^(-1+eta)), Lean under explicitly stated literature hypotheses); https://hexagonmath.org/2612.02033v2 (Dec 14, Ordinary Chowla correlations of all orders, search abstract/index only, not audited); https://arxiv.org/abs/2610.09567 and https://arxiv.org/abs/2610.11487 (uniformity and linear phases, not imported); https://www.preprints.org/manuscript/202610.3061 (boundary correlations). Opened https://www.goldbach.tech/ but only JS-required message returned, no current task counts verified. Classical beta sieve reference https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/ (beta-sieve fundamental lemma; standard version assumed explicitly below). No new external signed theorem imported.

## 1. Freeze the N225 target
H even, application H=2n^6, L=log H, S=Goldbach singular series, z=H^rho, fixed rho>0 sufficiently small. Let p,p' be distinct primes in the same dyadic box [P,2P) intersecting [H^.30,H^.31], both coprime H, and |p-p'|>P H^(-.01). Let V=floor(H/P). Define t_i(v)=H-p_i v (p_1=p,p_2=p'), T(v)=t_1(v)t_2(v), F(v)=v T(v). The legal interval is 1<=v<=V_*:=min(V,floor((H-2)/max(p,p'))), so both t_i>=2 and t_i<=H-2 (p_i>=2). Both p_i exceed z. N225's primitive Gram G is sum over these ordered pairs and boxes, divided by P, of mu(T(v)) restricted to v,t_1,t_2 z-rough and all coprime H. In fact the unit restrictions can be dropped EXACTLY in this quadratic Mobius sum, and in any later weighted sum of mu(T): gcd(t_i,H)=gcd(v,H) since p_i units mod H; if ell|gcd(v,H) then ell divides both t_i, hence ell^2|T and mu(T)=0. The legal interval must not be dropped. Thus
  G = sum_P (1/P) sum_{p,p'} sum_{v<=V_*} mu(T(v)) 1_{gcd(F(v),P(z))=1},
where P(z)=product of primes <=z. N225: E=rho^3 L^4/(S^2 H) G and |Q|^2 <= C rho^(-2) E_+ + o_rho(1), with constants uniform for sufficiently small fixed rho in H-limsup. E_+=max(E,0). We use this inequality as PAPER-SELF input, not independently validated. No changes to its exact Q or cutoffs.

## 2. Signed sieve transfer at the correct scale
Fix sigma=1/10 (any fixed 0<sigma<.69 works for the endpoint estimate), D=H^sigma. For every eligible pair let nu(ell) count roots of F modulo ell<=z. Since p,p'>z,
  nu(ell)=1 if ell|H;
  nu(ell)=2 if ell does not divide H but divides p-p';
  nu(ell)=3 otherwise.
If nu(ell)=ell for some ell<=z, the exact rough sum is zero and omit the pair entirely (also omit it from the approximation below). For remaining pairs, g(ell)=nu(ell)/ell and nu(s)=product nu(ell) for squarefree s|P(z). The uniform dimension-three condition follows by comparison of (1-nu(ell)/ell)^(-1) with (1-1/ell)^(-3) at ell>=5, ratio 1+O(ell^-2), and the bounded small-prime factors for admissible pairs. Use the standard dimension-three fundamental lemma: upper/lower weights lambda_s^+,lambda_s^- supported on squarefree s|P(z), s<=D, |lambda_s^+-|<=1 (meaning each choice of sign), with pointwise lower/upper envelopes Lw<=R<=Uw for R=1_(F,P(z))=1, and their weighted gap
  sum_s (lambda_s^+-lambda_s^-) nu(s)/s <= C V_3(z) exp(-c sigma/rho),
  V_3(z)=prod_{ell<=z}(1-nu(ell)/ell),
for sigma/rho sufficiently large. Here V_3 is a local product, not V or V_*. The constants depend only on uniform sieve dimension and fixed small-prime factors. We allow the weights to depend on the pair if needed. This standard sieve input is the only new analytic dependency; no GRH needed for the transfer itself.

Since |mu(T)|<=1 and 0<=Uw-R<=Uw-Lw, replacing R by Uw in a signed sum costs at most sum (Uw-Lw) on the legal interval, NOT an estimate of a signed gap by its main term. CRT and endpoint counts yield for each pair
  |sum_{v<=V_*} mu(T(v))(R(v)-Uw(v))|
    <= C V_* V_3(z) exp(-c sigma/rho) + O(D H^o(1)).
Indeed #v<=V_* with s|F(v) = V_* nu(s)/s + O(nu(s)); sum_{s<=D}nu(s) <= sum_{s<=D}3^omega(s) <= D H^o(1). As N225 section 4, V_3(z) <= C S^2 K(p-p')/(rho L)^3 with K(h)=prod_{ell|h}(1+3/ell). Its prime-pair average is <=C P^2/L^2: expand K into 3^omega(d)/d, use BT for d<=sqrt P, and divisor bound for tail d>sqrt P. Those details are inherited from N225; not assumed to be a random model.

Define the explicit ordinary quadratic expansion
  G_sieve = sum_P (1/P) sum_{admissible p,p'} sum_{s<=D,s|P(z)} lambda_s^+ sum_{a mod s:F(a)=0 mod s} sum_{1<=v<=V_*,v=a mod s} mu(T(v)).
The last sum has no moving rough mask and no gcd mask. It is still ordinary Mobius on a quadratic. Summing the unsigned errors and using P V<=H, #boxes=O(L), P<=H^.31, gives
  |G-G_sieve| <= C S^2 H/(rho^3 L^4) exp(-c sigma/rho) + H^(.31+sigma+o(1)).
Put E_sieve=rho^3 L^4/(S^2 H) G_sieve. For fixed rho and H tending to infinity,
  |E-E_sieve| <= C exp(-c sigma/rho) + o_rho(1).
Hence
  limsup_H |Q|^2 <= C rho^-2 [limsup_H (E_sieve)_+ + exp(-c sigma/rho)].
The exponential error tends to zero even after multiplication by rho^-2. Thus it suffices to show lim_{rho->0} rho^-2 limsup_H (E_sieve)_+=0. A stronger sufficient condition is E_sieve=o_H(1) for each sufficiently small fixed rho. There is NO claim that the expansion itself is small. This signed replacement is at the natural three-form sieve scale, not an absolute deletion of roughness without accounting for its main error.

## 3. Exact elimination of forced common-factor roots
For any root class a mod s in the expansion, at a prime ell|s (ell<=z):
- if ell|H, the only root is a=0 and mu(T) vanishes throughout the class;
- if ell does not divide H and divides p-p', a=H/p is a double-root class (both factors vanish), hence mu(T)=0; the other root a=0 can survive;
- otherwise the three classes 0,H/p,H/p' are distinct, and each can survive.
This is exact for all v in the class, without estimating any common-factor frequency. Thus restrict to s coprime H and to surviving roots; their number is at most product of 1 at primes dividing p-p' and 3 at other primes. For a surviving class factor s=s_0 s_1 s_2 into coprime squarefree integers, according as the forced root belongs to v,t_1,t_2; these assignments are unique at each prime. s=1 uses s_i=1. If the class contains no legal v, omit it. Let v_* be its last legal v and put v=v_*-s w, 0<=w<=floor((v_*-1)/s). Then
  L_i(w)=(H-p_i v_*)/s_i + (p_i s/s_i) w
are positive-integer affine forms. Exactly
  mu(T(v))=mu(s_1 s_2) mu(L_1(w)L_2(w)) 1_(L_1(w)L_2(w),s_1 s_2)=1.
The coprimality factor cannot be discarded when using this divided form; it accounts for square factors at the forced primes. If one keeps the undivided affine forms instead, it is not needed. Determinant for the divided forms is
  (p s/s_1) ((H-p'v_*)/s_2) - (p' s/s_2) ((H-pv_*)/s_1) = H (p-p') s_0 !=0.
The undivided determinant is H(p-p')s. Thus after reversing the variable the slopes are positive; the H-dependent large determinant remains. For sigma=.1, undivided slopes <=H^.41, range length O(H^.70/s), and intercepts <=H. For nonempty classes V_*~H/P, so range length ~V_*/s up to an endpoint error, and is >=c H^.59. These are genuinely moving affine forms. Exact prime powers of H appear in the determinant, but no theorem for these determinants has been shown here.

## 4. An explicit sufficient uniform log-saving interface (OPEN)
Suppose for every eligible p,p', all s<=H^.1 squarefree, s|P(z), and surviving roots a mod s, one could prove (with C allowed to depend on fixed rho and A)
  |sum_{1<=v<=V_*,v=a mod s} mu((H-pv)(H-p'v))| <= C (V/s+1) L^(-A),
where A>6 is fixed. Then E_sieve=o_H(1). Proof: sum nu(s)/s <= prod_{ell<=D}(1+3/ell) << L^3 by Mertens (all squarefree s<=D). Also sum nu(s) <= D H^o(1). Thus each pair contributes <= C L^(-A)(V L^3+D H^o(1)). There are O(P^2/L^2) prime pairs per box, and dividing by P and summing O(L) boxes gives |G_sieve| <= C H L^(2-A)+H^(.41+o(1)). The normalizing factor E_sieve costs L^4, with rho fixed and S bounded below. Therefore A>6 suffices. Any uniform fixed power saving in place of L^(-A) also suffices. This is only a convenient strong sufficient interface; the pooled signed E_sieve condition in section 2 is substantially weaker, and does not require all individual progression sums to have that bound. Conversely failure to establish A>6 is not a proof that the pooled condition is false.

There is no direct application of the recent Hughes abstract even granting its claimed fixed-form estimate: (i) both slopes and intercepts and progression modulus grow, and (ii) even a hypothetical uniform O((V/s+1)L^(-1+eta)) bound is insufficient for the crude absolute-value sum in this section. Do not claim that a fixed-form theorem yields the above quantitative input. There may be ways to exploit signed weights across s or p,p'; these are not proved. Also the new ordinary Chowla v2 claim was not audited. An unweighted o(X) theorem with no rate/uniformity does not supply this interface.

## 5. Status and research decision
New result: signed sieve-envelope transfer for N225 quadratic Gram at its natural scale; exact removal of nonunit terms and forced double-root classes, and explicit positive-slope divided forms with determinant H(p-p')s_0. This is a reduction using classical tools, not a new signed correlation estimate. It applies to all even targets and does not use sixth-power arithmetic except identifying determinant shape. N222 separator cancellation remains OPEN, and even closing it would not by itself prove N116. N225 and external sieve inputs await independent review. Further work should seek a genuine signed estimate for the pooled ordinary affine sums (or a determinant-sensitive amplifier with quantitative moving-coefficient bounds), not keep optimizing the sieve level or restating conditional reductions. Companion Python script checks exact finite algebra, not the asymptotic fundamental lemma or cancellation.

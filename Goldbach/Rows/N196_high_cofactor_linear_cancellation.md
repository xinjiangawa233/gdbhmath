# N196 — High-cofactor linear cancellation and exact off-diagonal reduction
2026-12-15. PAPER-SELF (elementary algebra and estimates); PAPER-CONDITIONAL on the validity of Li Lemma 3 (BV for almost-prime weights), its masked extension in N195, and Lemma 4 row capacity. No new GRH assumption. N116 OPEN. No Lean or independent review; no priority claim.

## Inputs and fresh search
Read N195_cofactor_projection_compact_triple_transfer.md in full from Library; latest listing had no newer parallel manuscript. Actual fresh web search found Yong Li, *Cofactor projections for correlations of primes with almost primes*, https://hexagonmath.org/pdf/2612.02050v1 (14 Dec 2026); reopened PDF pp. 2–6 including screenshots of pp. 4,6. Lemma 3 (6),(7) gives maximal prefix BV for B in the class H mod q with modulus <=sqrt(H)/log^C H; Lemma 4 (8) gives harmonic row capacity. The masked central interval extension of Lemma 3 follows by subtracting clipped prefixes as in N195. This round does not independently reprove the entire preprint. Recent search for shifted convolution / fixed-target dispersion did not supply an applicable centered second moment theorem. Search not exhaustive.

Keep H=2n^6, L=log H, S=S(H), B the exact compact triple weight of N195 with support H/2<=n<3H/4 and 0<=B<=L. Write h_H=H^(-1) sum_n B(n) (EXACT finite mass, not its limiting integral h), U0=H^.02, W(r)=1_(r,H)=1 prod_(p|r,p>2)(p-1)/(p-2), Y(r)=r/(HS) sum_(U0<s<H/r) Lambda(s)B(H-rs), b(r)=W(r)/H sum_(1<n<H-rU0)B(n), Z=Y-b. For r<=H^.97 one has rU0<=H^.99 <H/4 eventually. Hence on the ENTIRE N195 range b(r)=h_H W(r) exactly for sufficiently large H. This is not the asymptotic replacement h_H by h, which would risk an O(1) error on harmonic intervals of length O(L).

## 1. Diagonal and prime powers
In sum Y(r)^2/r for H^.01<r<=H^.97, the s1=s2 contribution is <= (H S)^(-2) sum_r r (H/r) L^4 << H^(-.03)L^4=o(1). No analytic hypothesis. For the higher-prime-power part Y_pp, # prime powers of exponent>=2 up to H/r is O(sqrt(H/r)L), so Y_pp(r)<<L^3 sqrt(r/H)/S <=H^(-.015)L^3. Its harmonic squared norm is o(1); Lemma 4/N195 gives total Y norm O(sqrt L), hence replacing Lambda by theta in quadratic sums changes them by o(1). For linear tests weighted by tau(r) this removal also costs H^(-.015+o(1))L^4, by the elementary uniform divisor bound. These removals are not statements of small off-diagonal terms.

## 2. Uniform high-cofactor linear cancellation against small divisor tests
Fix .52<=log_H R1<log_H R2<=.97, D=H^.01 (integer parts harmless). Uniformly over the real endpoints R1,R2, for every fixed A>0,
    sum_(d<=D) | sum_(R1<r<=R2, d|r) Z(r)/r | <<_A L^(-A).       (I)
All errors below can be made arbitrarily log-small. Conditional on the cited BV input, no GRH.

Proof for Y. Switch r and prime s after removing higher powers as in section 1 (summed over d, multiplicity <=tau(r)). For each d,
  sum_(r range,d|r) Y_theta(r)/r = (HS)^(-1) sum_s theta(s) sum_(n=H-rs, R1<r<=R2, d|r) B(n).
The inner sum is the H residue class mod ds on a clipped interval H-R2*s<=n<H-R1*s, with literal endpoint choices adjusted by one-sided prefix limits. Nonempty terms have H^.03/4 <=s<=H^.48/2, and s>U0, s>d eventually. Thus ds<=H^.49 and each modulus ds uniquely determines its prime s (all prime factors of d<=D<s). Maximal BV of B, including the nonunit-modulus term in Lemma 3, bounds the sum over all d,s of absolute prefix errors times theta(s)/(HS) by O_A(L^-A), increasing the log saving by two. This uses injectivity, not an estimate separately for every d multiplied by D.
The principal part is (HS)^(-1) sum_n B(n) sum_s theta(s) 1_(ds,H)=1/phi(ds) over (H-n)/R2<=s<(H-n)/R1, where endpoints may be strict on either side. Since s>d is prime, phi(ds)=phi(d)(s-1). For each n on the central support, uniformly over the interval endpoints, PNT by partial summation gives sum theta(s)/(s-1)=log(R2/R1)+O_A(L^-A). For s|H the omitted contribution is O(H^(-.03)L) since s>=H^.03/4 and sum_(p|H) log p<=L. Endpoint differences cost O(H^(-.03)L). Hence the main is h_H*1_(d,H)=1 log(R2/R1)/(S phi(d)) with total errors O_A(L^-A) since sum_(d<=D)1/phi(d)<<L.

Proof for b. Define g squarefree multiplicative, g(2)=0, g(p)=1/(p-2) for odd p. For (d,H)=1, expand W(dv)=Dfun(d)1_(v,H)=1 sum_(e|v,(e,dH)=1) g(e), where Dfun(d)=prod_(p|d,p>2)(1+g(p)). Counting integers coprime H gives, uniformly x>=R1,
 sum_(r<=x,d|r) W(r)=x/(S phi(d)) + O(Dfun(d)[tau(H) log^3(2x)+sqrt(x/d)]).
Indeed g(e)<=3^omega(e)/e so sum_(e<=x)g(e)<<log^3(2x), and tail sum_(e>x/d)g(e)/e<<sqrt(d/x), by convergence of sum g(e)/sqrt(e). The Euler coefficient before x is (Dfun(d)/d)*(phi(H)/H)*prod_(p not|dH)(1+g(p)/p). The coefficient for d=1 is exactly 1/S; inserting each p|d multiplies it by (1+g(p))/(1+g(p)/p)=p/(p-1), in addition to 1/d. If (d,H)>1 the left and main both vanish. Partial summation with weight 1/r and exact b=h_H W gives the required principal term with aggregate error O(H^(.01-.26+o(1))) using R1>=H^.52, tau(H),Dfun(d)=H^o(1). Subtraction proves (I).

This extends to any test sum_(d<=D,d|r) alpha_d with |alpha_d|<=L^C by triangle inequality. It proves cancellation in the signed linear mean, NOT the mean of |Z| or |Z|². Low r<=H^.52 is not controlled by this argument: the switched modulus s can exceed the BV range.

## 3. Reference cross term in the high range
W=1*w with w squarefree multiplicative, w(p)=-1 if p|H (including 2), w(p)=1/(p-2) otherwise. Let W_D=sum_(d|r,d<=D) w(d). Here |w(d)|<=1. With sigma=1/4,
 |W-W_D| <= D^(-sigma) prod_(p|r)(1+|w(p)|p^sigma).
Expand the square as a nonnegative divisor sum. Its harmonic sum for r<=H^.97 is bounded by O(L) times the product over p<=H^.97 of [1+((1+|w(p)|p^sigma)^2-1)/p]. For p not|H the excess is O(p^(-2+sigma)+p^(-3+2sigma)), summable. For p|H the factors are bounded and their number is O(L/log L), so product H^o(1). Thus sum_(r high)|W-W_D|²/r << D^(-1/2) H^o(1) L=o(L^-A) for every A. By Lemma 4's O(L) bound for sum Z²/r, and (I) for W_D,
    sum_(r high) Z(r)b(r)/r=o(1).                            (II)
Hence sum Y b/r = sum b²/r +o(1); and exactly
    V_high = sum Y²/r - sum b²/r +o(1).
Together with section 1 this reduces the high range variance to the OFF-DIAGONAL sum minus the exact reference square.

For completeness, set C_H=(phi(H)/H)*prod_(p not|H,p>2)(1+(((p-1)/(p-2))²-1)/p). Expand W² with squarefree coefficients equal to ((p-1)/(p-2))²-1 at p not|H, then impose coprimality. These are O(1/p); the same counting and tail argument with possibly larger fixed log power gives sum_(r<=x)W²(r)=C_H x+O(H^o(1) sqrt(x)), for x>=R1. Partial summation yields sum b²/r=h_H² C_H log(R2/R1)+o(1). C_H stays bounded; h_H exact is essential at absolute o(1) precision. Thus
    V_high = (H S)^(-2) sum_(R1<r<=R2) r sum_(s1 != s2) theta(s1)theta(s2)B(H-rs1)B(H-rs2)
             - h_H² C_H log(R2/R1) +o(1).                    (III)
This is a quantitative reduction with no new upper bound for the off-diagonal. The reference cross term cancellation is conditional on Li BV and row bound as noted, not independent of them. No claim that this gives a new N173 positivity bound.

## 4. Decision and limitations
N195 target remains limsup V_B(.01,.97)<.0019. Nonnegativity implies a high-range bound alone cannot control the whole variance. Low/moderate cofactor rows require correlation of a prime with compact triple B along H-rs; BV on B alone cannot remove their squared residual. The high part has an exact main-term subtraction, not a proved small excess; a variance estimate to absolute fixed precision requires relative O(1/L) precision at its O(L) main scale. Next target: high-range off-diagonal with s1,s2 short, switch to two almost-prime forms constrained by s2 n1-s1 n2=(s2-s1)H, and exploit the product geometry. Check earlier shifted convolution work before claiming a new estimate. No total-library integration, independent review, Lean, or N116 closure.

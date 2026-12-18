# N-22 — Exact signed and quadratic moments of continuum factor-list differences

2026-12-10. MAIN=OPEN. Paper proof, self-reviewed only; no Lean, no independent review or priority claim. P1 numerical inequality remains OPEN. P2 from Cap4_P2_BH_sextic_probe.md is a separate paper candidate; N20 P3' retains independently reviewed status. No task claim/submission.

## 1. Inputs and scope

- Aquila, https://hexagonmath.org/pdf/2612.00985v1, printed pp.28–29, P1 and (21). Direct PDF URL failed initially; indexed page #page=32 returned full PDF, screenshots of zero-indexed pages 27 and 28 inspected. P1 asks for the fixed C1 quadratic spline, odd about 1/2, equal to 1/2-t for |t-1/2|<=10^-4, compactly supported in (0,1), with V(g)<0.499707469.
- Aquila, https://hexagonmath.org/2611.01251v1, readable text https://hub.valency.io/works/W_sxzbyvzu, sections 'The two uses of the ordinary rows' and 'A signed large-deviation estimate': related factor-list measure and higher moment/conditioning techniques. Not adopted as a theorem in the proof below; no comprehensive priority survey or explicit fixed-h P1 certificate found.
- Recent public literature searches included Hexagon, GitHub/Shoal, and Goldbach.tech search. No claim of exhaustive coverage, no independent platform verification. Actually ran v1.5 search_research.py on Möbius 除数差分 单纯形 二阶矩 Laplace 等距 样条 and inspected keyword matches. Read N21 exact construction and the P2/BH independent report already obtained in the conversation. No matching exact continuum identity identified in recovered historical archive; incomplete archive means no novelty claim.

## 2. Statement and proof

For x>0, let ν_{j,x} on u_i>0, sum u_i=x, have density du_1...du_{j-1}/(j! prod_i u_i). For j=1 it is mass 1/x. Let D_u f(0)=prod_i(1-T_{u_i})f(0), T_v f(t)=f(t+v). The following hold for fixed x, f a compactly supported H²(R) function (continuous C1 representative) and hence for N21's C1 piecewise quadratic spline after zero extension. They also hold for a function on [0,x] with such an extension.

(1) sum_j integral D_u f(0) dν_{j,x} = -f'(0), absolutely convergent.

(2) sum_j integral |D_u f(0)|² dν_{j,x} = integral_0^x |f'(v)|² dv.

(3) sum_j 2^j integral |D_u f(0)|² dν_{j,x} = 2 integral_0^x |f'|² + integral_0^x v(x-v)|f''(v)|² dv.

More generally for positive integer k and smooth compactly supported f the k^j-weighted quadratic moment is sum_{a=1}^k binom(k,a)/((a-1)!)² times integral_0^x v^{a-1}(x-v)^{a-1}|f^(a)(v)|² dv. No assertion about arbitrary noninteger k or about actual prime rows.

Proof for smooth functions first. Write Fourier inversion f(y)=(2π)^-1 integral hat f(t)e^{ity}dt. Set b_{t,s}(u)=(1-e^{itu})(1-e^{-isu})/u for u>0. The density in total x of the factorial convolution exponential exp_*(k b(u)du) is delta_0 plus sum_{j>=1} k^j b^{*j}(x)/j!. For fixed t,s this is exactly the profile integral of the product of the two Fourier multipliers (weighted by k^j). b is continuous with limit 0 at u=0, exponentially integrable after multiplication by exp(-z u), z>0. The convolution series is locally uniformly convergent for x>0 and absolutely convergent in exponentially weighted L1, so its Laplace transform is

exp(k integral_0^∞ e^{-zu}(1-e^{itu})(1-e^{-isu})du/u)
 = [(z-it)(z+is)/(z(z-i(t-s)))]^k
 = [1+ts/(z(z-i(t-s)))]^k.

Here the logarithm identity follows by the convergent Frullani differences, choosing the branch by continuity from t=s=0. No issue with branch after exponentiation. For integral k expand by binomial; the term 1 is only the atom at 0. Inverse Laplace of z^{-a}(z-i(t-s))^{-a} is the convolution of v^{a-1}/(a-1)! with e^{i(t-s)v}v^{a-1}/(a-1)!, hence at x>0 the density is

sum_{a=1}^k binom(k,a)(ts)^a/((a-1)!)² integral_0^x e^{i(t-s)v} v^{a-1}(x-v)^{a-1}dv.

Multiply by hat f(t) conjugate(hat f(s))/(2π)^2, integrate t,s, and note (it)^a(-is)^a=(ts)^a. This gives the claimed derivative energies. Interchange is valid for smooth compact f: if Q(u)=|(1-e^{itu})(1-e^{-isu})|<=min(4,|ts|u²), mark one coordinate by its fraction of x to see that the total absolute profile kernel is at most (4k/x) exp(k integral_0^x Q(u)du/u), polynomial in 1+|t|+|s| for each fixed k,x. Rapid Fourier decay suffices. At fixed t,s the equality of Laplace densities holds pointwise by continuity for x>0.

For the signed first moment use b_t(u)=(1-e^{itu})/u. Its convolution exponential has transform (z-it)/z, so its nonempty density at every x>0 is -it. The same absolute kernel argument for smooth f permits Fourier integration, giving -f'(0). For H² extension, approximate by smooth compactly supported functions in H², hence uniformly in f and f' on bounded intervals. Equations (2),(3) for differences make the profiles a Cauchy sequence in their respective L² spaces. Identify the limit by pointwise convergence on each finite list (and an a.e. convergent subsequence). This proves (2),(3) exactly. For the signed first moment, absolute L1 continuity follows from the minimum-coordinate bound in §3 with a=1, using ||(f-T_s f)'||_2<=s||f''||_2 for 0<s<x/2 and the j=1 term (f(0)-f(x))/x. Thus the identity passes to H². These arguments also justify the nonsmooth second derivative at spline knots in L² sense.

For g in P1 the signed first moment is exactly zero because g is zero near 0. This supplies a direct continuum proof of equal positive and negative profile masses, independently of evaluating its arithmetic baseline mean. Other steps of Aquila (21) are not addressed by this observation.

## 3. New explicit factor-number tail bound using (2)

Let x=1, g=N21's explicit spline h=10^-4, and V_j its absolute first moment. For any a>=1 and a<2, any residual total y>0 and floor s>0, the weighted residual mass satisfies

sum_{l>=1} a^l ν_{l,y}(min v_i>=s) <= (a/y) exp(a log(y/s)) = a y^{a-1}s^{-a}, y>=s.

If y<s the left side is zero. Proof: insert sum v_i/y=1, use symmetry of simplex coordinates (Jacobian for eliminating any coordinate is 1), then integrate each of the l-1 remaining variables independently on [s,y] with dv/v. This gives <= (log(y/s))^{l-1}/(y(l-1)!), and summing yields the bound.

For j>=2 select the unique smallest coordinate s, except the null tie sets. Its j choices cancel the j! to give ds/s times ν_{j-1,1-s} on remaining v_i>=s. The new profile is D_v f_s(0), f_s=g-T_s g. For j>J>=1 the residual length l>=J. Cauchy–Schwarz over all these residual profiles, (2), and the mass bound give

sum_{j>J} V_j <= a^{-J/2} sqrt(a) integral_0^(1/2) s^{-1-a/2} ||g'-T_sg'||_{L²(R)} ds.

We used (1-s)^{a-1}<=1 and dropped the floor in the quadratic moment only. Both are valid positive majorants. Bound the translation norm by min(s A,B), A=||g''||₂, B=2||g'||₂. The same argument for general x at a=1 gives finite L1 bound proportional to ||f''||₂ over the interval of min coordinates, justifying the extension in §2.

For N21's explicit spline (three pieces on each side of the midpoint), direct polynomial integration yields A²=17/h and B²=4*(14h/3). Indeed on the right half in scaled coordinates r=(t-1/2)/h the derivative is -1 on [0,1], -1+(5/2)(r-1) on [1,2], (3/2)(3-r) on [2,3], zero elsewhere; symmetry doubles the integrals. Second derivative is 5/(2h) and -3/(2h) on the two exterior pieces. Thus take a=7/4, split at h, enlarge the upper endpoint to infinity:

sum_{j>J} V_j <= (4/7)^{J/2} sqrt(7/4)[8 A h^(1/8)+(8/7) B h^(-7/8)] < 1600 (4/7)^{J/2}.

Rational certificate: sqrt(7/4)<1.324; A<413; B<0.044; h^(1/8)<0.317; h^(-7/8)<3163. Multiplying gives bracket times prefactor <349409889/218750<1600. Each radical bound checked by integer/rational powers in n22_exact_moment_check.py. In particular J=70 gives tail <5e-6, compared to the previous N21 bound which needed J about 104 for this budget. Odd symmetry about 1/2 means only odd j>=3 need integration. This is still not a certificate of V(g)<0.499707469.

Also at a=1 the same minimum-marked argument gives continuum small-factor floor tail <=2 A sqrt(rho) for rho<1/2 (no j=1 term since x=1). Does not replace the arithmetic N20 argument on prime rows; constants in this bound may be large. Its use is for deterministic continuum integration only.

## 4. Low-dimensional certificate interface for future work (not executed)

For floor rho>0 define R_rho=exp_*(1_{u>=rho} du/u), S_rho=exp_*(-1_{u>=rho}du/u), as locally finite convolution measures on nonnegative totals, including unit atom at zero. Their series are finite on any bounded interval because each nonzero part is at least rho. For x>0 the positive-floor profile mass M(rho) equals density of R_rho at x=1. The quadratic moment E(rho) equals the density at total 1 of the pushforward of

R_rho(da) S_rho(db) S_rho(dc) R_rho(dd) g(b+d) conjugate(g(c+d)),

under total a+b+c+d. This follows by expanding Dg times its conjugate and categorizing each original factor by membership in neither subset, exactly one of the two subsets, or both. The factorials exactly match convolution exponentials; exactly-one signs are negative. Atoms must be included, as must all signed cancellations. The density exists away from atom at 0 (use one-sided traces at floor endpoints and, for x=1, choose rho not a reciprocal integer to avoid single-coordinate endpoint conventions). For x>rho the continuous densities of R,S obey the signed recurrence from marking a part by its fraction of the total: x r(x)=1_{x>=rho}(1+∫_0^(x-rho) r(v)dv), x s(x)=-1_{x>=rho}(1+∫_0^(x-rho) s(v)dv), with zero density below rho. For rho<rho', the absolute moment over lists whose min is in [rho,rho') is bounded by sqrt((M(rho)-M(rho'))(E(rho)-E(rho'))) by Cauchy–Schwarz. The final pushforward integral has at most three continuous dimensions plus lower-dimensional atom faces, independent of factor count. A certificate could sum over floor slices, control remaining tiny factors by §3, and use rigorous interval convolutions. This has not been evaluated; no claim that the resulting upper bound is numerically small enough. Signed integral enclosure and cancellation are the computational blockers; naive floor discretization at tiny rho is expensive. Full M(0) is infinite (already ν_{2,1} has divergent mass), so global unweighted Cauchy–Schwarz cannot prove P1.

## 5. Actual checks and decision

Ran n22_exact_moment_check.py: direct expansion of D_u(t^d) by positive integer compositions and exact Dirichlet-simplex monomial integrals verified 7 signed moments and 98 mixed quadratic moments for d,e=1,...,7 and k=1,2; all passed. Rational tail constants and J=70 bound also checked. These finite checks are not a substitute for the analytic proof or independent audit.

P1 geometric witness already known; exact continuum moments and sharpened tail = PAPER-CANDIDATE; P1 full numeric inequality OPEN; floor-sliced certificate not executed; P2 and P3' statuses unchanged, B_H and A1 still OPEN as independently identified. No new assumptions, no sextic-specific saving. Recommend use the exact moments to design a rigorous sliced first-moment bound rather than spend compute on naive high-dimensional cubature. Consider one independent model focused on the numerical certificate only if useful; do not redo N20 or weighted P2w.

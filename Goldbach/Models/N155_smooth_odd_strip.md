# N155 · 光滑截取后的奇数因子层归约

2026-12-14。PAPER-SELF / CONDITIONAL，未独立复审，未 Lean。适用 N152 的同一辅助分解，取 η=.002，继承其 Dirichlet GRH、Interior、N150、Macro-short 依赖。扩大标记范围另依赖尚待审的 N153_retained_phase、N154_sparse_gcd。本文 §2–3 的局部上界不依赖这两个新谱估计。没有给出逐点 Goldbach 正下界。

## 1. 结果与量词

用 H=2n₀⁶，L=log H，S 为二元奇异级数，$x_d=\log d/L$。反射变量 $n=H-t$，$G=\sum\Lambda(n)\Lambda(t)$。取 Interior 的 $F_\epsilon$，$D_F(t)=\sum_{d\mid t}\mu(d)F_\epsilon(x_d)$。沿用 N152 的 $\mu_{\rm hi},\beta=\Lambda_{\rm hi}*1$ 与平方筛
$$\Theta(n)=\left(\sum_{e\mid n}\mu(e)g(x_e)\right)^2=\sum_{d\mid n}c_d.$$
其中 g 固定光滑，$g(0)=1$，支撑上端 $\delta=.002/32$。固定光滑函数 $\psi$，在 [0,1] 上取值于 [0,1] 并作光滑紧延拓。在平方自由 n 上定义
$$W_\psi(n)=\sum_{ib=n}\mu_{\rm hi}(i)\beta(b)
 \sum_{d\mid n}c_d\,\psi(x_{i/(i,d)}). \tag{1}$$
N150 §4 的 $r=i/(i,d)$。$W_1=R\Theta$。记 $\mathcal U$ 为 $1<n,t<H$、$(n,H)=1$、n,t 均平方自由、$P^-(n)>z=\exp(L^{3/4})$，$\omega(t)\ge3$。按 §4 取光滑分割 $\psi_0,\psi_1,\ldots,\psi_J,\psi_\infty$。对每个中间片定义
$$
T_j=\frac L{SH}\sum_{\substack{\mathcal U,\ P^-(t)>H^{c_j},\ P^+(t)<\sqrt t\\
\omega(t)\ {\rm odd},\ \omega(t)\le K_j}}
 W_{\psi_j}(n)\,D_*(t),\qquad
D_*(t)=\sum_{d\mid t,\ d<\sqrt t}\mu(d).
$$
尾部保留
$$T_\infty(\epsilon)=\frac L{SH}\sum_{\substack{\mathcal U,\ P^+(t)\le H^{1/2+\epsilon}}}
 W_{\psi_\infty}(n)D_F(t).$$
结论为
$$\lim_{\epsilon\downarrow0}\limsup_{H\to\infty}
\left|\frac G{SH}-1+\sum_{j=1}^J T_j+T_\infty(\epsilon)\right|=0.\tag{2}$$
中间片已无 ε 或 ρ。例表的总中间权与低片之和在 $x_r\le.520$ 等于 1，在 $.520+1/18060800$ 起等于 0。尾部有一小段光滑重叠。对任意固定 $x_*<12/23-1/1600$ 且 $x_*>.498$，均可换成以 $x_*$ 结尾的有限分割。没有断言能在极限端点取等号，也不把光滑片解释为独立硬切的估计。

## 2. 新的局部上界为何可以保留 r

直接把 $|c_d|$ 逐项相加会丢掉平方筛中的小素数抵消。以下先对 (1) 内的 d 求和。把 g 的两次 Fourier 变量记为 s,h，把 $\psi$ 的记为 v，变换约定 $f(x)=\int\widehat f(y)e^{iyx}dy/(2\pi)$。固定 $i\mid n$，对每个 $p\mid n$ 写 $A=e^{isx_p},B=e^{ihx_p},Z=e^{ivx_p}$。两个筛除数中 p 至少出现一次时总局部权为 $AB-A-B$，此时 p 不在 r 中。均不出现时相应项为 1 或 Z。故内和的 Fourier 被积式局部因子精确为
$$p\nmid i:\ (1-A)(1-B),\qquad
p\mid i:\ (1-A)(1-B)+(Z-1).$$
令 $F_s(p)=|1-e^{isx_p}|$。由 $|\mu_{\rm hi}|\le1,\ 0\le\beta\le L$，对 i 取绝对值后求和，得
$$ |W_\psi(n)|\le L\int\prod_{p\mid n}U_p\,d\lambda,\quad
U_p=2F_s(p)F_h(p)+F_v(p)\le10,\quad
d\lambda=|\widehat g(s)\widehat g(h)\widehat\psi(v)|\,ds\,dh\,dv/(2\pi)^3.\tag{3}$$
对非平方自由 n 只用右边作强乘性延拓上界，左边一律置零。与 H 不互素的 n 置零。关键是 $U_p$ 的倒数和至多 $4A_H(s)+A_H(v)$，$A_H(s)=\sum_{p\le H}F_s(p)/p$。由 $F_s(p)\le\min(2,|s|\log p/L)$、Mertens 与 $\sum_{p\le y}(\log p)/p\ll\log y$，按 $p=H^{1/(1+|s|)}$ 分段可得 $A_H(s)\le 2\log(2+|s|)+O(1)$，包括分点小于 2 的情形。故该指数的指数函数可积，常数依赖固定光滑片，独立于 ε、ρ。

对固定 k≥2、$c=1/(4k)$、互素于 H 且至多 k−1 个素因子的平方自由整数 B，$H/B\ge H^c$，有
$$
\sum_{q\ {\rm prime},\ H^c\le q\le H/B,\ H-Bq>1}
 |W_\psi(H-Bq)|\,1_{(H-Bq,H)=1}\ll_{k,g,\psi} SH/(BL).\tag{4}
$$
按 N140 §2、Interior §3 的修正 Henriot New Theorem 5 接口，对 $Y=\lfloor H/B\rfloor$ 用 $H+BY-Bu,u-Y$，$Y<u\le2Y$。第一槽用 (3) 的强乘性积，在 $p\mid H$ 处正赋值权设零。第二槽用 $P^->Y^{c/2}$。两式本原、非比例，长度至少 $H^c/2$，系数范数 $O(H^2)$，取系数参数 c/4、区间参数 1/2 与充分小的固定增长参数。若末端为零则删该点。两根在 $p\mid H$ 处合并且正赋值权为零，$p\mid B$ 处只有第二根，其余根分开。因此即使 $U_p$ 可达 10，也无需对共同根使用 $uv\le u+v$。筛积 $\ll_k S/L^2$，B 的例外素数至多 k−1 个。正赋值因子总乘积至多 $\exp(\sum U_p/p+O_k(1))$，第二槽用 $Y^{c/2}<p\le Y$ 的倒数和。积分并计入前置 L 即得 (4)。外部输入见随包 N20、N140 与 [Henriot 勘误](https://doi.org/10.1017/S0305004114000280)。沿用已记录的解析接口，未重新证明该外部定理。

## 3. 边界与偶数层

固定 k，临界事件 E 为 t 有除数指数落在 $[1/2-2\epsilon,1/2+2\epsilon]$。先删 $t<H/L^{1000}$。因 $|W_\psi(n)|\le L\tau(n)^4$（两筛除数及 i 直接计数已足够），固定层 $|D_F|,|D_*|\le2^k$，由 $\sum_{n\le H}\tau(n)^8\ll HL^{255}$ 和 Cauchy，归一化代价 o(1)。

在 E 上分解 t 为临界除数与其补因子，各含至少一个 $\ge H^{1/(4k)}$ 的素数 p、q。指定其余 k−2 个素数及分到两侧的方式。临界侧其余乘积记 A，则 p 的指数在宽度至多 $4\epsilon$ 且下端不低于 $1/(4k)$ 的区间，倒数和 $O_k(\epsilon)+o(1)$，对 A 一致。固定 p 及其余素数后，B 为除 q 外的乘积，先保留 $(B,H)=1$ 用 (4)，再放宽外层非负求和。若 $P^-(t)>H^{c_j}$，其余素数各付 $O_{c_j}(1)$。故
$$\frac L{SH}\sum_{\mathcal U,\ E,\ \omega(t)=k,\ P^-(t)>H^{c_j}}
 |W_\psi(n)| (|D_F(t)|+|D_*(t)|)\ll_{k,c_j,g,\psi}\epsilon+o(1).$$
离开 E，$x_t=1-o(1)$，互补除数恰有一小一大，$D_F=D_*$，且最大素数上限可换成 $\sqrt t$。偶数 k 时互补项同号，$D_*=\tfrac12\sum_{d\mid t}\mu(d)=0$。合计有限个 k 即可，常数无须随 k 一致。

尾部另有有限层推论。即使无固定 $c_j$，对任意固定偶数 k 也能删去其 $D_F$ 项。按 N140 §§3–4 使用
$|D_F|\le 2^{k-1}\min(1,3\min_{p\mid t}x_p/\epsilon)$。
其余 k−2 个素数倒数和加此阻尼至多
$\int_0^1(C+\log(3/\epsilon)+\log(1/v))^{k-2}dv$，
由 Mertens 及最小值的层饼表示得到。故代价 $O_{g,\psi,k}(\epsilon(1+\log(1/\epsilon))^{k-2})+o(1)$。不能据此同时删除尾部全部偶数层，也未对该尾部作硬截断替换。

## 4. 同一分解的有限覆盖

取 $q=1/1600$，这是 N152 给出的短除数附加指数。选递增 $x_j$，设
$$u_0=\max(1/2,x_j+q),\quad C_j=(24-46u_0)/51,\quad K_j=\lfloor1/C_j\rfloor,\quad
 c_j=(C_j+1/(K_j+1))/2.$$
取 $w_j=\min(10^{-5},(C_j-c_j)/8)$，必要时继续缩小使相邻过渡不重叠。令 $u=u_0+2w_j,\ y=c_j+w_j$，有 $46u+51y<24$、$x_j+w_j+q<u$、$2u+y-.05<1$。令 $C^{\rm cut}_j$ 在 $x_j$ 前恒 1，在 $x_j+w_j$ 后恒 0，中间光滑单调。另设 $C^{\rm cut}_0$ 过渡于 [.4979,.498]。用 $\psi_0=C^{\rm cut}_0,\psi_j=C^{\rm cut}_j-C^{\rm cut}_{j-1},\psi_\infty=1-C^{\rm cut}_J$。在 [0,1] 上各非负且总和为 1。

先按 N152 在整行删除小素因子及平方因子，才作这次分割。固定 ε，再固定 $0<\rho<\min c_j$。低片用 Macro-short 全删，中间片用 $J_j=(H^\rho,H^{c_j}]$，只对存在标记的 t 使用 $\sum_{a\mid t,a\in J_j\ {\rm prime}}1/(1+\omega_{J_j}(t/a))=1$。该权只依赖余因子。光滑片只增加 r 上有界变差权，分部求和允许。其余按 Interior §4–5 与 N154。$r\asymp M\ge H^{.05}$ 在中间片成立，删短乘积后 v 也超过 $H^{.01}$。因此每个中间片有标记部分归一化 o(1)。剩余 $P^-(t)>H^{c_j}$ 强制 $\omega(t)<1/c_j$，故 $\omega(t)\le K_j$。应用 §3。

尾部恢复 $P^-(t)\le H^\rho$ 的项时需单独论证。在 N150 §3 的两式 $n,H-n$ 中用 (3) 替换第一槽，第二槽仍取 $F_\xi(t)$ 并在 $p\mid H$ 置零。同一局部根分析，第一槽的积分由 §2 控制。第二槽完全沿用 N150 (3a) 的标记放大及三段积分，成本 $O_{g,\psi,\epsilon}(\rho^{2-4/\pi})+o(1)$。因此先 H 趋无穷，再 ρ 降零，再 ε 降零，得到 (2)。不能在 ε 尚未固定时令片数随 H 增长。

|片的平顶右端|最大剩余奇数 k|
|---|---|
|.4993|51|
|.5002|53|
|.504|63|
|.508|83|
|.512|121|
|.516|215|
|.518|355|
|.520|995|

表按片列出，带过渡重叠。精确端点、余量见 verify.log。若只需 .512 以内，可止于第五片。常数可能很大，此表不提供有限 H 的数值界。

## 5. 剩余奇数层的精确符号

令 $p_0=P^-(t)$。按是否含 $p_0$ 配对，
$$D_*(t)=\sum_{d\mid t/p_0,\ \sqrt t/p_0<d<\sqrt t}\mu(d).$$
故无此窗口除数的项也精确消失。对奇数 k，窗口内互补 $d\leftrightarrow(t/p_0)/d$ 具有同号，k≥3 时无不动点，故权为偶整数。若 $P^+(t)<\sqrt t$，k=3 时为 −2。k=5 时令 e 为十个两素数乘积中超过 $\sqrt t$ 的个数。单因子全小，双因子中 10−e 个小，三因子中 e 个小，四因子全大，故 $D_*=6-2e$。大对两两相交，否则四个素因子的积超过 t。两两相交的边族若无公共顶点只能为三角形的子族，故 $e\le4$。e=3 时该层对应的项为零。上述符号均未乘外层 $W_\psi$ 及 (2) 的负号。

## 6. 自检范围

运行 python verify_strip.py，检查精确分数、有限整数指数多重集上的互补与窗口公式、平方筛的最小公倍数展开和局部代数。数值测试不能验证外部筛法、N153 或 N154。独立审查宜先看 (3) 与尾部恢复，再分别检查谱输入。若 N154 失效而 N153 成立，把 C 的分母换为 54 可重新构造更窄的标记范围。若两项皆失效，§2–3 的固定片边界引理仍独立保留。

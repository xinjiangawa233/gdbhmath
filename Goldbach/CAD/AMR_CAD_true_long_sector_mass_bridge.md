# AMR–CAD：长因子剩余域的真实质量与带符号模数桥
2026-12-18｜独立纸面推导，未 Lean。接续 AMR_CAD_true_support_compensation_barrier.md。目标：判断真实长因子剩余域是否因算术稀薄而无法承载障碍，并定位实际方法必须控制的新观测。不是常数优化、不是 Goldbach 证明。

## 0. 本轮结论

- 无条件：适当固定原 CAD 的对数截断 K 后，超水平乘积且含长素因子的真实反射区域，原始测度质量 ≍log log N/log N。相对该区域，任意固定数量的短因子层所占比例趋零。
- 无条件：长因子域中真实截断 Möbius 残差有一个明确的模数子族表达，模数含唯一长素因子，剩余因子至多多对数大小。所需的是该子族的有符号联合观测（带移动端点）。
- 上述原始质量下界不是目标方向的容量下界：权 S_D 可能大量为0、有符号抵消，或其它联合观测排除扰动。真实 μ–素数混合估计及真实支撑上的非消失对偶距离仍 OPEN。
- 不宣称已将整个 PAS、Goldbach 或弱统一猜想完成。

## 1. 真实测度、截断及基线

N=2^k，L=log N，I=[a,b]=[3/8,5/8]。真实平方自由反射测度
\[
\nu(n)=N^{-1}\Pi(N-n)\mu(n)^2\mathbf1_{n/N\in I,\ n\ odd}.
\]
令 D=√N/L^K，D_0=√N/L^{K_0}，其中 K_0 固定足够大以便 CAD 294.2 在 D_0 范围给予 A>2 的负对数幂误差；选择固定 K>K_0（例如 K=K_0+2）。这是原 CAD 允许选定足够大 K 的族中一个截断，并非对任意预先给定 K≤K_0 的下界。D_0 仅用于真质量证明，目标与观测域仍为 D。
定义
\[
A_D(n)=\prod_{p\le D,p|n}p,\quad k_D(n)=\omega(A_D(n)),\quad
S_D(n)=\sum_{d\le D,d|n}\mu(d),
\]
\[
\mathcal O_{\rm long}=\{A_D>D,\ n\text{有素因子}>D\},\qquad
\mathcal O_{\rm all}=\{A_D>D,\ n\text{没有素因子}>D\}.
\]
由于 D³≫N，O_long 每个 n 恰有一个长素因子，n=Ap，p>D，A=A_D(n)∈(D,bN/D]。先前 C9/C10：
\[
\nu(\mathcal O_{\rm long}\cap\{k_D\le J\})
\ll_{J,K}(1+\log L)^J/L^2,
\quad
L\int_{\mathcal O_{\rm long}\cap\{k_D\le J\}}|xS_D|\,d\nu=o_J(1)
\tag{M1}
\]
适用于每个固定 J 和 |x|≤C。

## 2. 两个长素因子的例外集合统一消失

在真实支撑中令 E_2={n 含至少两个>D 的素因子}。平方自由且 D³≫N，恰有两个。写 n=t p q，其中 p,q>D 素数、1≤t≤bN/D²≪L^{2K}，t 的素因子均≤D。忽略平方自由限制只扩大上界。
固定 (t,p)，p∈(D,bN/D]，变量 q∈[aX,bX]，X=N/(tp)。若有解，则 X=N^{1/2+o(1)}（由 t≤O(L^{2K})、p≤bN/D 与 p>D），且 q,N−tpq 均大于筛权截断 R=X^{1/10}。对所有奇筛素数 ℓ∤tp，两个线性式 q,N−tpq 有两个不同的禁类；因为 N 为二次幂，ℓ∤N。按 Selberg Λ² 上界筛（Gyujin Oh, Theorem 1.1，https://web.math.princeton.edu/~gyujino/Selbergsieve.pdf ）有一致
\[
\#\{q\text{ prime},\ N-tpq\text{ prime},\ q>D,\ aX≤q≤bX\}
\ll_K (1+\log L)^2\frac{N}{tpL^2}.
\tag{M2}
\]
统一系数条件：排除 ℓ|tp 的筛素数，p>D>R，故只有 t 的素因子需要排除。未排除时筛分母≳(log R)^2，排除的 Mertens 乘积因子损失≤∏_{ℓ|t,ℓ>2}ℓ/(ℓ−2)≪(1+log t)^2≪_K(1+log L)^2（与∏(1−1/ℓ)^{-2} 相差绝对收敛因子）。仍可按小素数子集随机乘积及 Markov 限制 d≤R，故分母≳_K L²/(1+log L)^2。余项 R^{2+o(1)} 用权绝对值≤3^{ω(d)}和 2^{ω([d,e])} 根数界，可一致吸收。变量 q 的区间长度 O(X) 且下界 q>D>R；反射素数≳N，故确实通过筛。

由 Chebyshev 上界，p∈(D,bN/D] 覆盖 O_K(log L) 个二进区间，每区间素数倒数和 O(1/L)。再用 ∑_{t≤bN/D²}1/t≪_K1+log L，得
\[
\#E_2\ll_K N(1+\log L)^4/L^3,qquad
\boxed{\nu(E_2)\ll_K (1+\log L)^4/L^2=o(1/L).}\tag{M3}
\]
这里 #E_2 只数满足 N−n 为真实素数的点；计数可能重复但只扩大上界。μ²≤1，ν 每点≤L/N。更强：对 t≤O(L^{2K}) 有 τ(t)=L^{o(1)} 一致（经典 τ(t)≪_ε t^ε），因此
\[
L\int_{E_2}\tau(t)\,d\nu=o(1).
\tag{M4}
\]
这足以清除后面带小约数权的重计数，而不是忽略其权重。

## 3. 真实长因子域确有足够原始质量

记 Q_d=∫1_{d|n}dν。CAD 294.2 在 D_0 范围给
\[
\sum_{d\le D_0,\ odd,sf}|Q_d-\mathcal A|I|\rho(d)|\ll L^{-A},
\quad \mathcal A>0,\quad
\rho(p)=(p-1)/(p^2-p-1)\asymp1/p.
\]
考虑真实长素因子 p∈(D,D_0]。区间由固定 K−K_0>0 而有 ≍log L 个完整二进区间。PNT（下界）与 Chebyshev（上界）给每个区间素数倒数和 ≍1/L，故
\[
\sum_{D<p\le D_0}Q_p\asymp_{K,K_0} \log L/L.
\tag{M5}
\]
若 ν 中一点只有一个长素因子 p∈(D,D_0]，则 A_D=n/p≥aN/D_0>D 对充分大 N 成立，必落入 O_long；有两个长素因子的点至多被计数两次，其总质量由 M3 为 o(1/L)。故
\[
\nu(\mathcal O_{\rm long})\ge \sum_{D<p\le D_0}Q_p-2\nu(E_2)\gg \log L/L.
\]
反之，O_long 唯一长素因子 p∈(D,bN/D]。用 Brun–Titchmarsh（例如 Kevin Ford, Sieve methods, Theorem 2.7, https://ford126.web.illinois.edu/sieve2023.pdf ），在反射素数 ℓ=N−n 的区间及 ℓ≡N mod p 上，(p,N)=1，p≤bN/D≪N，log(N/p)≍L，得 Q_p≤(L/N) O(N/(pL))≪1/p。合计
\[
\boxed{\nu(\mathcal O_{\rm long})\asymp_{K,K_0}\frac{\log L}{L}.}\tag{M6}
\]
M1 与 M6 联合给出任意固定 J：
\[
\frac{\nu(\mathcal O_{\rm long}\cap\{k_D\le J\})}
{\nu(\mathcal O_{\rm long})}
\ll_{J,K,K_0}\frac{(1+\log L)^{J-1}}{L}\to0.
\tag{M7}
\]
即在这个实际长因子区域的归一化真实反射分布下，短素因子数量趋于无穷（依概率）。这是对真实算术分布的结论，不是抽象极值模型；未主张具体增长速度。因 ν(素数)≪1/L，长区的原始质量超过该上界一个 log L 因子。重要边界：M6 仅是原始质量，S_D 可能在绝大部分点消失，无法从 M6 推出 L∫|S_D|dν 的非消失，更不能推出保持观测的真实扰动可行性。

## 4. 长域的精确带符号桥

对 n∈O_long，n=Ap，唯一 p>D，A=A_D>D 平方自由。因 p>D，全部 d≤D 的 n 约数都是 A 的约数。互补约数反演给
\[
S_D(n)=\sum_{d|A,d≤D}\mu(d)
=-\mu(A)\sum_{e|A,e<A/D}\mu(e)
=\mu(n)\sum_{e|A,e<n/(Dp)}\mu(e).
\tag{M8}
\]
严格端点 d>D↔e<A/D，需保留。又 e<bN/D²≪L^{2K}。此为真实整数上的点态恒等式；不使用对真实 μ 与素数关联的任何未知估计。

定义带长素因子的模数子族
\[
\mathscr L_N=\{m\le bN/D:m\text{奇平方自由},\exists p>D,\ p|m\}.
\]
这些模数 m 至多有一个 p>D（因为 bN/D≪D²），记 p=p(m)、e=m/p(m)≤bN/D²。对指定真实支撑上的实有界扰动 |x(n)|≤C（含 x=1 的真实基线），定义
\[
\mathcal M_m^x(\psi)=\int x(n)\mu(n)1_{m|n}\psi(n/N)\,d\nu(n).
\]
由 M8，求和得
\[
\boxed{L\int_{\mathcal O_{\rm long}}x(n)S_D(n)\,d\nu(n)
=-L\sum_{m\in\mathscr L_N}\mu(m)\mathcal M_m^x(\mathbf1_{u>Dm/N})+o(1).}
\tag{M9}
\]
逐点核对：m=pe，μ(m)=−μ(e)。对唯一长因子且 n/p>D 的点恰得 M8；唯一长因子且 n/p≤D 时，没有 e≥1 满足严格阈值；没有长因子的点不贡献。E_2 上有至多两个 p>D；e≤bN/D²≪D 因而只能整除 t，小约数项总绝对权≤2τ(t)，M4 吸收重计数。m≤bN/D 足够覆盖所有可能阈值；截断在 u>Dm/N 不能替换为固定端点。
本桥明确涉及 D<m≲√N L^K 的模数，且需要真实 Möbius 符号。这不是对低于 D 的无符号 BV 边际重新组合。

在 C5/C12 中代入 M9。若短边际误差 ε=o(1/L)，则真实支撑的目标变化
\[
\Delta G=-L\int_{\mathcal O_{\rm all}}xS_D\,d\nu
+L\sum_{m\in\mathscr L_N}\mu(m)\mathcal M_m^x(\mathbf1_{u>Dm/N})+o(1).
\tag{M10}
\]
基线 x=1 时，利用原 CAD 无符号短核零和（不是假设 ε=0），同样得到真实 G 的右侧表达。这个符号子族与第294轮无权长模数和 294.19 的观测形式相同，但只截取含长素因子的子族；294.19 的全和小不能推出子族小。这恰好是联合信息边界。

## 5. AMR 方法准入登记

新增真实算术证明：M3–M7 使前沿长因子区域的非空性/原始质量及无限层性质可检验；M9/M10 把新的影响证书变成与 CAD 实际公式对齐的单一有符号模数子族。若一种具体方法能控制该子族至 o(1/L)，它排除了导致常数量级目标变化的长因子分量（在本模型限制内）；还必须单独处理全短因子域。即便获得真基线的控制，也不能直接宣称 Goldbach 下界。
OPEN：L∫|S_D|dν 在 O_long 上的非消失、存在满足联合观测的带符号补偿，以及全短域估计。无新真算术工具时应将方法登记为 UNKNOWN，而不再继续估计层数增长速度或数值优化。

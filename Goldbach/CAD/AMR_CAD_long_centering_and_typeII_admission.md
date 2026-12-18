# AMR–CAD：长模数中心化主项、真实双线性平方排除及文献接口
2026-12-18｜独立纸面推导；未 Lean。接续 AMR_CAD_true_long_sector_mass_bridge.md（M6、M9、M10）。本轮不优化指数或常数，目标是明确实际方法的准入证书。

## 0. 验收结论

- PASS：真实长模数子族的普通中心化核与平方自由中心化核，其主项常数分别精确为 −2σ 和 −2σ/𝒜；中心化色散小并不单独意味着长因子贡献小，仍需全局 Möbius 偏置。
- PASS：若上述两种中心化子族的色散同时趋零，则必然控制真实全局偏置和长因子贡献。这是限定观测下新的联合准入接口。
- PASS：长模数带符号和可直接写成真实平衡 Type II 双线性形式；对固定辅助因子 e=1，反射输出的全部分解符号一致，并有真实加权平方范数下界，排除逐辅助因子求小平方再 Cauchy 的特定路线。
- 本轮实际检索了 Huang–Li、Cantarini 2607.09110v2（2026-12-09 修订）、Aquila 2611.00959v1，并核对其定理/假设对象。未找到可直接无条件使用的固定 N、带移动端点的长模数子族估计。
- OPEN：真实长余项的聚合带符号估计、全短域、真实联合 PAS 不可达性、弱统一猜想。以下不是整个谱/筛法不可行的结论。

## 1. 固定对象

N=2^k，L=log N，I=[a,b]=[3/8,5/8]，D=√N/L^K，K 固定且留有上一轮 M6 的 BV 截断余量。真实反射测度
\[
\nu(n)=N^{-1}\Pi(N-n)\mu(n)^2\mathbf1_{n/N\in I,\ n\ odd},\quad h(n)=\Pi(n),\quad G=\int h\,d\nu .
\]
实扰动 x(n)，|x|≤C（C 固定；x=1 用于基线）。定义
\[
M^x(\psi)=\int x(n)\mu(n)\psi(n/N)\,d\nu(n),\quad M^x=M^x(1),\quad
M_m^x(\psi)=\int x(n)\mu(n)1_{m|n}\psi(n/N)\,d\nu(n).
\]
由平方自由 BV 的 d=1（或 Chebyshev），ν(I)≪1，故总变差 |M^x|≤O(C)。令
\[
\mathscr L_N=\{m\le bN/D:m\text{奇平方自由},\exists p>D,\ p|m\},\quad
\psi_m(u)=\mathbf1_{u> Dm/N}.
\]
每个 m∈L_N 有唯一长素因子 p=p(m)，e=m/p≤bN/D²=O(L^{2K})。记上一轮 O_long={A_D>D，存在长素因子}，O_all={A_D>D，不存在长素因子}；S_D=∑_{d≤D,d|n}μ(d)。由 M9，
\[
B_N^x:=L\sum_{m\in\mathscr L_N}\mu(m)M_m^x(\psi_m)
=-L\int_{\mathcal O_{\rm long}}x S_D\,d\nu+o(1).
\tag{T1}
\]

## 2. 精确计算长模数子族的两个中心化核

普通局部模型 c_0(m)=1/φ(m)，平方自由模型 c_sf(m)=ρ(m)=∏_{p|m}(p−1)/(p²−p−1)。两者在奇平方自由数上乘性。对 t∈I，定义
\[
K_c(t)=\sum_{m\in\mathscr L_N}\mu(m)c(m)\psi_m(t).
\]
设 R(t)=Nt/D²=tL^{2K}。由于 e≤R(t)≪D，p∤e，分解 m=pe 给出
\[
K_c(t)=-\sum_{e<R(t),\ odd,sf}\mu(e)c(e)
\sum_{D<p<D R(t)/e}c(p).
\tag{T2}
\]
严格端点与原移动阈值一致；若 p=D 或端点取整，单点权极小，以下误差吸收。

对 c_0,c_sf 均有 c(p)=1/p+O(1/p²)。PNT 带经典零点自由区误差对 D<p≤D R(t)/e≤bN/D 一致分部求和，给
\[
\sum_{D<p<D R(t)/e}c(p)
=\int_D^{D R(t)/e}\frac{dv}{v\log v}+O_A(L^{-A})
=\frac2L\log(R(t)/e)+O_K((1+\log L)^2/L^2)+O_A(L^{-A}).
\]
因为所有 p=N^{1/2+o(1)}，log p=L/2+O_K(log L)。绝对系数和 ∑_{e<R}c(e)≪1+log R：c_0 是标准 ∑1/φ 界，c_sf≤c_0（对所有奇素数），该界亦适用于限制奇平方自由的 e。故乘 L 后，近似误差 O_K((1+log L)^3/L)=o(1)，一致 t∈I；长素数误差任取 A 足够大。

由上一轮 294.2/294.12 核的 Euler 积计算（或 Dirichlet 卷积与 PNT），定义 F_c(s)=∑_{e odd,sf} μ(e)c(e)e^{-s}=ζ(1+s)^{-1}H_c(s)，H_c 在固定正邻域绝对收敛：
\[
\sum_{e<R,\ odd,sf}\mu(e)c(e)\log(R/e)=H_c(0)+o(1)\quad(R\to\infty).
\]
卷积证明：F_c=ζ(1+s)^{-1}H_c；ζ(1+s)^{-1} 系数 μ(n)/n，经典 PNT 推论 ∑_{n≤y}μ(n)/n\,log(y/n)→1，且对 y≥1 有界；H_c 的绝对系数和收敛，故通过支配收敛得到式子。局部因子 H_c(0)=2∏_{p>2}(1−c(p))/(1−1/p)。普通情形 c_0 给 σ=2∏_{p>2}(1−1/(p−1)^2)。平方自由模型给 H_sf(0)=σ/𝒜，𝒜=∏_{p>2}(1−1/[p(p−1)])∈(0,1)。逐素数乘 𝒜 的局部因子即得普通 σ 的因子。于是
\[
\boxed{LK_{c_0}(t)=-2\sigma+o(1),\qquad LK_{c_{sf}}(t)=-2\sigma/\mathcal A+o(1),}
\tag{T3}
\]
一致 t∈I。这里的因子2来自平衡长素数 p 的 log p≈L/2，不声称任何“RH 一半信息”等同。

## 3. 联合中心化准入判据

令真实有符号长子族中心化剩余
\[
E_c^x=L\sum_{m\in\mathscr L_N}\mu(m)
\big[M_m^x(\psi_m)-c(m)M^x(\psi_m)\big].
\]
由 T3 及 ν(I)≪1，所有 |x|≤C 一致
\[
\boxed{B_N^x=-2H_c(0)M^x+E_c^x+o(1),}
\tag{T4}
\]
所以
\[
L\int_{\mathcal O_{\rm long}}xS_D\,d\nu=2H_c(0)M^x-E_c^x+o(1).
\tag{T5}
\]
普通中心化 E_0^x=o(1) 单独不能推出长贡献小：长贡献仍可能是 2σM^x。平方自由中心化的对应主项不同。两种中心化比较：
\[
E_0^x-E_{sf}^x=2\sigma(1-1/\mathcal A)M^x+o(1).
\tag{T6}
\]
由于 𝒜∈(0,1)，常数非零，得到限定模型内的联合判据：
\[
E_0^x=o(1),\ E_{sf}^x=o(1)
\quad\Longrightarrow\quad
M^x=o(1),\quad L\int_{\mathcal O_{\rm long}}xS_D\,d\nu=o(1).
\]
这并非声称两种中心化都已知。自然平方自由模型与普通素数模型不是同一种观测；只有同时得到相应估计，或独立控制 M^x 后得到一种估计，才有长域准入证书。对真实基线 x=1 或固定目标的允许扰动都成立。全短因子域仍未处理。对于短边际误差 ε=o(1/L) 的扰动，
\[
\Delta G=-L\int_{\mathcal O_{\rm all}}xS_D\,d\nu-2H_c(0)M^x+E_c^x+o(1).
\tag{T7}
\]
所以这明确定位了真实带符号墙的三个贡献，而非完成 Goldbach。

## 4. 与真实 Type II 形式的精确接口

在 T1 按 n=mk=epk 变换（此处 k 是整数因子，不是固定 N=2^k 的指数）。因为 n 平方自由、m|n，μ(m)μ(n)=μ(k)；条件 m<n/D 等价 k>D。故
\[
\boxed{
B_N^x=\frac L N
\sum_{\substack{e\le bN/D^2\\ e\ odd,sf}}
\sum_{\substack{p>D,\ p\ prime\\ k>D,\ k\ odd,\ (k,ep)=1\\ aN\le epk\le bN}}
\mu(k)\Pi(N-epk)x(epk).}\tag{T8}
\]
当 N 足够大 e<D，p 与 e 互素自动；μ(k)=0 的项自然消失。p,k 在平衡范围 D...bN/(eD) 内，e 仅多对数大小；没有引入未验证的 Type II 定理。对 x=1，实际系数为 prime 指示及真实 μ，不能因一般 x 有界就将其任意分解成两个乘性权。

### 4.1 固定辅助因子的平方：真实不消失

定义实际输出 h'=N−epk （避免与原目标 h(n) 混淆）及
\[
U_e(h')=\sum_{\substack{p,k>D,\ p\ prime,\ k\ odd,\ (k,ep)=1\\ epk=N-h'\in NI}}\mu(k).
\]
对 e 为奇平方自由、e<D，非零项必有 n=epk 平方自由。每个固定 n 的所有分解均满足
\[
\mu(k)=\mu(n)\mu(e)\mu(p)=-\mu(n)\mu(e).
\]
因此同一个反射输出的分解符号完全一致；不能期待固定 e 的平方范数靠内部 p,k 的 Möbius 符号互相抵消。

尤其 e=1，定义 J(n)=#{p>D:p|n,n/p>D}。在真实 ν 支撑有
\[
U_1(N-n)=-\mu(n)J(n).
\]
J=1 在 O_long，J=2 在两个长素因子 E_2，其他位置 J=0。由上一轮 M3/M6，
\[
\boxed{
\frac1N\sum_{h'\text{ prime}}\log h'\,|U_1(h')|^2
=\nu(\mathcal O_{\rm long})+4\nu(E_2)
\asymp \log L/L.}\tag{T9}
\]
同理加权绝对一阶矩为 ν(O_long)+2ν(E_2)≍log L/L。这是在真实反射素数输出上的平方质量下界，不是未经算术约束的矩阵 proxy。
因此若一种方法试图对每个 e 分别取得加权平方 o(L^{-2})（再用 Cauchy 与 ν 总质量 O(1) 得 L 倍相关量 o(1)），e=1 已经无条件排除这种目标。若在全输出上未加权取平方也有相应非小下界：Π(h')≤L，所以 ∑|U_1|²≥N/L · ≍log L/L = Ω(N log L/L²)。
这不是对所有双线性方法的否定。T8 中跨 e 的符号可以抵消；对实际 prime 权的带符号相关也可能远小于其平方上界。必须先汇合这些项，或引入真正控制实际相关的联合观测，而不能把不可能成立的小平方当作普通 GRH/谱输入。用户的 AMR 冻结纪律下不再追求改进该平方的最佳指数。

## 5. 实际文献及适用边界（2026-12-18 检索）

1. Huang–Li, *On the connection between the Goldbach conjecture and the Elliott–Halberstam conjecture*, arXiv:2005.03811, https://arxiv.org/abs/2005.03811 。其输入包括对真实 Möbius 扭曲反射素数分布的 centered EH 型假设，非普通 EH/BV。若有该型足够强的误差覆盖 m≤bN/D 并控制端点（例如固定分布指数>1/2 的完整假设），可控制 T4 中普通中心化 E_0^1；本轮仅取其实际子族接口，未获得假设。全范围假设可能额外控制 M^1；不能从子族 E_0^1 单独消去。
2. Marco Cantarini, arXiv:2607.09110v2（2026-12-09 修订），https://arxiv.org/abs/2607.09110 。文献摘要明确：在 GRH、ζ 零点单性以及额外弱形式零点相关假设下，给非首特征分量随加性参数的加权平均显式公式。它不是固定 N=2^k、当前所有 m 与移动阈值的绝对误差证书。从这些加权平均推导实际 E_0^1 仍需额外逐点转移。只判定“当前未直接准入”，不宣称该论文永远无用。
3. Wren Aquila, *Conditional results at N−p: higher divisor sums, band-prime cofactors, and a conditional reduction*, 2611.00959v1, https://hexagonmath.org/pdf/2611.00959v1 。查阅 Definition 2.7/2.9 与 Hypothesis RE/Remark 2.12：其反射平方输出是 (N−mn)/a，辅助 a 来自指定 band 系统，并且 major-arc 假设的 μ 权含特定粗数与支撑条件；RE 没有证明。T8 的辅助 e 位于乘积侧，允许 e=1，真实 μ(k) 没有同样强的粗数限制。不能直接把 RE 定理化或以其为 T9 已解决证据；若额外证明代数与估计归约才能接入。尤其其 Theorem D 还要求接近全水平的指定 Type I 条件，是条件归约而非已完成的 Goldbach 证明。
4. 实际检索 goldbach.tech 固定目标 Type II 关键词，本轮返回的公开结果未提供可直接验收为本接口的定理。未声称遍历所有研究台内部条目。

## 6. 后续登记

本轮提供 T3–T7 的真实主项核和联合中心化准入判据，以及 T9 的实际算术平方排除。下一步只有在得到跨 e 聚合观测的具体新方法、真实 M 的输入或可复审的反射估计时继续；否则将现有路线登记 UNKNOWN。不得将“固定 e 的 Cauchy 目标不可能”外推成所有双线性或谱方法不可能。

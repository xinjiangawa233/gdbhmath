# 近半标记一阶矩：独立复核、连续下界加强与真实素数行的半水平主项

2026-12-14（北京时间）。保持 N27、P1/P2、原三次轮廓与 443 截断不变。不委派 Work 或 Codex，不运行 Lean，不提交研究台。

## 0. 裁决

| 状态 | 本轮结果 |
|---|---|
| **PROVED–MODEL** | 独立核对标记一阶矩及固定层消失，原证明通过。进一步得到 \(V_{\rm even}(\epsilon)\ge 2-O(\epsilon)\)，故 \(\liminf_{\epsilon\downarrow0}V_{\rm even}(\epsilon)\ge2\)；删任意有限多个因子层后仍然如此。 |
| **PROVED–REDUCTION** | 原真素数行 \(P(H,\epsilon)\) 经奇偶投影，可归约到总模数 \(pd\) 落在近半带的明确项：\(\mu^2(r)\) 和 \(\mu(r)\) 两个核。移动中心替换误差对固定 \(\epsilon\) 为 \(o(1)\)，不必假定真实因子列表分布。 |
| **CONDITIONAL（仅 Dirichlet GRH，含 RH）** | 在合法的六次幂子序列 \(H=2^{6j+1}\) 上，算出了下侧标记、半水平内、**尚未作奇偶投影**的平方自由项 \(U_-^\chi\)：先取 \(H\) 极限，等于 \(\int_a^b F'(v)\,dv/v\)，再取 \(\epsilon\downarrow0\) 为 \(-2\)。放回 \(P\) 的分解，它贡献趋于 \(-1\)。 |
| **OPEN** | 没有控制其余项是否抵消 \(-1\)。真实 \(P\) 和全偶数层绝对不消失均未证明。明确了一个单侧残差估计即可完成转移，无需全连续分布渐近式。 |

## 1. 冻结对象

\(H=2n^6,\ L=\log H,\ S=S(H),\ \mathcal N=L^2/(SH),\ \gamma=.4999,\ 0<\epsilon<1/20\)。
\(a=1/2-\epsilon,\ b=1/2-\epsilon/2\)。\(F=1\) 在 \([0,a]\)，\(F=0\) 在 \([b,1]\)，中间是 \(1-3z^2+2z^3\)，\(z=(v-a)/(b-a)\)。记 \(J_-=[a,b]\)、\(J_+=[1-b,1-a]\)，
\[
 B(y)=1-F(y)-F(1-y),\qquad D_H G(r)=\sum_{d\mid r}\mu(d)G(\log d/L).
\]
\(B\) 在区间外零延拓，为 \(C^1\) 且二阶导数有界变差，支撑 \([a,1-a]\)。所有素数行都要求 \(\gamma\) 给出的 \(H^\gamma<m<H-1,\ m\) 为素数。\(t=H-m\)。原量
\[
 P(H,\epsilon)=\mathcal N\!\sum_{\substack{m\ {\rm prime}\\t\ {\rm sf},\ 2\mid\omega(t),\ t>1}}
  [\#\{p\mid t:\log p/L\in J_-\}-\#\{p\mid t:\log p/L\in J_+\}]D_HF(t).
\]
由于标记素因子均 \(>H^{1/3}\)，总计至多两个。素数行上的 \(w(m)=-1/2\) 仅用了冻结的 N27，因此 \(\sum_{2\mid k}A_k\ge |P|/4\)；同样有 \(\ge |P_-|/4\)（\(P_-\) 只保留下侧，\(P=P_--P_+\)）。证明任一项沿一个合法子序列非消失便够，但证明某个分解分量非零不够。

## 2. 连续模型复核与加强

记 \(\nu_{\ell,x}\) 是 N22 的单纯形测度，密度 \(du_1\cdots du_{\ell-1}/(\ell!\prod u_i)\)（\(\ell=1\) 在 \(x\) 点有质量 \(1/x\)）。\(D_u G=\prod_i(1-T_{u_i})G(0)\)。对 \(x>0\)、\(G\) 有紧支撑 \(H^2\) 延拓，N22 给
\[
 \sum_{\ell\ge1}\int D_uG\,d\nu_{\ell,x}=-G'(0),\qquad
 \sum_{\ell\ge1}\int|D_uG|^2\,d\nu_{\ell,x}=\int_0^x|G'(s)|^2ds .
\]
我重查了 Laplace–Fourier 的第一矩：\(b_\xi(u)=(1-e^{i\xi u})/u\) 的卷积指数在 Laplace 侧为 \((z-i\xi)/z\)，所以去掉原点原子后的正总长密度为 \(-i\xi\)。平滑情形绝对交换由 \(\int_0^x\min(2,|\xi|u)\,du/u=O(1+\log(1+x|\xi|))\) 及标记一个坐标 \(u/x\) 得到多项式控制。对 \(H^2\) 延拓，先用 N22 的平方等距与逼近；最小坐标 \(s<x/2\) 上，残余因子带下限 \(s\) 的总测度 \(\le1/s\)，Cauchy 和 \(\|G'-T_sG'\|_2\le s\|G''\|_2\) 给可积的 \(s^{-1/2}\) 权。单坐标另计。因此第一矩绝对收敛，可通过平滑逼近，不存在先交换无穷层的缺口。这里只需要 N22 的一阶和未加权二阶式，未重新认证所有加权高阶版本。

反射 \(G^\#(s)=G(x-s)\) 给 \(D_uG^\#=(-1)^\ell D_uG\)；所以奇长度净矩为 \(-[G'(0)+G'(x)]/2\)。标记一个 \(v\in J_\pm\)，余长 \(x=1-v\)；标记 \(k\) 个位置时 \(k/k!=1/(k-1)!\)，消去的是另一坐标，Jacobian 为 1。余列表奇长，应用 \(G_v(s)=F(s)-F(s+v)\)，便有
\[
 I(J)=\frac12\int_J \frac{F'(v)-F'(1-v)}v\,dv,\qquad
 I_{\mathrm{diff}}=I(J_-)-I(J_+)=\frac12\int_a^b F'(v)\Big(\frac1v+\frac1{1-v}\Big)dv .
\]
这里 \(G_v'(0)=-F'(v),\ G_v'(1-v)=F'(1-v)\)。每表至多两枚标记且原绝对一阶矩有限，故能直接做 Fubini；不需要随 \(v\) 一致的延拓结果来合法化这一交换。于是 \(|I_{\mathrm{diff}}|\ge2\)，并随 \(\epsilon\downarrow0\) 趋 2。用 \(|M|\le2\) 得到原稿 \(V_{\rm even}\ge1\)。

**新步：把两枚同号标记单独付费。** \(|M|=2\) 只发生在两枚 \(v,w\in J_-\)，因为 \(J_+\) 两数和必 \(>1\)，一正一负则 \(M=0\)。标记两个有序位置，得 \(dv/v\,dw/w\,d\nu_{\ell,x}\)，\(x=1-v-w\in[\epsilon,2\epsilon]\)；有序计数场合只是把每个双下标记列表算两次，作为上界无妨。两次差分的余轮廓在 \(0\le s\le x\) 恰为
\[
 G_{v,w}(s)=1-F(v+s)-F(w+s).
\]
因为 \(F(s)=1\)，\(F(v+w+s)=0\)。缩放 \(s=xz\) 后，该轮廓的 \(C^1\) 范数与弱二阶导数 \(L^\infty\) 范数一致有界（\(x/\epsilon\le2\)），可用固定外部截断及端点切线作一致 \(H^2\) 延拓。上一段的绝对一阶矩论证在总长 1 上一致有界；\(\nu_{\ell,x}\) 的缩放因子正好是 \(x^{-1}\)。所以双下标记区域绝对质量 \(\ll \int_{J_-^2}(vw x)^{-1}dv\,dw\ll\epsilon\)。由
\[
 |I_{\mathrm{diff}}|\le V_{\rm even}
       +\int_{\rm two\ lower\ marks}|D_uF|\,d\nu
\]
得到 \(V_{\rm even}(\epsilon)\ge2-O(\epsilon)\)。常数与 \(\epsilon\) 无关。此为连续模型结论。

**固定层核查。** 固定偶 \(k\ge2\) 下，互补等号配对且 \(\sum(-1)^{|S|}=0\) 把支撑限制在临界子和；按最小坐标配对又给 Lipschitz 衰减 \(\min(1,s_{\min}/\epsilon)\)。对每个临界子集，选择其中及其补集的最大坐标作消元与厚度方向，两者 \(\gg 1/k\)；厚度 \(O(\epsilon)\)，其余坐标积分放大后由 layer cake 化成 \(\int_0^1(\log(1/(\epsilon z)))^{k-2}dz\)（\(k=2\) 则为 1）。故每固定层 \(O_k(\epsilon(1+R)^{k-2})\)。只能去掉任意固定有限层，不声称确定增长尺度。

## 3. 真实算术：先反射余因子，再剥离奇偶

算术主证明只沿 \(n=2^j\)，故 \(H=2^{6j+1}\)，且奇素数不整除 \(H\)。标记 \(p\)，写 \(t=pr,\ v=\log p/L,\ \ell=\log t/L\)。在 \(t\) 平方自由偶层中 \(r\) 平方自由且 \(\mu(r)=-1,\ p\nmid r\)。把 \(F(s)\) 对余因子互补换元（方向尤其重要）：
\[
\begin{aligned}
 D_HF(t)&=D_H[F(\cdot)-F(v+\cdot)](r)\\
 &=D_H[1-F(\ell-v-\cdot)-F(v+\cdot)](r).
\end{aligned}
\]
第二式用了 \(D_H1(r)=0\) 和余列表为奇数，所以上述负号不是猜测。令
\[
 U_\pm(W)=\mathcal N\sum_{p\ {\rm mark}\,\pm}\ \sum_{\substack{r\ge1,\ p\nmid r\\m=H-pr\ {\rm prime\ row}}}
 \mu^2(r)\!\sum_{d\mid r}\mu(d)W(pd),
\quad
 T_\pm(W)=\mathcal N\sum_{p,r}\mu(r)\!\sum_{d\mid r}\mu(d)W(pd)
\]
（第二和沿用第一和的全部范围），权 \(W_B(q)=B(\log q/L)\)。记 \(U_\pm=U_\pm(W_B)\)、\(T_\pm=T_\pm(W_B)\)。
\[
 P_\pm=\tfrac12(U_\pm-T_\pm)+o_\epsilon(1),\qquad
 P=\tfrac12(U_- -U_+ -T_- +T_+)+o_\epsilon(1).
 \tag{3.1}
\]
投影为 \((\mu^2(r)-\mu(r))/2\)，不可以先把它替换为 \(\mu^2(r)/2\)。\(r=1\) 在两项相消；\(p^2\mid t\) 在原和不存在，在这两个定义中同样排除。

**移动中心误差。** \(t<H/L^{20}\) 先用 \(\sum_{t<X}\tau(t)\ll X\log(2X)\) 删除归一化 \(o(1)\)，原和与冻结后和皆可如此。剩下 \(|\ell-1|\le20\log L/L=\delta_H\)。固定 \(p\)，用 \(F\) 的紧支撑 \(C^1\) 延拓，\(|\widehat F(u)|\ll_\epsilon(1+|u|)^{-3}\)。两中心项的 Fourier 差带因子至多 \(\min(2,|u|\delta_H)\)，余 \(r\) 权是 \(G_u(r)=\prod_{q\mid r}|1-e^{iu\log q/L}|\)。这避免把差分展开后直接乘一个不能承受的 \(\tau(r)\) 平均。

对该 \(p\)，在 \(1\le r\le Y=\lfloor H/p\rfloor\) 上以 corrected Henriot New Theorem 5 筛 \(H-pr,\ r\)。平移为 \(H+pY-px,\ x-Y\)，在 \(Y<x\le2Y\)（端点若为零则删）；\(Y\gg H^{.44}\)，范数 \(O(H^2)\)，可用参数 \(1/8,1/2\)；奇 \(p\nmid H\)，两式本原。以 \(\mathbf1_{P^-(m)>H^{\gamma/2}}\) 上盖素数行。除 \(q=p\) 的单根常数修正及 \(q\mid H\) 外，根分离；合根局部乘积也被局部和界住，因为素数槽权 \(\le1\)。粗筛槽 Euler 指数总费用 \(O(1)\)。于是
\[
 \sum_{m=H-pr\ {\rm prime\ row}}G_u(r)
 \ll \frac{SH}{pL^2}\exp\!\left(\sum_{q\le H}|1-e^{iu\log q/L}|/q\right).
\]
\(\sum_{p\ {\rm mark}}1/p=O_\epsilon(1)\)。对高频用 N20 的三段尾界，先取 \(H\to\infty\)；低频的主要积分由 \((1+|u|)^{4/\pi-3}\) 控制，乘 \(\min(2,|u|\delta_H)\) 后趋零。因此 (3.1) 在所用子序列上成立，且没有声称随 \(\epsilon\) 一致。

## 4. 半水平内的真算术主项（Dirichlet GRH）

选固定于该 \(\epsilon\) 的 \(C^1\) 截断 \(\chi(y)\) 在 \(y\le b\) 为 1、在 \(y\ge1/2-\epsilon/4\) 为 0，之间可用缩放三次；令 \(K_v(s)=B(v+s)\chi(v+s)\)，\(W_\chi(q)=B(\log q/L)\chi(\log q/L)\)。对 \(v\in J_-\)，\(K_v'(0)=-F'(v)\)，包括 \(v=b\)（截断导数在端点为零）。定义 \(U_-^\chi=U_-(W_\chi)\)。

**定理。** 在 Dirichlet GRH 下，对每个固定 \(\epsilon\)，
\[
 \lim_{j\to\infty,\ H=2^{6j+1}}U_-^\chi(H,\epsilon)
 =\int_a^b F'(v)\,\frac{dv}{v}
 =-J(\epsilon),\qquad
 J(\epsilon)=\int_a^b(-F'(v))\,dv/v\longrightarrow2 .
 \tag{4.1}
\]

**证明。** 展开 \(\mu^2(r)=\sum_{e^2\mid r}\mu(e)\)，取 \(E=H^{\epsilon/32}\)。因 \(d\mid r\) 的系数绝对值有界、\(\tau(r)\ll_\zeta H^\zeta\)，丢 \(e>E\) 的未归一化误差 \(\ll_\zeta H^{1+\zeta}\sum_{p\in J_-}1/p\sum_{e>E}e^{-2}\)；选 \(\zeta<\epsilon/32\)，归一化后 \(o_\epsilon(1)\)。为交换素数 AP 和可以舍去 \(p\nmid r\)：总坏项绝对值 \(\ll H^{1-a+o(1)}\)，按 \(p^2\mid t\) 求和，截断展开多出至多除数权；归一化仍可忽略。\(m\) 是大奇素数，故 \(r\) 奇、\(d,e\) 奇即可。支撑要求
\[
 pd\le H^{1/2-\epsilon/4},\quad
 Q=p[d,e^2]\le H^{1/2-3\epsilon/16},\qquad
 \gcd(Q,H)=1.
\]
固定 \(p,d,e\)，真素数 \(m\) 满足 \(m\equiv H\bmod Q\)。对每个 \(Q\) 至多一个候选 \(p\)（两个 \(>H^a\) 的因子乘积已大于 \(Q\)），其余元组至多 \(\tau(Q)^2\)。用 Dirichlet GRH 的真素数 AP 误差 \(O(H^{1/2}\log^C H)\)（两端点），归一化后总误差为 \(H^{-3\epsilon/16+o(1)}\)。从普通 BV 看，这也是一个严格半水平以下的普通 AP 问题；本证明用 GRH 避免再证明带除数权的 BV 版本，不给 BV 的误差免费乘不受控重数。严格半水平条件只对这块成立。

记 \(A_H=\operatorname{Li}(H-2)-\operatorname{Li}(H^\gamma)\sim H/L\)，则主项为
\[
 \mathcal N A_H\sum_{p\ {\rm lower}}\frac1{p-1}
 \sum_{d\ {\rm odd}}\mu(d)K_v(\log d/L)
 \sum_{\substack{e\le E\\e\ {\rm odd}}}\frac{\mu(e)}{\varphi([d,e^2])}.
 \tag{4.2}
\]
此处 \(p\) 不整除 \(d,e\)，因为 \(d\le D=H^{3\epsilon/4}\) 且 \(e\le E\)。对式 (4.2) 的内层（已分出了 \(1/(p-1)\)）可独立恢复 \(e>E\) 的 Euler 尾：对平方自由 \(d\le D\)，用 \(\varphi(n)^{-1}\ll_\eta n^{-1+\eta}\)、\([d,e^2]=de^2/(d,e^2)\) 与 \((d,e^2)\le\sum_{c\mid d,c\mid\operatorname{rad}(e)}\varphi(c)\)，得
\[
 \sum_{\substack{d\le D\\d\ {\rm sf}}}\varphi([d,e^2])^{-1}
 \ll_\eta D^\eta(1+\log D)e^{-2+2\eta}\tau(e).
\]
求 \(e>E\) 给 \(D^\eta(1+\log D)E^{-1+3\eta}\)，固定小 \(\eta\) 后为幂次小量，乘归一化后仍 \(o_\epsilon(1)\)。延拓发生在已分离的主项，不能反过来把新 \(e\) 代入实际模数的素数 AP。

设 \(c_q=1-1/(q(q-1))\)（\(q\) 奇素数），\(C=\prod_{q>2}c_q\)。若 \(q\nmid d\)，平方自由容斥的局部因子为 \(c_q\)；若 \(q\mid d\)，因子是 \(1/(q-1)-1/[q(q-1)]=1/q\)。所以令 \(\alpha(d)=C\mu(d)\prod_{q\mid d}(q c_q)^{-1}\)（仅奇 \(d\)，偶 \(d\) 置 0），主项中的 \(d\) 和就是 \(\sum_d\alpha(d)K_v(\log d/L)\)。设其 Dirichlet 级数为 \(A(z)\)，则
\[
 A(z)=C\prod_{q>2}(1-q^{-1-z}/c_q)
      =\zeta(1+z)^{-1}J_0(z),\qquad
 J_0(0)=2\prod_{q>2}\frac{c_q-1/q}{1-1/q}=S(H).
\]
别把 \(C\) 本身当成 \(S\)。\(J_0\) 的展开在 \(\Re z\ge-1/4\) 绝对收敛：正规化因子偏离 1 为 \(O(q^{-3-\Re z})\)，另有 \(q=2\) 的有限几何因子。RH 的经典 \(M(x)\ll_\eta x^{1/2+\eta}\) 与 \(\zeta(1)^{-1}=0\) 给 \(\sum_{n\le x}\mu(n)/n\ll x^{-1/4}\)；卷积后 \(A_0(x)=\sum_{d\le x}\alpha(d)\ll x^{-1/4}\)。又 \(A(z)=z\int_1^\infty A_0(x)x^{-1-z}dx,\ A'(0)=J_0(0)\)，故分部求和得
\[
 L\sum_d\alpha(d)K_v(\log d/L)
 =-\int_1^\infty A_0(x)K_v'(\log x/L)\,\frac{dx}{x}
 \longrightarrow -S K_v'(0)=S F'(v).
\]
\(v\in J_-\) 上一致（固定 \(\epsilon\) 时 \(K_v'\) 一致连续及有界，\(A_0\) 的主控可积）。把它代入 (4.2)，\(\mathcal N A_H=(L/S)(1+o(1))\)，剩 \(\sum_{p\ {\rm lower}}F'(\log p/L)/(p-1)\)。Mertens 在固定指数区间上的分部求和给 \(\int_a^b F'(v)\,dv/v\)，证毕。正性未用于替换任何 Möbius 权。□

## 5. 尚需什么：可直接检验的一侧残差

设
\[
 \mathcal R_-=U_-(W_B-W_\chi)-T_-,
 \qquad
 \mathcal R=\mathcal R_--U_++T_+ .
\]
记 \(J(\epsilon)>0\) 如 (4.1)。于是
\[
 P_-=-J(\epsilon)/2+\mathcal R_-/2+o_\epsilon(1),\qquad
 P=-J(\epsilon)/2+\mathcal R/2+o_\epsilon(1).
 \tag{5.1}
\]
例如，对任一残差证明
\(\limsup_{\epsilon\downarrow0}\liminf_{j\to\infty}\mathcal R_{(*)}(2^{6j+1},\epsilon)<2\)
就能沿指定六次幂子序列排除全偶层绝对消失。这里写 \(\liminf_H\) 是因为反驳目标只需反复存在好靶；不必要求每个靶或所有误差各自 \(o(1)\)。若直接证明 \(P\) 非零也同样足够。**本轮没有得到上述不等式。**

1. **普通跨半水平剩项。** \(U_-(W_B-W_\chi)\) 从 \(pd>H^b\) 开始延伸过平方根；\(U_+\) 从 \(p>\sqrt H\) 开始。BV 和逐模 GRH 都不能覆盖全部；当模数近 \(\sqrt H\) 已无幂次余量，超过时更坏。可对 \(U_+\) 换用 \(r\le H^{1/2-\epsilon/2}\)，但此时固定 \(r\) 要同时计素数 \(p\) 和 \(H-rp\)，不是一次普通 AP PNT。固定剩余类的超半水平分布结果也不能直接改成此处随 \(H\) 移动的 residue 和该带符号权。
2. **真正额外的奇偶项。** \(T_-\) 即使切到 \(pd<\sqrt H\)，展开后也留下 \(\mu(r)\)：对平方自由 \(r=d\ell\)，只在 \((d,\ell)=1\) 下变成 \(\mu(\ell)\)，并要针对 \(H-pd\ell\) 为真素数的和消去。BV 控制无此 Möbius 权的普通 AP 误差，不能把两者等同。对 \(T_\pm\) 最直接的目标是带 \(p,d\) 联合权的固定靶估计（以 \(\Lambda\) 表示时自然需到 \(o(SH/L)\) 的尺度，须单独处理对数权与素数幂）。固定平移 \(m+2\) 和全整数无标记 \(\mu(m)\mu(H-m)\) 都不等价。
3. **模型只提供选题提示。** 在连续列表里，对 \(K_v=B(v+\cdot)\) 的**不作投影**一阶矩是 \(-K_v'(0)\)，乘余因子奇偶符号的一阶矩是 \(K_v'(1-v)=B'(1)=0\)。因此模型中下侧的 \(U_-^{1-\chi}\) 与 \(T_-\) 都是零，提醒先攻下侧 \(\mathcal R_-\)；不能提前将真算术残差写作零。

### 一个不需要 signed 主项的真算术候选见证

取 \(v\in[a+\epsilon/4,b]\)，使 \(1-F(v)\ge1/2\)，令 \(t\ge H/L^{20}\)，并要求 \(r\) 平方自由、\(\mu(r)=-1\) 及
\[
 P^-(r)>H^{1-a-v}.
\]
这时余因子上 \(d>1\) 均使 \(v+\log d/L>1-a\)，移动中心的核恰为 0；\(d=1\) 项 \(F(\ell-v)=0\)（固定 \(\epsilon\) 下大 \(H\)）。故原 \(D_HF(t)=1-F(v)\ge1/2\)，真实权 \(|wD_HF|\ge1/4\)。标记至多两枚，因此如果这批 \((p,r)\) 在一个合法六次幂子序列上能数出 \(\gg SH/L^2\) 对，且常数随 \(\epsilon\) 下去不丢失，就直接给全偶绝对质量下界。

**为何当前下筛不能完成这个见证。** 写 \(v=1/2-\delta\), \(\epsilon/2\le\delta\le\epsilon\)。固定标记 \(p\) 后、半水平能给余因子附加模数的指数至多 \(\delta\)，但粗筛阈值指数是 \(\delta+\epsilon\)。线性筛下界参数 \(s\le\delta/(\delta+\epsilon)\le1/2\)，远低于正下界所需 \(s>2\)；即使普通粗数数量有下界，还要奇偶信息。固定几个显著素因子的构造受 N140 固定层消失约束，不能以固定层总数绕过去。此处是具体的缺失算术估计，不宣称见证不存在。下轮优先攻 (5.1) 的**下侧联合残差**，或一个能同时处理近半标记、粗糙余因子与奇偶投影的正性定理，不再调 443 阈值。

## 6. 来源、独立复核与复现

**相关研究资料。** 全文：marked_first_moment、parity_resolved_moments、N22、N20、N20 独立审稿、N140、Balanced、443 中间层报告。对照此前已解包核对的 Balanced 独立审计和七稿独立审计 §7（可核的审稿文件 SHA-256 分别为 208e45064342114ca949a60f9a4cdcb628077481c5fe3531d531d5461edf91d7、1ce83f0edde28777725287252a22c6b3535588d52479e9fca77550e34bc87017）。本轮重核 N22 所需输入和 marked 一阶矩，不把旧审稿当新算术定理的独立验收。历史检索包括 N22 审计、N118、N125、标记与临界带；未声称穷尽或首创。

**公开文献复查（最近 60 天）。** 检索 arXiv、Hexagon、GitHub、Goldbach.tech，并核对相关原始摘要或项目状态：[Lü–Wang–Wu v2](https://arxiv.org/abs/2610.20242) 的 \(p+2\) 固定平移，[Cantarini v2](https://arxiv.org/abs/2607.09110v2) 的加性参数平均及额外零点假设，[Aquila prime complements](https://hexagonmath.org/2612.00985v1) 的行列式/仿射输入和对数节省，[Aquila band-prime](https://hexagonmath.org/2611.00959v1) 将所需反射双线性陈述列为假设，[Pham 的边界相关预印本](https://www.preprints.org/manuscript/202610.3061) 保留例外集并未闭合所需 signed 相关，[Corrádi–Kátai 的条件 Lean 文章](https://hexagonmath.org/2612.01196v1) 和 [研究台原始记录](https://www.goldbach.tech/) 是全整数无此带权素数行。另对照 [Karalis–Cleveland 平台陈述勘误](https://github.com/CGandGameEngineLearner/goldbach-proofs/issues/9202)，未把它当本问题的现成输入。对大模数路径查了 [BFI 原文](https://doi.org/10.1007/BF02399204) 和 [固定剩余类结果](https://ora.ox.ac.uk/objects/uuid%3A39a52f47-3770-4ddd-b7a2-b2a4f7300931) 的设定。真正用作上界输入的是 [Henriot 2014 勘误](https://doi.org/10.1017/S0305004114000280) 与 N20，及第 4 节明确写出的经典 GRH 输入。未重做上述最新预印本的完整证明或 Lean 复现。

**复现。** 运行 `python3 check_marked_transfer.py --finite`。纯标准库，320 组有理坐标精确核对标记、移动中心和奇偶式；10 个奇素数用有理数核对两个 Euler 局部因子。另有 4 个真实有限六次幂靶、每靶 2 个 \(\epsilon\) 的浮点诊断，重放移动中心恒等式及冻结中心分解。有限列用 \(L^2/H\) 归一而未除 \(S(H)\)，诊断中统一略去 \(r=1\) 的互消项。有限结果既不验证 (4.1) 极限，也不给 \(P\) 的渐近符号。运行记录、正文与脚本哈希在复现包中。

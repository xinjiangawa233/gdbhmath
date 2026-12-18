# N115　从冻结的三剖面到联合正性

2026-12-12。结论为 **PASS（按下表的输入范围）**。本文件证明充分条件，没有声称该条件已满足。研究序列始终为 $H=2n^6$。若某辅助结论对所有偶数一致，则直接限制到此序列。

## 一　定义和依赖

令 $L=\log H$，$S=2C_2\prod_{p\mid H,p>2}(p-1)/(p-2)$，$C_2=\prod_{p>2}(1-1/(p-1)^2)$，故 $S\gg1$。用自然对数。令 $a_m=\Lambda(H-m)$，$G=\sum_{1<m<H}a_m\Lambda(m)$，
$$
 DF(m)=\sum_{d\mid m}\mu(d)F(\log d/L),\qquad
 M(F)=\frac L{SH}\sum_{1<m<H}a_mDF(m).
$$
在 $M(f)$ 中另插入 $\mu(m)$ 或 $\mathbf1_{\mu(m)=1}$ 分别得 $C_H,E_H$。$g$ 为 N27，$f(t)=(1/2-t-g(t))\mathbf1_{t<1/2}$，$\check f(t)=f(1-t)$。本文的 $f$ 与部分数值证书中同名字母表示的缩放函数不同。

|输入或步骤|判定|用途与边界|
|---|---|---|
|[Aquila v1，§9.2，式 (20)–(22)](https://hexagonmath.org/pdf/2612.00985v1#page=28)|PASS|核对对象、中心化与系数。下文独立推导所需结论，不假定原文其余条件成立|
|P1 简化 A|PASS，继承|按 Gemini 审计交付件及其 IEEE binary64、GCC、区间运算与上游环境声明使用。没有重建、优化或混入方案 B|
|P2 v2.0 Theorem A|PASS，冻结输入|只用固定下限的非负连续对称测试。不用基线逐点支配真素数行|
|N20 与纸面复审|PASS，限固定三剖面|用于小素因子绝对尾。原单铰链 P3 未验收|
|N22 有符号矩|PASS|下文给出直接绝对收敛证明。二次矩不是正性接口的前提|
|N26、中心化、端点、素数幂|PASS|下文核对。旧样条的支撑数字不沿用|
|$A_1=o(H)$、原文的其他条件性估计|NV，未调用|联合标量无需单独证明它们|
|$\limsup C_H<0.007437119444172$|OPEN|N116 的实质输入|

外包 SHA256 为 2295b2bf1b917561d53f871d1d375cdc9a00a16071b9fe1136729524530cc010，外层清单和内层审计交付清单通过。所给精选包不含全部原始 P1 依赖。不把这次接口审查称为 P1 的再次独立计算认证。

## 二　三个剖面与普通均值

支撑为 $[157/320,163/320]$，$g(1-t)=-g(t)$，$g(t)=1/2-t$ 于 $|t-1/2|\le10^{-4}$。故 $f(0)=1/2,\ f'(0)=-1$，$f=0$ 于 $[\gamma,1]$，$\gamma=0.4999$。三个剖面均为固定 $C^1$ 分段二次函数，$f$ 在拼接点邻域恒零。逐点有
$$
 \tfrac12-t=f(t)-\check f(t)+g(t),\quad
 \Lambda(m)/L=Df(m)-D\check f(m)+Dg(m)\quad(m>1).
$$
最后一步用 $\sum_{d|m}\mu(d)=0$ 和 $-\sum_{d|m}\mu(d)\log d=\Lambda(m)$。

为核查式 (22)，分解
$$
 \sum_{(d,H)=1}\frac{\mu(d)}{\varphi(d)d^s}
 =\zeta(1+s)^{-1}R_H(s),\qquad R_H(s)=\sum h_H(b)b^{-s}.
$$
$p\nmid H$ 的局部因子为 $(1-p^{-s}/(p-1))/(1-p^{-1-s})$，$p\mid H$ 的为 $(1-p^{-1-s})^{-1}$，从而 $R_H(0)=S$。取 $\xi=1/\log(3+L)$。第一类非恒定项绝对和加权后为 $O(p^{-2+\xi}/(1-p^{-1+\xi}))$，第二类在 $p\le L$ 用 $p^\xi\le e$ 和 Mertens，在 $p>L$ 用 $\#\{p\mid H:p>L\}\le L/\log L$。故 $\sum_b |h_H(b)| b^\xi\ll(\log(3+L))^{O(1)}$。

由经典素数定理的 Möbius 余项和分部求和，$\sum_{j\le X}\mu(j)\log(X/j)/j=1+O_A((\log X)^{-A})$ 于 $X\ge2$，极限常数来自 $(1/\zeta)'(1)=1$。代入卷积，在 $b\le H^{z/2}$ 取此渐近，余下用上述加权尾及内和 $O(1+L^2)$，得
$$
 \sum_{d<H^z,(d,H)=1}\frac{\mu(d)}{\varphi(d)}\log(H^z/d)=S+o(1)
$$
在 $z$ 的任意固定内紧区间上一致。$df'$ 是有限带符号测度，支撑紧含于 $(0,1)$，总质量为 1。用 $f(t)=\int(z-t)_+\,df'(z)$ 得
$$
 \frac L S\sum_{(d,H)=1}\frac{\mu(d)}{\varphi(d)}f(\log d/L)=1+o(1). \tag{1}
$$
这里约定 $f$ 在 1 右侧为零。展开 $M(f)$，普通 Bombieri–Vinogradov 在 $d\le H^\gamma$ 对既约类 $H\bmod d$ 给总误差 $O_A(HL^{-A})$，取 $A>2$。去掉 $m=1$ 的代价为 $O(L^2/H)$。若 $(d,H)>1$ 且 $d\mid m$，有贡献则 $H-m$ 是底数整除 $H$ 的素数幂，至多 $O(L^2)$ 个，乘以约数界仍可忽略。因此 **$M(f)=1+o(1)$**。

## 三　固定下限后反射

N20 给固定 $F=g,f,\check f$ 的素数行小因子尾
$$
 \limsup_H\frac L{SH}\sum_{1<m<H,\ P^-(m)\le H^\rho}a_m |DF(m)|
 \ll_F\rho^{2-4/\pi}.
$$
核查其适用性时，Henriot [2014 勘误 New Theorem 5](https://doi.org/10.1017/S0305004114000280) 的筛积从 $p>\deg Q=2$ 开始。此处两本原式为 $u-H,2H-u$，$x=H,y=H-1,\alpha=1/2,\delta=1/4$，可取增长指数 $1/2400$。当 $p\mid H$ 两槽有正赋值的事件重合，局部项为 $1+F_t(p)h(p)/p$，其中第二槽粗糙指标 $h(p)\le1$。不使用 EH v4 的错误全素数筛积。三剖面紧支撑延拓后均有三次 Fourier 衰减，故 N20 的带标记估计可用。乘以模至多 1 的因子仍可用。

固定 $0<\rho<1/2$。$m\le H/L^{40}$ 在归一化后花费 $O_F(L^{-37})$，用 $a_m\le L$ 和 $\sum_{m\le X}\tau(m)\ll X\log(2X)$。在 $P^-(m)>H^\rho$ 上，有平方因子的 $m$ 至多 $O(H^{1-\rho})$ 个，$2^{\omega(m)}\le2^{1/\rho}$，故可删。余下写 $u_i=\log p_i/\log m$，有 $\min u_i>\rho$。P2 的固定下限测试 $T=1$ 给出归一化质量 $O_\rho(1)$。换用 $\log m$ 作分母时每个子集的对数比例误差至多 $40\log L/L$，总误差逐列表至多 $2^{1/\rho}\operatorname{Lip}(F)\,40\log L/L$。在平方自由列表上，对 $d\mapsto m/d$ 有 $\mu(m/d)=\mu(m)\mu(d)$，且
$$
 1-\log(m/d)/L=\log d/L+1-\log m/L.
$$
故 $M(\check f)=C_H+o(1)$。这里及下文均先固定 $\rho$ 令 $H\to\infty$，随后令 $\rho\downarrow0$。取上式及仿射恒等式，再用 $2\mathbf1_{\mu=1}=\mu^2+\mu$ 和刚证明的非平方自由尾，得到
$$
 \boxed{G/(SH)=1-C_H+M(g)+o(1),\qquad C_H=2E_H-1+o(1).} \tag{2}
$$
若 $A_d=\sum_{1\le m<H,d\mid m}a_m\mu(m)$，则按原文 (20) 与式 (1) 有 $C_H=B_H+(1+o(1))A_1/H+o(1)$。$|A_1|\ll H$ 已够。原始 $d=1$ 项是 $LA_1/(2SH)$ 加端点误差，单凭 $A_1=o(H)$ 无法把它扔掉。

## 四　有符号矩与负部

令 $\nu_{j,x}$ 的密度为 $du_1\cdots du_{j-1}/(j!\prod_i u_i)$，$\sum u_i=x>0$，$j=1$ 为质量 $1/x$。记 $\mathcal D_uF=\prod_i(1-T_{u_i})F(0)$。下面单独验证所需的 N22 恒等式。对频率 $v$ 取 $b_v(t)=(1-e^{ivt})/t$。其卷积指数在 $x>0$ 的非空部分具有 Laplace 变换
$$
 \exp\left(\int_0^\infty e^{-zt} b_v(t)\,dt\right)-1
 =(z-iv)/z-1=-iv/z,\qquad z>0.
$$
级数在有界区间局部一致收敛，指数加权后绝对可积，唯一性及连续性给出密度恒为 $-iv$。为直接控制交换次序，取绝对值后以 $\sum u_i/x=1$ 标记一项，该项分母被消去。放大其余积分域得到
$$
 \sum_{j\ge1}\int\prod_i|1-e^{ivu_i}|\,d\nu_{j,x}
 \le\frac2x\exp\left(\int_0^x|1-e^{ivt}|\,dt/t\right)
 \ll_x(1+|v|)^{4/\pi}.
$$
最后一步用 $2|\sin(t/2)|$ 的周期均值 $4/\pi$，去均值后的原函数有界。对任一固定剖面，端点沿切线延拓再光滑截断，$\widehat F(v)\ll_F(1+|v|)^{-3}$。因 $4/\pi<2$，绝对可积，Fourier 反演给
$$
 \sum_{j\ge1}\int\mathcal D_uF\,d\nu_{j,1}=-F'(0).
$$
这同时证明这里所需的绝对收敛。对 $g$ 右端为零，故连续正负部质量均为 $V(g)/2$。在固定下限取 $T=(\mathcal D_ug)_-$，以非负部记号 $z_-=\max(-z,0)$。该测试在有限层连续有界、对称，可在其余层置零。P2 Theorem A 只给极限测度支配，系数 4 作用在负部上。由第三节替换、N20 和单调收敛，
$$
 \liminf M(g)\ge-4\sum_j\int(\mathcal D_ug)_-d\nu_{j,1}=-2V(g).
$$
同理上极限不超过 $2V(g)$。偶数层 $\mathcal D_ug=0$，奇数 $j\ge3$ 有 $2\mathcal D_uf=-\mathcal D_ug$，$j=1$ 有 $\mathcal D_uf=1/2$，故 $f$ 在偶数层的连续净矩为 $1/2$。这只确定连续基准。

## 五　正性与素数幂

P1 A 给 $V(g)\le V_A=0.496281440277914$。由 (2)
$$
 \liminf G/(SH)\ge0.007437119444172-\limsup C_H .
$$
因此严格充分条件等价写为 $\limsup E_H<0.503718559722086$。若 $\limsup C_H\le0.007$，归一化下极限至少 $0.000437119444172$。任一侧是真素数幂（指数至少 2）的总贡献至多 $O(\sqrt H L^3)=o(SH)$。每对真素数权至多 $L^2$，故正余量将给出对所有充分大的 $n$ 至少 $\gg SH/L^2$ 个有序素数对。阈值恰取等号时没有正余量保证。精确小数断言见 verification/budget.py 及其日志。

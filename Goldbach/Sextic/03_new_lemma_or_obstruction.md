# N116　六次幂反射的特征扭转与有符号双线性估计

**本轮纸面结果，待独立复审。** 只假设 Dirichlet GRH。以下证明一个可直接用于 02 式 (3) 的消去定理。它保留临界分母上的高导子相关，未证明其所需上界。记 $e(x)=\exp(2\pi i x)$，$Q=\sqrt H$。$H^{o(1)}$ 型上界均指对任意固定 $\epsilon>0$ 允许 $O_\epsilon(H^\epsilon)$，有限次相乘时重新分配指数。不同于 02 的 Vaughan 参数，本文另取任意固定 $0<\kappa<1/20$。

## 1　精确反射与扭转

令
$$
 P(t)=(\mu_{>U}*\Lambda_{>V}*1)(t),\quad
 T_B=\sum_{m+t=H}w(m)B(t),\qquad B=\Lambda\ \text{或}\ P .
$$
各变量为正整数，$w$ 如 02。$T_\Lambda=SH C_H/L$，$T_P=T$。对每个充分大的 $n$ 自由选择一个模 $R=n^4$ 的本原 Dirichlet 特征 $\lambda$。存在性可逐素数幂取在最后一级约化核上非平凡的特征再用 CRT，因每个指数至少 4。关键不等式为
$$
 R>2Q,\qquad R\mid n^6/d\quad (d\mid\operatorname{rad}(n)).
$$
对任一有贡献的反射对，令 $d=(m,n^6)=(t,n^6)$。因 $\mu(m)\ne0$，有 $d\mid\operatorname{rad}(n)$，而且 $(m/d,n)=(t/d,n)=1$。反过来，若 $k+l=H_d=H/d$ 且 $k,l$ 均与 $n$ 互素，则 $(dk,n^6)=(dl,n^6)=d$，并且
$$
 \overline{\lambda(-k)}\lambda(l)=1 .
$$
所有特征在非单位上取零。所以对任意这样的 $\lambda$ 都有严格恒等式
$$
 T_B=\sum_{d\mid\operatorname{rad}(n)}
 \sum_{k+l=H_d} w(dk)\overline{\lambda(-k)}B(dl)\lambda(l). \tag{6}
$$
对 $B=P$，若把非互素对直接删去则缺少证明。(6) 保留了它们。$d>H^\kappa$ 的所有项总计 $O(H^{1-\kappa+o(1)})$，用 $|B(t)|+|w(t)|\ll H^{o(1)}$ 和 $\tau(n)=H^{o(1)}$。对 $B=\Lambda$ 可只留 $d=1$，因为 $d>1$ 时 $t$ 必为底数整除 $n$ 的素数幂，仅 $O(L^2)$ 项。

令
$$
 W_d(\alpha)=\sum_{k<H_d}w(dk)\overline{\lambda(-k)}e(k\alpha),\qquad
 P_{d,B}(\alpha)=\sum_{l<H_d}B(dl)\lambda(l)e(l\alpha).
$$
虽然后面在 $m+t=H$ 之外展开，也始终使用 (6) 中各自的权。对任一分母 $q\le2Q$、$a\in U_q=(\mathbb Z/q\mathbb Z)^\times$ 和实数 $\beta$，将 $A=W_d$ 或 $P_{d,B}$ 变换为
$$
 \widehat A_q(\chi,\beta)=\frac1{\sqrt{\varphi(q)}}
 \sum_{a\in U_q}\overline{\chi(a)} A(a/q+\beta).
$$
$\chi$ 遍历模 $q$ 的全部特征，含诱导特征。模 1 采用平凡群约定。

**扭转均方引理。** 一致于以上数据、两类 $B$、各 $\chi$ 及所有 $D\ge1$，
$$
 \int_{|\beta|\le D/H}|\widehat A_q(\chi,\beta)|^2\,d\beta
 \ll_\epsilon H^\epsilon D. \tag{7}
$$
无须对 $n$、$\lambda$ 或 $\chi$ 求平均。下面先证明 (7)，再组装有符号估计。

## 2　Dirichlet 级数控制

### 2.1　所需 GRH 推论

对非主特征 $\theta\bmod M$、任意固定 $0<\eta<1/4$、$\sigma\ge1/2+\eta$，有
$$
 |L(s,\theta)|+|1/L(s,\theta)|+|(L'/L)(s,\theta)|
 \ll_{\eta,\epsilon}(M(3+|\Im s|))^\epsilon . \tag{8}
$$
为说明一致性，给出推导。先在以 $2+i t$ 为心、半径 $3/2-\eta/8$ 的圆盘中取由右侧 Euler 级数确定的 $\log L$。GRH 保证无零点，非主性排除了极点。非主特征部分和至多为 $M$，分部求和给 $|L|\ll M(3+|t|)$，故 $\Re\log L$ 至多为对数级，中心的对数有界。Borel–Carathéodory 给半径 $3/2-\eta/4$ 上 $|\log L|\ll_\eta\log(M(3+|t|))$。半径 $1/2$ 上为 $O(1)$。Hadamard 三圆定理在半径 $3/2-\eta/2$ 给严格小于一次的对数幂。再缩到 $3/2-\eta$ 并用 Cauchy 导数估计即得 (8)，更右侧直接用绝对收敛。对诱导特征同一证明适用。对 $\zeta$ 的倒数，改对 $\zeta(s)(s-1)/(s+1)$ 应用相同证明，$\zeta(s)=s/(s-1)-s\int_1^\infty\{x\}x^{-s-1}dx$ 给所需多项式界。故主特征的 $1/L$ 也满足相应界，删去有限 Euler 因子的损失由 $\prod_{p|b}(1-p^{-1/2-\eta})^{-1}\ll_{\eta,\epsilon} b^\epsilon$ 控制。

以下各模数和整数参数均至多为 $H$ 的固定幂。若 $r\mid q$，$\xi$ 为模 $r$ 的任意特征，则 $\theta=\lambda^{\pm1}\xi$ 不能为主特征。否则本原导子 $R$ 必整除 $r\le2Q<R$。与其他主特征相乘仍非主。这一步没有假设 $(r,n)=1$。

### 2.2　带固定倍数的级数

对 $b\le H$ 和上述非主 $\theta$，考虑
$$
 F_{b,\theta}(s)=\sum_{k\ge1} a(bk)\theta(k)k^{-s},\qquad
 a=\mu Df,\ \Lambda,\ P ,
$$
此处先去掉硬端点，$f$ 在右侧延拓为零。断言该级数从 $\sigma>1$ 全纯延拓到 $\sigma>1/2$，且
$$
 F_{b,\theta}(s)\ll_{\eta,\epsilon} H^\epsilon (1+|\Im s|)^\epsilon
 \quad(\sigma\ge1/2+\eta). \tag{9}
$$

**第一类。** 取 01 所用的紧支撑延拓，约定 $f(t)=(2\pi)^{-1}\int\widehat f(v)e^{ivt}dv$，$\widehat f(v)\ll(1+|v|)^{-3}$。若 $b$ 非平方自由则全零。否则写
$$
 h_v(k)=\mu(k)\prod_{p|k}(1-p^{iv/L}),\qquad
 \mu(bk)Df(bk)=(2\pi)^{-1}\int\widehat f(v) h_v(b)h_v(k)\mathbf1_{(b,k)=1}\,dv .
$$
对 $p\nmid b$，局部因子为 $1+(p^{iv/L}-1)\theta(p)p^{-s}$。提取
$L^{(b)}(s-iv/L,\theta)/L^{(b)}(s,\theta)$，上标指两者均删去 $p\mid b$。剩余因子是
$$
 [1+(p^{iv/L}-1)y](1-p^{iv/L}y)/(1-y)=1+O_\eta(p^{-2\sigma}),\quad y=\theta(p)p^{-s}.
$$
无需反演可能为零的 $h_v$ 局部因子。由 (8)、$|h_v(b)|\le\tau(b)$ 及频率衰减，积分在紧集上一致收敛且满足 (9)。这里保留全部频率。

**第二类。** $b=1$ 时用 $-L'/L$，$b>1$ 时只有 $b$ 为素数幂才能非零，剩下至多是单素数的几何级数乘 $\log p$。

**用于第三类的截断事实。** 若某上述级数满足 (9)，系数为 $O_\epsilon((Hk)^\epsilon)$，则删去 $k\le N\le H$ 后在同一类固定半平面也满足 (9)。为证之，对有限前缀用 Perron，端点取 $X=\lfloor N\rfloor+1/2$，积分变量 $z$ 的实部从 2 移到 $c=\eta/4$，高度 $T=(H(3+|\Im s|))^{10}$。实际要得到任意小幂时取 $c=\min(\eta/4,\epsilon/10)$。初线硬截断误差由逐项核误差
$$
 \ll (X/k)^2\min(1,(T|\log(X/k)|)^{-1})
$$
求和得到 $O(H^{4}/T)$，因半整数距离给 $|\log(X/k)|^{-1}\ll H$。水平边用 (9) 和 $1/T$，新竖线用 $X^c\log(2T)$ 乘 (9) 的上界，内部指数取得足够小即可。若 $N<1$ 则无前缀。

**第三类。** 在 $x_1x_2x_3=bk$ 依次取 $b_1=(x_1,b)$，$b_2=(x_2,b/b_1)$，$b_3=b/(b_1b_2)$。写 $x_i=b_i t_i$，则 $\prod t_i=k$，限制恰为 $(t_1,b_2b_3)=(t_2,b_3)=1$。故求和分成 $b_1b_2b_3=b$ 的 $H^{o(1)}$ 个三重乘积。第一因子由 $\mu(b_1t_1)$ 给出，或全零，或为 $\mu(b_1)$ 乘删有限因子的 $1/L$，另删 $t_1\le U/b_1$。第二因子同第二类，附加互素性并删 $t_2\le V/b_2$。第三因子是 $L(s,\theta)$。截断事实和 (8) 证明 (9)。本步骤只估计扭转后的系数，没有重新做 Vaughan Type-I 消除。

### 2.3　从竖线到短频段

设 $g\mid q,\ (g,n)=1$，$b=dg$，只考虑 $g<H_d$。令 $I$ 是 $[1,H_d/g]$ 内任一整数区间。由 (9) 推出
$$
 \int_{|\beta|\le D/H}
 \left|\sum_{k\in I}a(bk)\theta(k)e(gk\beta)\right|^2 d\beta
 \ll_\epsilon H^\epsilon D/g . \tag{10}
$$
先取 $1\le D\le H$。在 $k\asymp X$ 取固定 $\psi\in C_c^\infty((1/2,3))$，并允许系数乘 $(k/X)^{i v}$。令 $z=gX\beta$。Mellin 反演并移到 $\sigma=1/2+\eta$，得光滑和
$$
 \frac{X^\sigma}{2\pi}\int_\mathbb R F_{b,\theta}(\sigma+i t-i v)X^{i(t-v)}
 \left[\int_0^\infty\psi(u)u^{\sigma-1+it}e(zu)\,du\right]dt .
$$
固定 $z$ 时反复分部积分给移线所需的衰减。令 $T=H^\eta(1+DgX/H)$，在目标区间可将 $|t|>T$ 的尾以任意幂压小，因括号绝对值 $\ll_N(1+|z|)^N(1+|t|)^{-N}$，取 $N$ 依 $\eta$ 足够大即可，另允许 $(1+|v|)^\epsilon$。对保留部分把 $z$ 积分放大至全实轴，先对 $z$ 用 Plancherel，再对 $\log u$ 用 Plancherel。$u$ 紧含于正半轴，故所求平方积分至多为常数乘
$$
 \frac{X^{2\sigma}}{gX}\int_{-T}^T|F_{b,\theta}(\sigma+i t-i v)|^2 dt
 \ll H^{O(\eta)+O(\epsilon)}(1+|v|)^{2\epsilon}D/g .
$$
因 $gX\le H$，这里 $T\le 2H^\eta D$。选内部指数和 $\eta$ 充分小。

为处理硬端点，在 $[X,2X)$ 内取实际整数段，令 $\psi=1$ 于 $[1,2]$。在 $\log(k/X)$ 坐标以邻近半整数为端点，平滑过渡宽度取 $1/(100X)$，不改变任何整数点取值。固定周期 10 延拓，支撑选在 $\psi$ 的有效区间内，$X$ 小时有限项直接处理。所得 Fourier 系数满足 $|c_j|\ll\min(1,1/|j|,X/j^2)$，由一阶、二阶导数的 $L^1$ 范数 $O(1),O(X)$ 即得。因此带 $(1+|j|)^\epsilon$ 的绝对和为 $O_\epsilon(H^{2\epsilon})$。用均方范数的三角不等式并合并 $O(L)$ 个二进段，得到 (10)。$D>H$ 时可用周期 1 与 Parseval，因整数段至多 $H/g$ 项。全部端点可依 $d,g$ 变化。

### 2.4　加法分子上的正交性

将 $A$ 的整数变量按与 $q$ 的最大公因数 $g$ 分组，令 $r=q/g$。若 $(g,n)>1$ 则该组为零。否则变量为 $gk$，$(k,r)=1$。约化 $U_q\to U_r$ 满射。若 $\chi$ 不从 $U_r$ 诱导则该组为零，否则令诱导源为 $\chi_r$。由换元，分子 Fourier 变换的该组等于模为 1 的固定因子乘
$$
 \frac{\sqrt{\varphi(q)}}{\varphi(r)}\tau_r(\overline{\chi_r})
 \sum_{k\in I}a(dgk)\lambda^{\pm1}(k)\chi_r(k)e(gk\beta).
$$
其中 $\tau_r(\xi)=\sum_{x\in U_r}\xi(x)e(x/r)$。由对 $k\bmod r$ 的加法 Parseval 并只保留 $(k,r)=1$，得 $|\tau_r(\xi)|\le\sqrt r$，主特征时为 $\mu(r)$。故上式前因子至多 $H^{o(1)}\sqrt g$，与 (10) 的 $1/g$ 在平方后抵消。至多 $\tau(q)$ 组，(7) 得证。

## 3　如何回到原圆法宽弧

本节只用未扭转的 $W(\alpha)=\sum w(m)e(m\alpha)$，作为对 EH v4 宽弧结论的独立检验。此处不使用 (6) 的插入，因任意弧子集上的积分并不在插入前后保持相等。

对 $q\le2Q$，非主 $\chi$ 仍满足 (7)，因为 2.4 中诱导源仍非主。对主特征，以有限除数展开替代 2.2 的第一类。若 $g$ 平方自由，对主特征 $\theta$ 有
$$
 \sum_{k\ge1}\mu(gk)Df(gk)\theta(k)k^{-s}
 =\mu(g)\sum_{b_0|g}\mu(b_0)
 \sum_{(b_1,g)=1}
 \frac{\mu^2(b_1)\theta(b_1)}{b_1^s}
 f\left(\frac{\log(b_0 b_1)}L\right)
 \frac{1}{L^{(gb_1)}(s,\theta)}.
$$
确实 $k$ 须与 $g$ 互素，写 $k=b_1j$ 后 $j$ 与 $gb_1$ 互素，两个 $\mu(b_1)$ 合成 $\mu^2(b_1)$。若 $g$ 非平方自由则为零。因 $b_1\le H^\gamma$，式 (9) 右端只多 $H^{\gamma/2}$，故主特征平方积分至多 $H^{\gamma+o(1)}D$。分子正交给
$$
 \sum_{a\in U_q}\int_{|\beta|\le D/H}|W(a/q+\beta)|^2d\beta
 \ll H^{o(1)}D(q+H^\gamma). \tag{11}
$$

**推论。** 记 $\mathcal M$ 为 $q\le QH^{-\kappa}$、$a\in U_q$、$|\alpha-a/q|\le c/(qQ)$ 的圆上并集，$c>0$ 固定。对任一可测子集 $\mathcal E\subset\mathcal M$ 及 $B=\Lambda,P$，
$$
 \frac L{SH}\int_{\mathcal E}|W(\alpha)\sum_{t<H}B(t)e(t\alpha)|\,d\alpha
 \ll H^{-\min(\kappa,\,1/2-\gamma)/2+o(1)}. \tag{12}
$$
因为取 $D=\max(1,cQ/q)$，(11) 求和给 $H^{o(1)}(H^{1-\kappa}+H^{1/2+\gamma})$，另一侧 Parseval 至多 $H^{1+o(1)}$，再用 Cauchy。这里 $1/2-\gamma=10^{-4}>0$。此证对 $q\le H^{1/6-\delta}$、半宽 $H^{1/6-\delta}/H$，以及 $q\le H^{1/3-\delta}$、半宽 $L^A/H$ 均适用。

还可放宽到原始均匀半宽 $D/H$，其中 $q\le M\le QH^{-\kappa}$ 且 $1\le D\le H$，$M^2D\le H^{1-\kappa}$，此处取 $B=\Lambda$。证明只需补上 $1/(qQ)<|\beta|\le D/H$ 的部分。素数侧分子变换中，$g>1$ 的所有项来自底数整除 $q$ 的素数幂，原加法和逐点 $O(L^2)$，故总平方积分 $\ll M^2DL^4/H$。$g=1$ 的非主特征由 (8)–(10) 贡献 $\ll H^{o(1)}M^2D$。对 $g=1$ 的主特征，把对应级数 $-L'/L$ 写成 $\zeta(s)$ 加上全纯余项。余项满足 (9)，因为极点留数抵消，删素数因子至多带来 $H^{o(1)}$，2.1 的修正 $\zeta$ 的对数导数估计及极点邻域最大模原理适用。余项照用 (10)。主项变为
$$
 \frac{\mu(q)}{\sqrt{\varphi(q)}}\sum_{t<H}e(t\beta).
$$
由 $M^2D\le H^{1-\kappa}$ 知 $D/H<1/2$ 于大 $H$。在所补部分平方积分至多 $O(qQ/\varphi(q))$，求和 $\ll H^{o(1)}MQ$。素数侧获幂次节省，$W$ 侧用全圆 Parseval 即可。故 $M=D=H^{1/3-\delta}$ 也成立。两段使用不同一侧的平方积分，避免了旧混合误差。

## 4　含全部端点的加法检测

为使下一步每个分母的分子权完全相同，采用光滑除数检测。给出推导以固定常数。取非负 $\omega\in C_c^\infty((1,2))$，$\int\omega=1$，$M_Q=\sum_{j\ge1}\omega(j/Q)=Q+O(1)$。取实偶 $\Psi\in C_c^\infty((-2,2))$，在 $[-1,1]$ 恒为 1。定义
$$
 h_x(y)=\Psi(y)\sum_{j\ge1}\frac{\omega(xj)-\omega(|y|/(xj))}{xj},
 \qquad \widehat h_x(v)=\int h_x(y)e(-vy)\,dy .
$$
对整数 $|b|\le H$，
$$
 \mathbf1_{b=0}=\frac1{Q M_Q}\sum_{q\le2Q}\sum_{a\in U_q}e(ab/q)h_{q/Q}(b/H). \tag{13}
$$
确实 $\sum_{j|b,j>0}[\omega(j/Q)-\omega(|b|/(jQ))]$ 对 $b\ne0$ 由互补除数相消，$b=0$ 则等于 $M_Q$。将 $j\mid b$ 用 $j^{-1}\sum_{a\bmod j}e(ab/j)$ 展开并约分，得到 (13)。这是经典 Heath-Brown 型 $\delta$ 方法的一个归一化。

对 $0<x\le2$ 及任意整数 $N\ge0$，
$$
 |\widehat h_x(v)|\ll_N(1+x|v|)^{-N}. \tag{14}
$$
证明如下。当 $|y|\le x$，第二项为零，第一项大小 $O(1/x)$。当 $x\le |y|\le2$，令 $F(t)=\omega(t)/t,\ J(t)=\omega(1/t)/t$，零延拓。两和分别为 $\sum F(xj)$ 和 $|y|^{-1}\sum J(xj/|y|)$。两积分相等，Poisson 求和的零频正好抵消。对 $y>0$，第二和的 $b$ 阶导数为 $y^{-1-b}\sum J_b(xj/y)$，其中 $J_0=J,\ J_{b+1}=-(1+b)J_b-tJ_b'$。$b\ge1$ 时 $\int J_b=0$，由分部积分可见。对光滑紧支撑函数 $A$ 有 $\sum_{j\in\mathbb Z}A(jz)=z^{-1}\int A+O_N(z^N)$ 于 $0<z\le 2$。故在该段零阶误差 $\ll_N x^N+|y|^{-1}(x/|y|)^N$，高阶误差 $\ll_{b,N}|y|^{-1-b}(x/|y|)^N$。乘以 $\Psi$ 并积分，得 $\|h_x^{(b)}\|_1\ll_b x^{-b}$。Fourier 分部积分给 (14)。

令
$$
 K_{q,d}(\chi,\psi)=\frac1{\varphi(q)}
 \sum_{a\in U_q}\chi(a)\psi(a)e(-aH_d/q).
$$
这是两个单位 Fourier 矩阵夹一个模 1 对角阵，故算子范数为 1。将 (13) 用于 $b=k+l-H_d$，作 Fourier 反演，换元 $v=H\beta$。于是 (6) 精确等于
$$
 \frac Q{M_Q}\sum_d\sum_{q\le2Q}
 \int_{\mathbb R}\widehat h_{q/Q}(H\beta)e(-H_d\beta)
 \sum_{\chi,\psi\bmod q}
 \widehat{W_d}_q(\chi,\beta)K_{q,d}(\chi,\psi)
 \widehat{P_{d,B}}_q(\psi,\beta)\,d\beta . \tag{15}
$$
外和暂取全部 $d\mid\operatorname{rad}(n)$。这是双线性式，两个帽子之间没有复共轭。最终可取实部。由 (7)、(14) 按 $|\beta|\asymp 2^j Q/(qH)$ 分段，并含中心段，任一侧、任一特征有
$$
 \int_{\mathbb R}|\widehat h_{q/Q}(H\beta)|\,|\widehat A_q(\chi,\beta)|^2d\beta
 \ll H^{o(1)} Q/q . \tag{16}
$$
因 $Q/q\ge1/2$，中心段可扩大至 $D\ge1$。若在 (15) 中用算子范数至多 $N_q$ 的矩阵，并只保留 $r_q$ 行、$s_q$ 列，则每个 $d,q$ 的积分绝对值
$$
 \ll H^{o(1)}(Q/q)\sqrt{r_q s_q}\,N_q . \tag{17}
$$
特别地全阵为 $O(H^{o(1)}Q)$。故 $q\le QH^{-\kappa}$ 成本为 $O(H^{1-\kappa+o(1)})$。$|\beta|>H^\kappa Q/(qH)$ 的总成本可按 (14) 任意幂压小。尚无分母间取消假设。

## 5　局部低阶关系的有符号消去

设
$$
 q=s b,\qquad s=\prod_{\substack{p\parallel q\\p\nmid 2n}}p .
$$
$s$ 平方自由，$(s,b)=1$。先删去 $b>H^\kappa$ 的分母。其数量至多 $QH^{-\kappa/2+o(1)}$。事实上对任意固定 $\epsilon>0$，可用的 $b$ 满足
$$
 \sum_b b^{-1/2-\epsilon}
 \le \prod_{p\mid 2n}(1-p^{-1/2-\epsilon})^{-1}
 \prod_{p\nmid 2n}\left(1+\sum_{e\ge2}p^{-e(1/2+\epsilon)}\right)
 \ll_\epsilon H^\epsilon .
$$
用 $\sum_{b>H^\kappa}2Q/b$ 即可。由 (17) 其贡献 $\ll H^{1-\kappa/2+o(1)}$。此计数只作辅助，真正的相位估计如下。

对 $p\mid s$，以 $\chi_p,\psi_p$ 表示 CRT 分量。取 $J_p=6+\lfloor p^{1/5}\rfloor$。定义三个平方自由因子
$$
 D_1(\chi)=\prod_{\substack{p\mid s\\ \operatorname{ord}(\chi_p)\le J_p}}p,\qquad
 D_2(\psi)=\prod_{\substack{p\mid s\\ \operatorname{ord}(\psi_p)\le J_p}}p,
$$
$$
 D_{12}(\chi,\psi)=
 \prod_{\substack{p\mid s\\ \exists\,1\le |i|,|j|\le J_p:\ \chi_p^i\psi_p^j=1}}p .
$$
最后的指数可逐素数选择，允许异号。以下分别删去 $D_1,D_2,D_{12}$ 大于 $H^\kappa$ 的部分。

**单侧低阶。** 在循环群 $\widehat U_p$ 中，阶不超过 $J_p$ 的特征数至多
$$
 \sum_{j=1}^{J_p}(j,p-1)\le J_p\tau(p-1)\ll_\epsilon p^{1/5+\epsilon}.
$$
不等式由 $(j,m)=\sum_{d\mid(j,m)}\varphi(d)$ 求和。固定 $D\mid s$，要求所有 $p\mid D$ 都是这类分量，占比至多 $D^{-4/5+o(1)}$，这里及下文连乘中的常数 $C_\epsilon^{\omega(q)}\ll_\epsilon H^{o(1)}$。故坏行数或坏列数 $\ll qH^{-4\kappa/5+o(1)}$。逐侧正交投影不增加算子范数。由 (17) 总成本 $\ll H^{1-2\kappa/5+o(1)}$。

**两侧的关系。** CRT 给出 $K_{q,d}$ 的张量分解；在 $p\mid s$ 处局部矩阵为
$$
 K_p(\xi,\zeta)=\frac1{p-1}\sum_{a\ne0\bmod p}\xi(a)\zeta(a)e(-a h_p/p),
 \qquad h_p\equiv H_d(q/p)^{-1}\pmod p .
$$
$h_p\ne0$，故各元模至多 $\sqrt p/(p-1)$。令 $M_p$ 只保留上述两侧有关系的元素。对固定 $\xi$ 和 $i,j$，方程 $\zeta^j=\xi^{-i}$ 的解数至多 $(j,p-1)$。因此每行、每列非零项数至多 $4J_p^2\tau(p-1)$。由行列绝对和的 Schur 界，
$$
 \|M_p\|_{\rm op}\ll_\epsilon p^{-1/10+\epsilon},
 \qquad \|K_p-M_p\|_{\rm op}\le1+O_\epsilon(p^{-1/10+\epsilon}).
$$
对恰好 $D_{12}=D$ 的矩阵，在 $p\mid D$ 取 $M_p$，在其余 $p\mid s$ 取 $K_p-M_p$，在模 $b$ 分量保留原酉阵。按张量积范数相乘，得 $\ll H^{o(1)} D^{-1/10}$。对 $D>H^\kappa$ 求和只有 $\tau(q)$ 项。再在左右乘此前保留行列的投影，仍有
$$
 \|K_{q,d}\ \text{限于 }D_{12}>H^\kappa\ \text{的矩阵}\|_{\rm op}
 \ll H^{-\kappa/10+o(1)} . \tag{18}
$$
由 (17) 及 $\sum_{q\le2Q} Q\ll H$ 得总成本 $O(H^{1-\kappa/10+o(1)})$。这一步只对稀少的关系元取绝对值，其余素数上的完整矩阵必须保留相位。若先对全部项取绝对值，局部酉阵的界 1 就会丢失。

## 6　得到的定理与尚欠的一步

令 $\mathcal R_B(n,\lambda,\kappa)$ 为 (15) 右边的实部，但只保留以下条件，并保留 $Q/M_Q$ 因子。

- $d\mid\operatorname{rad}(n),\ d\le H^\kappa$。若 $B=\Lambda$ 则取 $d=1$。
- $QH^{-\kappa}<q\le2Q$，$b=q/s\le H^\kappa$，$|\beta|\le H^\kappa/(qQ)$。
- $D_1(\chi),D_2(\psi),D_{12}(\chi,\psi)\le H^\kappa$。

**有符号消去定理。** 对任意固定 $0<\kappa<1/20$，沿全部整数 $n\to\infty$，一致于模 $n^4$ 的任一本原 $\lambda$，
$$
 T_B=\mathcal R_B(n,\lambda,\kappa)+O_{\kappa,\epsilon}(H^{1-\kappa/10+\epsilon}) \qquad (B=\Lambda,P). \tag{19}
$$
这是 (6)–(18) 的合并。将它接上 02 式 (3)，对任一选择都有
$$
 \boxed{\displaystyle C_{2n^6}=\frac{L}{SH}\mathcal R_B(n,\lambda,\kappa)+o(1).} \tag{20}
$$
取 $B=\Lambda$ 时 (19) 不需要冻结的 Type-I，取 $B=P$ 时 (19) 是对真正的双线性和的结论，(20) 使用冻结的 Type-I。这里先固定 $\kappa$ 再令 $n$ 增大；没有令 $\kappa$ 随 $H$ 任意趋零。

剩余项的局部相位可以明确读出。若 $\rho=\chi_p\psi_p$，则
$$
 K_p(\chi_p,\psi_p)=\frac{\tau_p(\rho)}{p-1}
 \overline{\rho}\big(-2d^{-1}(q/p)^{-1}\big)\,
 \overline{\rho}^{\,6}(n).
$$
这利用了 $H=2n^6$。任一保留对在积至少 $q/H^{4\kappa}$ 的素数上，两侧阶均大于 $J_p$，且不存在所列局部短关系。特别地，$\chi,\psi,(\chi\psi)^6$ 的导子各至少 $q/H^{2\kappa}$，最后一个结论取 $i=j=6$。所以六次幂相位退化为常数的低阶部分已经消去。没有证明其余相位在单个 $n$ 处等分布。

**仍需证明的单侧式**为对某个固定 $\kappa$ 和任一可选本原特征序列，
$$
 \limsup_{n\to\infty}\frac L{SH}\mathcal R_P(n,\lambda,\kappa)<0.007437119444172 . \tag{21}
$$
以 $\Lambda$ 代替 $P$ 等价，只保留 $d=1$。目标 $\le0.007$ 也足够。(20) 的误差一致，故可以逐 $n$ 取最小值或对任意概率权作平均，但平均并不自动给出节省。上述所有被删部分只耗 $o(1)$ 的归一化预算。

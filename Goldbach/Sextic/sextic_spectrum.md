# N116 真实 Möbius 样条的主特征留数和短弧能量

2026-12-14 · PAPER-SELF。假设 Dirichlet GRH。依赖 03 稿 §2.1 的标准 L 函数估计及离散稿的 Weyl 差分。不需要任何乘性代理或新素数对猜想。无 Lean。

## 1　结论

令 $H\to\infty$，$L=\log H$。固定 N27 导出的 f，支撑右端 $\gamma=.4999$，在负轴作紧支撑 $C^1$ 分段光滑延拓，二阶导数有界变差。令 $I\subset[1,2H]$ 任意整数区间，
$$ W(\alpha)=\sum_{m\in I}\mu(m)D_H f(m)e(m\alpha),\qquad D_H f(m)=\sum_{d\mid m}\mu(d)f(\log d/L). $$
在 $1\le q\le H,1\le D\le H$ 有
$$
 \boxed{\sum_{a\in U_q}\int_{|\beta|\le D/H}|W(a/q+\beta)|^2d\beta
 \ll_{f,\epsilon} H^\epsilon(qD+H^\gamma).} \tag{1}
$$
旧 03 §3 式 (11) 给 $H^\epsilon D(q+H^\gamma)$。改动是主特征额外项不再乘频宽 D。这里不插入 $n^4$ 特征。模 1 用平凡群约定。

设 $1/H\le\Delta\le1/4$。Dirichlet 逼近半径 $R=\lfloor\Delta^{-1/2}\rfloor$ 给 $q\le R$ 且 $\|\theta-a/q\|\le1/(qR)$。代入 (1)，必要时若半宽超过 1 用全圆 Parseval，得到
$$
 \sup_\theta \int_{\|\alpha-\theta\|\le\Delta}|W(\alpha)|^2d\alpha
 \ll_{f,\epsilon}H^\epsilon(H\sqrt\Delta+H^\gamma)\ll H^{1+\epsilon}\sqrt\Delta. \tag{2}
$$
这里用 $R\le\sqrt H$ 及 $\gamma<1/2$。对非等宽的分母族，也可直接将 (1) 逐分母相加。

## 2　按最大公因数分解

如 03 §2.4，对模 q 单位分子做酉特征变换。按 $g=(m,q),r=q/g$ 分组。非平方自由 g 无贡献。只有从模 r 诱导的特征能出现，设其源为 χ。该组在变换后为模 1 因子乘
$$
 \frac{\sqrt{\varphi(q)}}{\varphi(r)}\tau_r(\bar\chi)
 \sum_{gk\in I}\mu(gk)D_Hf(gk)\chi(k)e(gk\beta).
$$
前因子模 $\le H^{o(1)}\sqrt g$，模 r 特征至多 r 个，主特征只有一个。故经约数次 Cauchy 与 Parseval，只需证明内和的积分上界
$$ H^{o(1)}(D+1_{\chi=1}H^\gamma)/g. \tag{3} $$

## 3　分频移线，先保留极点

写 $f(u)=\int \widehat f(v)e^{ivu}dv/(2\pi)$。对实 v 令 $h_v(k)=\mu(k)\prod_{p\mid k}(1-p^{iv/L})$。内和系数是 $h_v(g)h_v(k)1_{(k,g)=1}\chi(k)$ 关于该 Fourier 权的积分。固定 v 的 Dirichlet 级数为
$$
 B_v(s)=h_v(g)\frac{L^{(g)}(s-iv/L,\chi)}{L^{(g)}(s,\chi)}
 \prod_{p\nmid gr}\frac{(1+(p^{iv/L}-1)y_p)(1-p^{iv/L}y_p)}{1-y_p},
 \qquad y_p=\chi(p)p^{-s}.
$$
这是 03 §2.2 的逐频恒等式。符号 $L^{(g)}$ 表示删除 g 的 Euler 因子。乘积在 $\Re s\ge1/2+\eta$ 对实 v 一致绝对收敛。对主特征有可能的单极点 $s_0=1+iv/L$，留数记 $R(v)$（可为零）。在固定竖线 $\sigma=1/2+\eta,0<\eta<1/4$，由 GRH 对任意小 $\xi>0$，
$$ |B_v(\sigma+it)|\ll_{\eta,\xi}(H(3+|t|+|v|))^\xi . $$
主特征的分子与极点距离至少 $1/4$，倒数的零点无碍。

给出竖线贡献细节，特别区分它与留数。令一段 $k\asymp K$，$K\ge1,gK\le2H$，用固定平滑 $\psi$ 支撑于 $[1/2,3]$，并允许乘 $k^{iu}$。对 $\psi(k/K)k^{iu}e(gk\beta)$ 作 Mellin 反演，从 2 移至 σ。保留竖线项和主特征留数
$$ R(v)\int_0^\infty\psi(x/K)x^{iu+iv/L} e(gx\beta)dx. $$
在积分变量平移后竖线项为
$$
 \frac{K^{\sigma}}{2\pi}\int B_v(\sigma+i(t-u))K^{it}
 \left(\int\psi(x)x^{\sigma-1+it}e(gK\beta x)dx\right)dt .
$$
符号约定来自对 $k^{iu}$ 先并入 Dirichlet 级数。取 $T=H^\eta(1+DgK/H)$，$|t|>T$ 部分反复分部积分得任意负幂，允许 $O((1+|u|+|v|)^\xi)$。移线先对固定 u,v 取高度趋于无穷。截断后先对 $gK\beta$ 扩至全线用 Plancherel，再对 $\log x$ 用 Plancherel，竖线项的局部平方积分至多
$$
 \ll \frac{K^{2\sigma}}{gK}T H^{O(\xi)}(1+|u|+|v|)^{2\xi}
 \ll H^{O(\eta+\xi)}(1+|u|+|v|)^{2\xi}D/g .
$$

按 03 §2.3 在 $\log(k/K)$ 上用周期 10 的光滑硬截断（端点半整数，过渡宽 $1/(100K)$），$\psi=1$ 于 $[1,2]$，把 $I/g$ 与该二进段的交表示为此类调制之和。系数 $\ll\min(1,1/|j|,K/j^2)$，频率 $u=2\pi j/10$。逐段的连续截断函数记 $\Psi_K(x)$，对整数样点取所需值，支撑 $[K/2,3K]$，可令 $|\Psi_K|\le1$；最小的有界 K 段可直接按有限项处理。按积分二范数三角不等式对 j、v 和二进段求和，利用 $|\widehat f(v)|\ll(1+|v|)^{-3}$，得竖线贡献 $H^{o(1)}D/g$（平方）。对留数则先重组 j 的连续截断，不对 v 取绝对值。

## 4　极点密度的频移

对主特征，令 $z_p=p^{-1-iv/L}$。代入 $s_0$ 后
$$
 R(v)=h_v(g)\prod_{p\mid gr}(1-p^{-1})
 \frac1{\zeta^{(gr)}(1+iv/L)}
 \prod_{p\nmid gr}\frac{(1+1/p-z_p)(1-1/p)}{1-z_p}.
$$
最后因子等于 $1+(z_p/p-1/p^2)/(1-z_p)$。令 $v=t+iaL$，$0\le a\le1/2-\eta$。于是 $|z_p|=p^{-1+a}$，误差 $O(p^{-2+a})$，一致可和。$|h_v(g)|\le\tau(g)$，因为 $|p^{iv/L}|\le1$。由 GRH 及有限删因子估计，$R(v)$ 在整个带内全纯，且 $\ll_{\eta,\xi}(H(3+|t|))^\xi$。这一步只延拓留数，没有断言整个 $B_v$ 对复 v 满足原来的竖线估计。

总留数为 $\int \Psi_K(x)P(x)e(gx\beta)dx$ 的逐段和，其中
$$
 P(x)=\int_{\mathbb R}\widehat f(v)R(v)x^{iv/L}\frac{dv}{2\pi}.
$$
因 f 支撑右端为 γ，三次分部积分（第三阶分布导数为有限测度）给
$|\widehat f(t+iaL)|\ll_f H^{a\gamma}(1+|t+iaL|)^{-3}$。将 P 的积分线从实轴上移至 $a=1/2-\eta$，水平端的短连接段随 $|t|\to\infty$ 消失，得到
$$ |P(x)|\ll H^{o(1)}(H^\gamma/x)^{1/2-\eta}. $$
这里 η 固定时 $o(1)$ 表示其余任意小幂。逐段把 β 扩至全实轴做 Plancherel，得至多
$$
 \frac1g\int_{K/2}^{3K}|P(x)|^2dx
 \ll H^{\gamma+2\eta+o(1)}/g .
$$
可把 η 和 ξ 取得任意小，二进段对数损失无害，证得 (3) 及 (1)。

## 5　任意固定另一侧权重的六次幂平移

取 $H=2N^6$，$H^\delta\le J\le N/20$，固定 $0<\delta<1/6$，$t_j=2(N+j)^6$。令 $b_k$ 任意有限复序列，可依整个窗口而定，但不能随 j 改变。则
$$
 \frac1J\sum_{j=1}^J\left|\sum_{m\in I}\mu(m)D_H f(m)b_{t_j-m}\right|^2
 \ll_{\epsilon,f}H^{1+\epsilon}J^{-1/128}\sum_k|b_k|^2 . \tag{4}
$$
式中隐常数可依 ε，指数来自保守的 Weyl 参数，并非最优。另一侧可取任意素数子集、任意因子类型、带符号权或某个中心行自身的反相关权重。式 (4) 冻结了 H 与 I。

证明。$B(\alpha)=\sum b_k e(k\alpha)$，$U=WB$。$\|U\|_1\ll H^{1/2+o(1)}\|b\|_2$。对半宽 $\Delta$ 的任意弧由 (2) 得
$\int_{\rm arc}|U|\ll H^{1/2+o(1)}\Delta^{1/4}\|b\|_2$。在离散稿 §4 的五差分证明取 $P=\sqrt J,\Delta=4P/J^6$，故 $1/H\le\Delta\le1/4$。Dirichlet 逼近到 $\lfloor J^6/P\rfloor$；除 $O(P^2)$ 个半宽 Δ 的弧外，$|J^{-1}\sum e(t_j u)|\ll J^{-1/128+o(1)}$。此处 $P<J$，原证明的 $J^{-1}$ 与 $J^{-5}$ 项不更大。双积分平方展开，固定一个频率后将例外差频弧平移，成本比全局粗界多因子 $P^2\Delta^{1/4}\ll J^{-3/8}$。即得 (4)。

对 $b_k$ 支撑正整数时，$I=[2,2H]$ 可自动处理移动端点。解冻 $D_{t_j}$ 的逐行绝对误差 $\ll H^{1/2+o(1)}\|b\|_2 J/N$，来自 Lipschitz 与约数平方和。取 $J\le N^{1-\delta'}$ 才由此项得到一致幂节省。若还要保留 (4) 完全相同的指数，可直接要求 $(J/N)^2\le J^{-1/128}$。

## 6　能做与不能做的事

(1) 可以在 $q\le M,D\ge1$ 共宽弧上给出 $H^{o(1)}(M^2D+MH^\gamma)$ 的能量界。只要两项均有幂次余量，与任意平方和 $H^{1+o(1)}$ 的另一侧配对即可消去该区域。旧稿在另一侧是 Λ 时已经有宽弧推论，这里加强的是 w 自身的能量，不能把它说成首次处理 Λ 的相同区域。临界 $M\asymp\sqrt H,D=1$ 仍有 $M^2D\asymp H$。

(4) 给多项式长度窗口任意固定另一侧的估计。未把它延伸到固定对数幂窗口，因为 GRH 界含 $H^\epsilon$。单行贡献只占 $1/J$，仍可有孤立异常。没有重开短窗口指数优化，也没有从均方推出 N116。

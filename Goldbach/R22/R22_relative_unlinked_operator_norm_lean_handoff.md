# R22 非链接相对算子范数：独立复审与简化 Lean 交接

日期：2026-12-06。数学裁决：**PASS-PAPER，无条件**。原证明通过；下文给出更易形式化的完整替代推导。尚未编译 Lean，未领取、提交或修改研究台任务。

## 0. 证据边界与冻结接口

唯一验收标准：任务 `L-goldbach-chowla-relative-unlinked-operator-norm`，固定提交 `4f7694897395da0c0aa889d5c77f978c5665429d`：

https://raw.githubusercontent.com/CGandGameEngineLearner/goldbach-proofs/4f7694897395da0c0aa889d5c77f978c5665429d/research/problems/goldbach/routes/liouville-dilation/tasks/L-goldbach-chowla-relative-unlinked-operator-norm.json

复审者本轮实际通过浏览器读取上述固定提交的完整 JSON 与 Lean statement，逐项核对。`role=lemma`、`program=correlation`、`depends_on=[]`、`imports=[]`。拆题 PR #8161 显示已合并；这不等于本节点已证。未获取原始文件字节计算 SHA-256，未确认当前任务领取状态。形式化时必须从上述固定提交直接采用 statement，不能以本数学转写取代它。

### 0.1 参数与集合（对应冻结 statement）

先固定 $0<\varepsilon<1$，$A_0>0$，自然数 $k\ge1$，光滑实函数 $\eta,\psi$。$0\le\eta,\psi\le1$；$\eta(u)=0$ 若 $u\le1$ 或 $u\ge4$；$\psi=1$ 于 $[-4,4]$，$\psi=0$ 于 $|u|\ge5$，且偶。要求存在 $C>0$，$H_0\in\mathbb N, H_0\ge4$，对所有偶数 $H\ge H_0$ 及下述全部合法参数成立。

设 $L=\log H$，$P=\exp(L^{\varepsilon/8})$，$B_0=\lfloor(1/2-\varepsilon/4)\log L/\log2\rfloor_+$，$J=\lfloor L^{\varepsilon/16}\rfloor_+$，$T_j=2^j L^{\varepsilon/8}$。$P_j$ 为 $1\le p\le H$、$p$ 素数、$p\nmid H$、$e^{T_j}<p\le e^{2T_j}$ 的集合。选 $J_p\subseteq\{0,\ldots,B_0-1\}$、$|J_p|=k$、相异下标间隔至少 3。$V_j=\sum_{p\in P_j}1/p$，$V=\prod_{j\in J_p}V_j$。

`isActiveProd a` 意味着 $a$ 为从每个活性段各取一个素数的乘积；`isProdCard J d` 意味着每段各取 $J$ 个不同素数乘积。自然数 $M,N_0,Y,D$ 满足：

$$H^{1/100}\le M,N_0,\quad MN_0<H,\quad 1\le Y,\quad P/4\le Y\le\exp(2L^{1/2-\varepsilon/8}),\quad H\le YMN_0,$$
$$A_Y\ne\varnothing,\quad 1\le D,\quad \exp(JL^{\varepsilon/8})/2\le D\le(4Y)^{2J}.$$

这里 $A_Y=\{a\in[Y,4Y]\cap\mathbb N:\text{isActiveProd}(a)\}$，$A_d=\{a\in A_Y:(a,d)=1\}$。$s\in[1,16],t_0\in[1,2],\tilde r\in[0,1]$，$d$ 满足 `isProdCard J d`、$D\le d<2D$，$v_d\in\mathbb Z^2$ 本原。记 $\tau(w)=w_1+\tilde r w_2$，$W_b=520DY+20$。冻结 $W=W_{\rm good}$ 是满足以下条件的整数点集合：

- $|w_i|\le W_b$，$\gcd(w_1,w_2)=1$；
- $1\le s\tau(w)\le16$；
- $1\le t_0\tau(w)-\frac{H}{DYMN_0s}w_2\le2$；
- $d\mid\det(w,v_d)$；
- 对整数 $1\le l\le\lfloor Y^{1/5}\rfloor$，$Y^{-7/10}<\operatorname{distInt}(l d r_{\rm rel}(w))$。

其中 $z_w=(-\operatorname{gcdB}(w_1,w_2),\operatorname{gcdA}(w_1,w_2))$，$r_{\rm rel}(w)=\tau(z_w)/\tau(w)$，$\operatorname{distInt}(x)=|x-\operatorname{round}(x)|$。注意冻结 Lean 定义先作整数除法 $u=(-\det(w,w'))/d$，必须证明可整除。

设 $R_0=L^{A_0}$，主弧 $\mathcal M$ 为 $[0,1]$ 中所有到 $c/q$ 距离不超过 $2R_0/Y$ 的点的并，其中 $1\le q\le\lfloor R_0\rfloor$、$-q\le c\le2q$、$(c,q)=1$。$\mathfrak m=[0,1]\setminus\mathcal M$。定义 $e(t)=\exp(2\pi it)$、$m(a)=1/(V\prod_{p\mid a}(p+1))$（素因子集合）。

在状态 $E=W\times A_d$ 上，行 $i=(w,b)$、列 $j=(w',a)$，$u=-\det(w,w')/d$。定义

$$K_{ij}=1_{(a,b)=1}\eta(b/Y)\eta(a/Y)\sqrt{m(a)m(b)}\,\psi(u/Y)\int_{\mathfrak m}e(\theta(u-b+a))\,d\theta.$$

要求任意复函数 $g_1,g_2$ 满足

$$\left|\sum_{i,j\in E}\overline{g_1(i)}K_{ij}g_2(j)\right|\le C\big(R_0^{-1}+Y^{-1/10}\big)(1+\log Y)\|g_1\|_2\|g_2\|_2.$$

双线性型、整数除法、主弧端点、自然数向实数的强制转换均按冻结 statement。下文没有改变任何假设；部分假设可以不在证明中使用。

## 1. 审核结论与最重要的改动

| 项目 | 裁决 | 核心理由 |
|---|---|---|
| R0 固定提交与 statement | PASS | 本轮实际读取，转写与量词一致 |
| R1 公共格与整数商 | PASS | 可用 v_d 的 Bezout 补基直接证明，无需 d 平方自由 |
| R2 旧稿分块与邻接度 | PASS | 半开区间 + det/tau 恒等式，度有绝对上界；其实不必分块 |
| R3 good-state/round、最短向量 | PASS | 用最近整数性质及负 l 对称性；严格指数次序正确 |
| R4 格基约化、Cramer 尺度 | PASS | 原 Minkowski 方案正确；可用最短性消去 Minkowski |
| R5 活性段质量和权重 | PASS | Mertens 统一性成立；可用 Chebyshev 几何分段替代 |
| R6 Plancherel 与复数符号 | PASS | 改用有限三角多项式的 Parseval，完全避开无限卷积 |
| R7 次弧 Dirichlet 逼近 | PASS | floor/ceil、中心范围、约分均吻合冻结弧 |
| R8 Gram–Schur、分离计数 | PASS | 每个 q/2 小块分离；q=2、零距离及重复相位正确处理 |
| R9 张量积四项换算 | PASS | 两个异尺度矩形方向均保留；可直接两次有限 ℓ² 估计 |
| R10 Fourier 截断 | PASS | 原实 Fourier 反演正确；可改有限 DFT 与二阶差分 |
| R11 恢复互素过滤 | PASS | 独立坏核行列和；不使用删项单调性 |
| R12 常数、空集、最终量词 | PASS | C,H₀ 先于所有变量；全体损失统一 |
| R13 原始 JSON 字节 SHA-256 | NEEDS-VERIFICATION | 已读固定提交可见文本，未计算原始字节哈希 |
| R14 实时任务领取状态 | NEEDS-VERIFICATION | 未确认；不影响数学裁决 |
| R15 Lean 编译及 axioms | NEEDS-VERIFICATION | 本轮不强制形式化，不能宣称机器通过 |

没有发现 FAIL 项。下文是独立简化证明，不需调用未核验的背景论文结论，不用 GRH/H-Eq。四项主要简化：**单个全局格基、初等最短基约化、有限 Parseval、有限离散 Fourier 窗**。同时将 Mertens 降为 Chebyshev 素数定理的弱界。

## 2. 统一渐近尺度与权重（免 Mertens）

所有隐常数只依赖固定参数 $\varepsilon,A_0,k,\eta,\psi$ 或绝对常数。随着 $H\to\infty$，$L\to\infty$，$P=e^{L^{\varepsilon/8}}$ 超过 $L$ 的任意固定次幂，且 $Y\ge P/4$。因此可以统一使 $Y>1$、$R_0\ge2$、$Y/R_0\ge1$、$2R_0/Y<1$，以及 $(1+R_0^3)/P\ll R_0^{-1}$。不要求 Y 的具体增长率。

若 $j<B_0$，则 $T_j\ge L^{\varepsilon/8}$，且 $2T_j\le L^{1/2-\varepsilon/8}<L$（充分大 H），所以活性段全部素数自动 $p<H$。各段不交（甚至相邻的半开段也不重叠）。

此处只须有绝对常数 $c_0>0$，使对充分大 $T$，

$$\sum_{e^T<p\le e^{2T}}\frac1p\ge c_0.$$

可用经典 Mertens 公式，但 Lean 推荐只用 Chebyshev 函数 $\Theta(x)=\sum_{p\le x}\log p$ 的上下界。Mathlib 已收录 Chebyshev 定理（见 §9）。具体地，充分大 x 时 $c x\le\Theta(x)\le C_1 x$，可取 $c=(\log2)/2,C_1=\log4$。令 $r=8$；则 $\Theta(rx)-\Theta(x)\ge(rc-C_1)x>0$。对 $x=e^T r^i$，$0\le i<\lfloor T/\log r\rfloor$，区间 $(x,rx]$ 不交且包含于 $(e^T,e^{2T}]$。因 $p\le rx$、$\log p\le2T$，每段有

$$\sum_{x<p\le rx}\frac1p\ge\frac{\Theta(rx)-\Theta(x)}{2Trx}\ge\frac{rc-C_1}{2rT}.$$

当 $T\ge2\log r$ 时段数至少 $T/(2\log r)$，故总和至少 $c_0=(rc-C_1)/(4r\log r)>0$。这一证明不需 PNT、Mertens 或分部求和。若当前 Mathlib 版本缺 Chebyshev 模块，也可以先证明上述两个 Chebyshev 弱界。

剔除整除 H 的素数的质量最多 $\omega(H)/P\le L/(P\log2)$，因为不同素因子的积整除 H 且每个至少 2。统一取 H₀ 大到该损失 $\le c_0/2$。所有活性段 $V_j\ge c_0/2$，从而 $V\ge(c_0/2)^k>0$。合法活性数 a 的 k 个素因子互异，因此

$$0<m(a)\le(c_0/2)^{-k}a^{-1}\le C_k/Y.$$

仅此上界即可；不需要证明 V 的上界。即使 W 或 A_d 为空，主命题空和直接成立，无需取锚。

## 3. 单个全局格基：不分块、不用 Minkowski

### 3.1 公共格与整除

对任一本原 $v\in\mathbb Z^2$，令 $z_v=(-\operatorname{gcdB},\operatorname{gcdA})$。Bezout 等式给 $\det(v,z_v)=1$。任意整数点 w 有唯一分解

$$w=h v+n z_v,\quad h=\det(w,z_v),\quad n=\det(v,w).$$

冻结条件 $d\mid\det(w,v_d)$ 等价 $d\mid n$，所以全部 w 属于 $\Lambda=\mathbb Z v_d+\mathbb Z d z_{v_d}$。任意两点的行列式均被 d 整除（展开两个坐标即可），无需模素数约分。

若 W 非空，取任一锚 $w_*\in W$，补基 $z_*=z_{w_*}$。由于 $w_*$ 本原，任何 $w\in W$ 可写 $w=h w_*+ld z_*$，其中 $h,l\in\mathbb Z$。事实上两组基生成同一指标 d 格：$w_*,d z_*\in\Lambda$；反向对任意 $w\in\Lambda$ 用 $\det(w_*,w)$ 可整除 d 即可。基 $[w_*,dz_*]$ 正定向、行列式 d。

### 3.2 冻结盒直接提供全局归约区域

关键改进：**不需要旧稿的 t(w) 位置分块**。冻结盒给 $|w_2|\le520DY+20\le540DY\le540dY$（D,Y≥1），且 $1/s\le\tau(w)\le16/s\le16$。直接利用

$$\det(w_*,w)=\tau(w_*)w_2-\tau(w)w_{*,2}$$

得 $|\det(w_*,w)|\le17280dY$，于是 $|l|\le17280Y$。同时

$$h+l\alpha=\tau(w)/\tau(w_*)\in[1/16,16],\qquad\alpha=d\tau(z_*)/\tau(w_*).$$

故所有 W 的 $(l/Y,h+l\alpha)$ 坐标落在欧氏球半径 $K_{\rm geo}=17300$ 内（绝对常数）。这直接用到了旧稿已保留的冻结位置盒，而不放大集合、不改变冻结假设。

### 3.3 最短向量存在及上下界

令 $\Phi(h,l)=(l/Y,h+l\alpha)$，$\Gamma=\Phi(\mathbb Z^2)$。$|\det\Phi|=1/Y$。非零向量 $\Phi(1,0)$ 长度 1；长度≤1 的向量对应 $|l|\le Y$、$|h|\le1+Y|\alpha|$，故是有限集。选最短非零向量 $a_1=\Phi(h_1,l_1)$，记其欧氏长度 $\lambda>0$。

若 $\lambda<Y^{-4/5}$，则 $|l_1|<Y^{1/5}$。$l_1=0$ 会给长度≥1，矛盾；若非零，$1\le|l_1|\le\lfloor Y^{1/5}\rfloor$。最近整数距离满足

$$\operatorname{distInt}(|l_1|\alpha)=\operatorname{distInt}(l_1\alpha)\le|h_1+l_1\alpha|<Y^{-4/5}<Y^{-7/10},$$

违反锚的冻结 good-state 条件。于是 $\lambda\ge Y^{-4/5}$。最近整数距离的等式/不等式不要求 `round(-x)=-round(x)` 在半整数处成立；只使用 `round` 取最近整数，距离对符号对称。

最短向量对应的整数对 $(h_1,l_1)$ 本原，否则除以 gcd 得到更短的非零向量。用 Bezout 将其完成成整数基，取第二格向量 $a_2'$ 使 $|\det(a_1,a_2')|=1/Y$。设 $n=\operatorname{round}(\langle a_2',a_1\rangle/\lambda^2)$，令 $a_2=a_2'-na_1$。约化后平行分量绝对值≤$\lambda/2$，正交分量长 $1/(Y\lambda)$。

因此 $\|a_2\|^2\le \lambda^2/4+1/(Y^2\lambda^2)$。由最短性 $\lambda\le\|a_2\|$，直接得到

$$\lambda^4\le\frac4{3Y^2},\qquad \lambda\le(4/3)^{1/4}Y^{-1/2},\qquad \|a_2\|\le\frac2{Y\lambda}.$$

**完全不需要 Minkowski 定理。** 亦无须一般格论 API；只用实数二元点、Bezout、点积、行列式和有限最小值。

### 3.4 Cramer 整数矩形

对任意 $w\in W$ 的像 $z=\Phi(h,l)$，写 $z=x_1a_1+x_2a_2$，其中 $x_1,x_2\in\mathbb Z$。利用 $|\det(z,a_i)|\le\|z\|\|a_i\|$，Cramer 给

$$|x_1|\le2K_{\rm geo}/\lambda,\qquad |x_2|\le K_{\rm geo}Y\lambda.$$

取整数 $A=\lceil2K_{\rm geo}/\lambda\rceil$、$B=\lceil K_{\rm geo}Y\lambda\rceil$，定义 $I_A=[-A,A]\cap\mathbb Z$、$I_B=[-B,B]\cap\mathbb Z$、$\mathcal R=I_A\times I_B$。由于 $\lambda\le1$、$Y\lambda\ge1$，

$$A\asymp1/\lambda,\quad B\asymp Y\lambda,\quad AB\asymp Y,\quad A^{-1}+B^{-1}\ll Y^{-1/5}\le Y^{-1/10},\quad |\mathcal R|\ll Y.$$

亦可在扩大 H₀ 后得到 $Y^{1/10}\le A,B\le Y^{9/10}$，但无需为此额外证明。注意 A、B 不要求相等。

把新整数基变换回位置格，必要时将第二向量反号，得到正定向矩阵 $B_d$，$\det B_d=d$。同一基用于所有原始行/列，$w=B_dx$、$w'=B_dy$，且 $u=-\det(x,y)$。冻结整数除法在此为严格等式。所有原始位置条件在零延拓时保留，扩大的矩形不必满足 good-state。

## 4. 有限 Parseval（不是无限卷积机器）

先移除 $(a,b)=1$ 过滤，所得核记作 $K_0$。定义 $f(x,b)=\eta(b/Y)\sqrt{Ym(b)}g_1(w,b)$、$g(y,a)=\eta(a/Y)\sqrt{Ym(a)}g_2(w',a)$，在真实状态外零延拓于 $\mathcal R\times I$，其中 $I=[Y,4Y]\cap\mathbb Z$，借自然数到整数的单射嵌入 a,b。权重正性给 $\sqrt{m(a)m(b)}=Y^{-1}\sqrt{Ym(a)}\sqrt{Ym(b)}$；$\|f\|_2\ll\|g_1\|_2$、$\|g\|_2\ll\|g_2\|_2$。

对 $\theta\in[0,1]$ 设有限三角多项式

$$F_x(\theta)=\sum_{b\in I}f(x,b)e(\theta b),\qquad G_y(\theta)=\sum_{a\in I}g(y,a)e(\theta a).$$

精确有限展开（所有求和均有限）给

$$\langle g_1,K_0g_2\rangle=Y^{-1}\int_{\mathfrak m}\sum_{x,y\in\mathcal R}\overline{F_x(\theta)}G_y(\theta)\psi(-\det(x,y)/Y)e(-\theta\det(x,y))\,d\theta.$$

行 b 的共轭产生 $e(-\theta b)$，列 a 产生 $e(\theta a)$，所以相位正好是冻结 `u-b+a`。无须改动 m_arc 或 Fourier 符号。

整数正交 $\int_0^1 e(n\theta)d\theta=1_{n=0}$ 导出

$$\int_0^1\sum_x|F_x(\theta)|^2d\theta=\sum_{x,b}|f(x,b)|^2,$$

G 同理。若窗矩阵对每个 $\theta\in\mathfrak m$ 有有限双线性界 $Y\mathcal E$，即

$$\left|\sum_{x,y}\overline{U_x}V_y\psi(-\det(x,y)/Y)e(-\theta\det(x,y))\right|\le Y\mathcal E\|U\|_2\|V\|_2,$$

则积分三角不等式、Cauchy–Schwarz 及有限 Parseval 给 $|\langle g_1,K_0g_2\rangle|\ll\mathcal E\|g_1\|_2\|g_2\|_2$。所有被积函数连续且限制在有限测度可测集；$\mathcal M$ 为有限闭区间并与 [0,1] 相交，$\mathfrak m$ 可测。没有无限 Fubini、密度延拓、卷积绝对收敛或一般 Hilbert 空间 Plancherel 需求。

## 5. 次弧无窗矩阵（Dirichlet + Gram–Schur）

### 5.1 频率扰动和分母

取 $Q=\lceil Y/R_0\rceil$。对 $\theta\in\mathfrak m$、实数 $t$ 满足 $|t|\le R_0/(2Y)$，设 $\xi=\theta+t$。Dirichlet 逼近给约分后的 $c/q$，$1\le q\le Q$、$(c,q)=1$、$|\xi-c/q|\le1/(qQ)\le1/q^2$。若 $q\le R_0$，则

$$|\theta-c/q|\le R_0/Y+R_0/(2Y)<2R_0/Y.$$

因 $2R_0/Y<1$、$\theta\in[0,1]$，必 $-q\le c\le2q$，且 q≤floor R₀。该点在冻结主弧中，矛盾。因此

$$R_0<q\le Q\le2Y/R_0,\quad q\ge2.$$

### 5.2 矩形上的一维指数矩阵

设 $T_{h,k}=e(\xi hk)$，$h\in I_A,k\in I_B$。Gram 矩阵的条目是 $\sum_{k\in I_B}e(\xi(h-h')k)$，记 $\|v\|_{\mathbb R/\mathbb Z}=\operatorname{distInt}(v)$。几何级数给绝对值

$$\ll\min(B+1,\|(h-h')\xi\|_{\mathbb R/\mathbb Z}^{-1}),$$

距离为零时定义最小值为 B+1。证明使用 $|1-e(t)|=2|\sin\pi t|\ge4\|t\|_{\mathbb R/\mathbb Z}$ 和分子≤2；截断长度为 $2B+1$。

将整数 $|j|\le2A$ 分成长度至多 $\lfloor q/2\rfloor$ 个连续整数的小块，块数 $\ll1+A/q$。同块不同 j,j' 满足 $0<|j-j'|\le q/2$，故

$$\|(j-j')\xi\|\ge\|(j-j')c/q\|-|j-j'|/q^2\ge1/(2q).$$

这里 $(c,q)=1$、$0<|j-j'|<q$ 保证有理部分距离≥1/q。q=2 时小块为单点，分离命题真空成立。将圆周按距 0 的宽度 $1/(2q)$ 壳层计数，每层最多绝对常数点；距 0 ≤1/q 的点贡献 $O(B+1)$；其他贡献至多 $O(q\sum_{r=1}^{q}1/r)=O(q\log(2q))$。所以 Gram 的绝对行和与列和均

$$S\ll(A/q+1)(B+q\log(2q)).$$

有限 Schur 证明：对任意数组 f，展开 $\sum_k|\sum_h\overline{T_{h,k}}f_h|^2$，用 $2|f_h||f_{h'}|\le |f_h|^2+|f_{h'}|^2$ 及 Gram 行列和≤S，得到≤$S\sum_h|f_h|^2$。再用有限复内积的 Cauchy–Schwarz/对偶取测试向量 $Tg$，得到 $\|Tg\|_2\le\sqrt S\|g\|_2$。同样转置和共轭均可得 $\sqrt S$ 界。整个步骤可直接写有限求和引理，不需要谱定理。

### 5.3 二维行列式矩阵：两次一维作用

矩阵 $D_\xi(x,y)=e(-\xi(x_1y_2-x_2y_1))=\overline{T_{x_1,y_2}}T_{y_1,x_2}$。对数组 $V(y_1,y_2)$，先对每个 y₁ 在 y₂ 方向施加 $\overline T$，再对每个 x₁ 在 y₁ 方向施加 $T^\mathsf T$。两次平方和各放大至多 S，故 $\|D_\xi V\|_2\le S\|V\|_2$。等价于原稿的张量积奇异值论证，但不用 Kronecker 乘积 API。

使用 $AB\asymp Y$ 得

$$\begin{aligned}Y^{-1}S&\ll q^{-1}+A^{-1}+\frac{\log(2q)}B+\frac{q\log(2q)}Y\\&\ll(R_0^{-1}+Y^{-1/10})(1+\log Y)=:\mathcal E.\end{aligned}$$

四项来源依次为 AB/q、B、A log(2q)、q log(2q)。没有隐藏额外 log、q 或矩形长宽比损失。该界对所有允许 t 一致。

## 6. 窗恢复：推荐有限 DFT 代替实 Fourier 反演

原证明的连续 Fourier 反演也有效：光滑紧支撑 ψ 的 Fourier 变换 L¹ 且尾部 $O_\psi(R_0^{-1})$（两次分部积分即可），频移 $v/Y$，高频用 $|\mathcal R|\ll Y$。但该方案在 Lean 需要实 Fourier inversion、可积性和尾部积分。

以下替代证明只用**有限 Fourier 求和**，并且完全精确。因为 $u=-\det(x,y)$ 是整数，且 $|u|\le2AB$，取自然数 $m=2AB+6Y+2$、$N=2m+1$，则 $N\asymp Y$（由 AB≍Y），$m\ge2AB$。定义 N 周期函数 $f_n$：对代表元 $-m\le n\le m$，令 $f_n=\psi(n/Y)$，然后按模 N 延拓。其非零支撑 $|n|<5Y$ 与周期拼接处相隔至少 Y+2。

定义复数系数

$$c_j=\frac1N\sum_{n=-m}^m f_n e(-jn/N),\qquad -m\le j\le m.$$

有限几何级数正交保证对整数 $|u|\le m$，精确有

$$\psi(u/Y)=\sum_{j=-m}^m c_j e(ju/N).$$

因为 $0\le f_n\le1$，$|c_0|\le1$。设 $M_2=\sup_{v\in\mathbb R}|\psi''(v)|<\infty$（紧支撑和光滑性）。循环二阶差分 $\Delta^2 f_n=f_{n+2}-2f_{n+1}+f_n$ 满足

$$|\Delta^2 f_n|\le M_2/Y^2.$$

非拼接点可通过两次均值定理：先对 $v\mapsto\psi(v+1/Y)-\psi(v)$ 应用 MVT，再对 ψ' 应用 MVT。跨越拼接处时三项都在零窗区域，故差分为零。这处理所有循环端点。

将循环求和移位两次得到

$$\frac1N\sum_{n=-m}^m (\Delta^2 f_n)e(-jn/N)=(e(j/N)-1)^2c_j.$$

若 $j\ne0$，$|j|\le m<N/2$，因 $|e(j/N)-1|\ge4|j|/N$，得

$$|c_j|\le\frac{M_2N^2}{16Y^2j^2}\ll_\psi j^{-2}.$$

所以 $\sum_j|c_j|\ll_\psi1$。划分 $|j|\le NR_0/(2Y)$ 与余项；余项系数和 $\ll_\psi R_0^{-1}$，因为 $N/Y\ge1$ 且 $R_0\ge2$，用 $\sum_{n>K}1/n^2\le O(1/K)$（可用 $1/n^2\le1/(n(n-1))$ 望远镜求和）。若低频阈值超过 m，则尾部为空。

窗矩阵精确等于 $\sum_{j=-m}^m c_j D_{\theta+j/N}$：因为窗自变量 u=−det，频率因子为 $e((\theta+j/N)u)$。低频满足 §5.1 的扰动范围，故每项归一化范数≤$O(\mathcal E)$；高频矩阵元素模长为 1，有限 Cauchy–Schwarz 给 $\|D_\xi\|\le|\mathcal R|\ll Y$。因此

$$Y^{-1}\left\|\sum_jc_jD_{\theta+j/N}\right\|\ll_\psi\mathcal E\sum_{\rm low}|c_j|+\sum_{\rm high}|c_j|\ll_\psi\mathcal E.$$

结合 §4 即得移除互素过滤后的 $K_0$ 的目标界。此有限 DFT 替换不需要实 Fourier 反演或 Schwartz 空间；不是近似窗，不会改变冻结命题。

## 7. 恢复互素过滤：独立坏核 Schur

令 $C_{\rm bad}$ 为 $K_0$ 只保留 $(a,b)>1$ 的条目。则 $K=K_0-C_{\rm bad}$。不能声称逐项删去条目会降低 2→2 范数。

固定行 $(w,b)$。b 恰有 k 个互异素因子，每个 $p>P$ 且 $p\le b\le4Y$。若 a,b 不互素，则存在 p|b,p|a。区间 $Y\le a\le4Y$ 的此类自然数数目至多 $\sum_{p\mid b}(4Y/p+1)\le8kY/P$，因为 p≤4Y 使加一项可吸收；即使 a 有多重交集也只作上界。

固定一个 a 及整数 u。由 w 本原和 Bezout，任何 $w'\in W$ 满足 $-\det(w,w')/d=u$ 时必写为 $w'=h w-du z_w$、$h\in\mathbb Z$（整除已证）。由于 $\tau(w')/\tau(w)\in[1/16,16]$，h 在长度小于 16 的区间中，故至多 17 个候选。此处不存在依赖 d 或全局位置盒大小的损失。窗支撑只需统计 $|u|\le5Y$，包括端点无害。

设 $I(n)=\int_{\mathfrak m}e(n\theta)d\theta$。由整数 n 的全区间正交，非重叠集合分解精确有

$$I(n)=1_{n=0}-\int_{\mathcal M}e(n\theta)d\theta.$$

主弧中心数至多 $\sum_{q\le\lfloor R_0\rfloor}(3q+1)=O(R_0^2)$，每个区间长度≤$4R_0/Y$，因此 $\operatorname{vol}(\mathcal M)\ll R_0^3/Y$，无须主弧互不相交。固定 a,b，

$$\sum_{|u|\le5Y}|I(u-b+a)|\le 1+(10Y+1)\operatorname{vol}(\mathcal M)\ll1+R_0^3.$$

结合权重 $\sqrt{m(a)m(b)}\ll_k1/Y$、窗≤1、固定 a,u 的位置数≤17，坏核的绝对行和

$$\ll_k\frac{Y}{P}\frac{1+R_0^3}{Y}=\frac{1+R_0^3}{P}\ll_{\varepsilon,A_0,k}R_0^{-1}.$$

交换行列使 u→−u、u-b+a→−(u-b+a)，$I(-n)=\overline{I(n)}$；ψ 偶，其他权重与互素条件对称。因此绝对列和同一上界。

有限 Schur：若行列和均≤S，则对任意复数组 U,V，

$$\sum_{i,j}|C_{ij}||U_i||V_j|\le\Big(\sum_{i,j}|C_{ij}||U_i|^2\Big)^{1/2}\Big(\sum_{i,j}|C_{ij}||V_j|^2\Big)^{1/2}\le S\|U\|_2\|V\|_2.$$

故坏核范数 $\ll R_0^{-1}$。从未筛互素的界中恢复恰好冻结过滤，三角不等式给总界 $\ll\mathcal E$。

## 8. 全量词收束及反例搜索记录

选择 $C,H_0$ 只依赖固定 $\varepsilon,A_0,k,\eta,\psi$：H₀ 统一满足 §2 的尺度阈值和 Chebyshev 区间下界；$C$ 汇总其余绝对及固定窗口常数。H 偶性、M,N₀ 的若干尺度、剪切第二窗口约束、A_Y 非空、d 的具体素数乘积结构不必在这个较强估计中额外使用。所有原始条件仍原封不动，未改变冻结量词。若无合法 Jp、W 或 A_d 为空，结果直接真空/零和。正性、整数商、平方根、复共轭均已处理。

本轮辅助计算（仅用于找错，非一般证明）：对 Y=100、1000、10000、100000、1000000 的随机 α，筛出 144 个满足模型 good-state 的样本，数值检验最短长度区间 $[Y^{-4/5},(4/3)^{1/4}Y^{-1/2}]$ 未发现反例；两组小矩形数值核对 $\|D_\xi\|=\|T\|^2$；三组有限周期样例核对 DFT 反演和循环二阶差分乘子恒等式，均通过浮点误差容限测试。这些数值结果不构成定理证据，§2–7 的一般证明独立闭合。

**结论：达到固定提交的目标，不依赖未证明猜想。本节点 PASS-PAPER。** 不等同于 Goldbach–Chowla 父命题、逐点六次幂 Goldbach、Lean 内核认证或正式研究台验收。

## 9. Lean 交接：建议拆分的辅助定理（未编译）

以下引理名称是推荐新建的名称，不假称 Mathlib 已有。建议每项独立编译，最后才拼接冻结 statement。尽量用有限双线性形式和显式成对坐标，不构造抽象算子范数。

| 顺序 | 建议引理 | 精确接口重点 |
|---|---|---|
| 1 | `det_bezout_basis`, `det_dvd_pair` | `Int.gcd=1` ⇒ `det(w,z)=1`；两点在同一 d 格 ⇒ d 整除 det |
| 2 | `frozen_global_box` | W_bound + tau 比值 ⇒ `abs l ≤ 17280*Y`, `h+l*α ∈ Icc (1/16) 16` |
| 3 | `reduced_rank_two_basis` | 以有限整数坐标集最小化平方范数；本原补基；round 约化；λ 上下界；Cramer 与 A,B |
| 4 | `active_mass_lower` | Chebyshev 几何分段 + 剔除 p∣H + 活性段不重叠；m(a)≤C/Y |
| 5 | `exp_int_integral_Icc` | 整数频率 [0,1] 正交；有限三角多项式 Parseval |
| 6 | `minor_arc_shift_approx` | Dirichlet + q 下界及 ceil 误差，保留整数分子范围 |
| 7 | `geom_sum_bound`, `circle_pack_halfq` | 几何级数、最近整数距离、q/2 短块分离、调和和 |
| 8 | `finite_schur`, `rect_det_bilinear` | 复数有限 Schur、Gram、两次一维作用，四项归一化 |
| 9 | `cyclic_fourier_exact`, `cyclic_second_diff` | 奇数周期 N 的有限正交、循环移位、二阶差分；系数衰减 1/j² |
| 10 | `windowed_rect_bilinear`, `finite_parseval_lift` | 有限 DFT 低高频切分及有限积分 Cauchy–Schwarz |
| 11 | `bad_row_sum`, `bad_schur` | 固定 a,u 位置数≤17，主弧测度及互素坏核行列和 |
| 12 | `final` | 保持冻结 statement 所有参数，零延拓和最终统一常数 |

已核对公开 Mathlib 文档中的基础 API：

- `Int.gcd_eq_gcd_ab`：https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Int/GCD.html 。Bezout 系数顺序恰好给 det(w,z_w)=1。
- `Real.exists_rat_abs_sub_le_and_den_le`：https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/DiophantineApproximation/Basic.html 。给有理数且分母≤n、误差≤1/((n+1)q.den)，比本稿所需更强；需展开 Rat.num/Rat.den 互素。
- `Chebyshev.theta_le_log4_mul_x`、`Chebyshev.theta_ge'`：https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/Chebyshev.html 。后者实数 x≥1 给 $(x-1)\log2-\log(x+2)-2\sqrt x\log x\le\Theta(x)$，推出最终下界 $\Theta(x)\ge (\log2)x/2$。不需要完整 Mertens。
- 若选择连续 Fourier 方案，`MeasureTheory.Integrable.fourierInv_fourier_eq` 和 `Continuous.fourierInv_fourier_eq` 已存在：https://leanprover-community.github.io/mathlib4_docs/Mathlib/Analysis/Fourier/Inversion.html 。但推荐 §6 有限方案，可避开该模块和 Schwartz 打包。

建议使用 `ring`/`linarith`/`nlinarith` 处理 Bezout、det、平方长度；尽量用显式平方范数而非抽象 EuclideanSpace 对基约化。离散 DFT 的根单位正交用同一个有限几何级数引理，充分大 H 的幂/log 条件集中证明；不在各末端重复做极限。以冻结项目的 lean-toolchain 与 mathlib 锁定版本为准，公开文档 API 不保证锁定版本均可直接使用。

仍需工程实现的重点：rank-two 约化、圆周分离后壳层计数、Chebyshev 几何分段的 Finset 组织、循环差分移位、有限复积分与大尺度阈值。没有编译或 `#print axioms` 检查；禁止 `sorry`、`admit`、新增自定义公理，未运行不能认定机器证明完成。

# PAS 联合封闭域 v5　反射筛、全局系数与自配对的精确上界

2026-12-16　纸面证明与有限自测，待独立复审，未做 Lean。沿用 v2–v4 的符号和两套证明清单。P37、P38 是本轮交叉复核对象。下文的反射筛另给构造。

## 1　结论和适用对象

设 H 趋于无穷且为偶数，$L=\log H,\ U=\log L$，$\gamma$ 为 Euler 常数，
$$
 \mathfrak S=\mathfrak S(H)=2\prod_{p>2}(1-(p-1)^{-2})
 \prod_{p\mid H,\ p>2}\frac{p-1}{p-2}.
$$
$\theta(n)=1_{n\in\mathbb P}\log n$，$\Lambda$ 是真实冯·曼戈尔特函数。令 $0\le f(n)\le\log n$，$h=f-\theta$，
$$
 B_f=\sum_{1\le m<H/2}\theta(m) f(H-m),\quad
 R_f=\sum_{1\le n<H}f(n)f(H-n).
$$
$\prec H$ 表示对每个固定 $A>0$ 为 $O_A(H/L^A)$。小 o 均按指定输入先固定参数再取极限。

| 输入 | 本稿可证 | 仍未得到 |
|---|---|---|
| v4 商约束，系数 c | 对一个显式非负反射筛，新增合数和删去素数各自的筛加权质量都等于 c 倍真实基准加低阶误差 | 指定反射素数处逐点吻合 |
| 同上 | 混合误差 $\ll c\mathfrak S H+o(\mathfrak S H)$，自配对向下的误差有同阶界 | 正 c 时自配对的同阶上界一般不成立 |
| 再用 v3 的小素数排除 | $R_f\le(c e^{-\gamma}+o(1))\mathfrak S H U$，对每个固定 $c>0$ 存在全局二值状态在预定稀疏列上达到首项，同时保留 $\mathcal I_0$ | 不能把正 c 当作真 θ 的精确系数 |
| $c=0$，或 §6 的较弱输入 | $B_f-B_\theta,R_f-R_\theta=o(\mathfrak S H)$ | 真值下界、严格正性 |
| 单独新增 §7.3 的一个线性方向 | 读数负部为 $o(\mathfrak S H/L)$ 即足以保证主项刚性，单独使用时放宽为大 O 有反例 | 叠加全部旧清单时的最弱精度 |
| v4 §8 的零配对线性优化 | 给出适用于全部候选合数的显式带符号对偶下界 | 在真值可低至次主项时判定全局零见证 |

特别地，不能把 v4 §7 中可观的替换总量直接当成改变指定配对的能力。P38 说明反射筛会挡住这一步。以下把这一结论扩展到非零 c，并给出自配对上界为何与混合上界不同的构造。

## 2　报告和系数

记 $A_H h(q,a,t)=\sum_{n\le t,\ n\equiv a\bmod q} h(n)$，$\|V\|_b=\sum_{q\le H^b}\max_{a,t\le H}|V(q,a,t)|$，a 取全部余类，t 取非负整数。约化版本只取 $(a,q)=1$。令 $Y$ 遍历 2 的幂，$I_Y=[Y/2,Y)$，
$$
 z_Y=\exp(\log Y/\log\log Y),\quad W_Y=\prod_{p<z_Y}p,\qquad
 N_Y(t)=\#\{n\in I_Y:\sqrt H<n\le t\}.
$$
只纳入有贡献的段。定义
$$
 d_H(q,a,t)=1_{(a,q)>1}\sum_Y\frac{N_Y(t)}q
 \left(\prod_{p\mid q,\ p<z_Y}(1-1/p)^{-1}\right)1_{(a,q,W_Y)=1}.
$$
本稿主要输入为同一个 $c\in[0,1]$ 满足
$$
 \|A_Hh-cd_H\|_b\prec H\qquad(0<b<1/2\ \text{逐个固定}). \tag{1}
$$
对全局二值序列，v4 定理 1–2 从逐尺度取商的估计推出 (1)，并证明 $c=\lim_X X^{-1}\sum_{n\le X,\ n\text{ 合}}f(n)$。下文直接从 (1) 出发的各项局部推论也适用于逐 H 给定的分数状态。约化类始终没有 c 项。$c=0$ 即 P38 的全余类假设。写 $M\asymp N$ 时上下隐常数均为正。

## 3　一个同时控制二阶矩的反射上界筛

取 $\mathcal P=\{p<Z:p\nmid 2H\}$。把它分成 $Z^{2^{-j-1}}\le p<Z^{2^{-j}}$ 各组，$j\ge0$。记 $t_j(n)$ 为该组内整除 $H-n$ 的素数个数，取偶数 $r_j=r_0+2j$，
$$
 F_j(t)=\sum_{i=0}^{r_j}(-1)^i{t\choose i},\qquad
 G(n)=\prod_j F_j(t_j(n))=\sum_{e\mid H-n}\lambda_e .
$$
空组忽略。$F_j(0)=1$，$t>0$ 时 $F_j(t)={t-1\choose r_j}$。因此 G 为非负整数，在无筛素因子时为 1，$|\lambda_e|\le1$，e 平方自由且与 $2H$ 互素。支撑满足
$$
 e\le Z^{2r_0+4}.
$$
固定筛一律取 $r_0=4,\ Z=H^{1/120}$，故 $e\le H^{1/10}$。另有两种用法。

- 辅助筛 W 取同样的 $r_0$，仅保留固定的尾组 $j\ge j_0$，故水平至多 $H^{(12+4j_0)2^{-j_0}/120}$，且 $G>0\Rightarrow W\ge1$。
- 移动筛取 $Z=z_{H/L^5}$，$r_0=2\lceil\sqrt U\rceil$，水平 $H^{o(1)}$。$z_x$ 用同一实函数延拓。

记 $M_G=\sum_e\lambda_e/\varphi(e)$。在独立模型中，每个筛素数的命中概率设为 $1/(p-1)$，则 $M_G=\mathbb E G$。把 $G^k$ 按最小公倍数展开，其主项同样为 $\mathbb E G^k$。对每个固定正整数 k，
$$
 V_Z=\prod_{p<Z,\ p\nmid 2H}(1-1/(p-1)),\quad
 V_Z\le M_G\le\mathbb E G^k\ll_k V_Z. \tag{2}
$$
对 W 改用截止 $Z^{2^{-j_0}}$。对移动筛甚至有 $M_G\sim V_Z$。

**证明。** 每组概率和由 Mertens 一致有界为某常数 C，每个概率不超过 $1/2$，故该组零命中概率至少 $e^{-2C}$。恰有 t 次命中的概率不超过 $C^t/t!$。在 $1\le t\le r_j$ 时因子为零，其余正 t 的 k 次方至多 $2^{kt}$。相对组零命中概率的附加项至多 $e^{2C}\sum_{t>r_j}(2^k C)^t/t!$，对 j 可和，且 $r_0\to\infty$ 时总和趋零。组间独立即证。由 Mertens 乘积，
$$
 V_Z=(1+o(1))\frac{e^{-\gamma}\mathfrak S}{\log Z}.
$$
这里漏掉的大素因子 $p\mid H,\ p\ge Z$ 的倒数和 $O(L/Z)$。固定筛 $M_G\asymp\mathfrak S/L$，移动筛 $M_G\sim e^{-\gamma}\mathfrak S U/L$。

**真实可读的量。** 在 $I\subset[1,H)$ 任一整数区间，
$$
 \sum_{n\in I}\theta(n)G(n)=|I|M_G+O_A(H/L^A),\qquad
 \sum_{n\in I}f(n)G(n)=|I|M_G+O_A(H/L^A). \tag{3}
$$
每项仅查询一个约化行 $n\equiv H\bmod e$。第一式用最大前缀 Bombieri–Vinogradov，第二式再用 (1)。对 $G^2$ 两式亦成立，主项换成 $\mathbb E G^2$。其模数至多 $H^{1/5}$，每个系数绝对值不超过 $3^{\omega(q)}\le\tau(q)^2$。若每行最大误差为 $E_q$，则
$$
 \sum \tau(q)^a E_q\le(\sum E_q)^{1/2}(\sum\tau(q)^{2a}E_q)^{1/2}.
$$
逐行平凡界 $E_q\ll HL^2/q$ 和固定阶除数矩 $\sum_{q\le H}\tau(q)^m/q\ll_m L^{2^m}$ 只损失固定对数幂。后一式由逐素数 Euler 因子 $1+2^m/p+O_m(p^{-2})$ 即得。故 (3) 及二阶版只需约化报告。特别地，$B_\theta,R_\theta\ll\mathfrak S H$，因为除去小于固定筛截止的反射素数后，反射素数处 $G=1$。

## 4　加权的合数质量与删去的素数质量

**定理 A。** 对固定筛和移动筛，在 (1) 下对所有整数区间 $I\subset[1,H)$ 一致有
$$
 \boxed{\begin{aligned}
 \sum_{n\in I,\ n\text{ 合}} f(n)G(n)&=c|I|M_G+o(HM_G),\\
 \sum_{p\in I,\ p\text{ 素}}(\theta(p)-f(p))G(p)&=c|I|M_G+o(HM_G).
 \end{aligned}} \tag{4}
$$
区间很短时误差仍按 H 计。关键是同一模数中同时出现本端的除数和另一端的反射条件。

### 4.1　联合余类估计

设 B 表示 G 或尾组筛 W，其水平至多 $H^\beta$，$\alpha+\beta<1/2$，$\alpha>0$ 固定。移动筛可取任意小的固定正 $\beta$。令 $N_Y(I)$ 为两个前缀的差。则
$$
 \sum_{2\le d\le H^\alpha}
 \left|\sum_{n\in I,\ d\mid n} f(n)B(n)
 -\frac{cM_B}{d}\sum_Y N_Y(I)1_{(d,W_Y)=1}\right|\prec H .\tag{5}
$$

展开 B 的 e 行。若 $(d,e)>1$ 则交集为空，因为 $(e,H)=1$。否则在模 $de$ 唯一行 a 上有 $(a,de)=d$，故偏差方向恰给出 $1_{(d,W_Y)=1}$。在此指标成立时，e 的局部修正除以 e 可换成 $1/\varphi(e)$，相对误差 $O(L/z_{\sqrt H})$。补回与 d 不互素的 e 所造成的绝对和至多
$$
 \sum_{p\mid d}\ \sum_{p\mid e,\ e\le H^\beta}1/\varphi(e)
 \ll L\sum_{p\mid d}1/(p-1)\ll L^2/z_{\sqrt H},
$$
因为此时 $p\ge z_Y$。再对 d 作调和求和仍有任意对数节省。真实 θ 部分只有 $n=d$ 为素数时可能出现，合计 $O(H^{\alpha+\beta}L)$。同一 q 的分解至多 $\tau(q)$ 种，用 §3 的加权误差界支付。区间只损失两次前缀。证毕。

### 4.2　一个素数区间已经承载主项

取 $Z_0=z_{2H},\ Y_0=H^{1/\sqrt U}$，令 $\mathcal D$ 为 $(Z_0,Y_0]$ 中的素数。其倒数和 $S_0=\tfrac12\log U+o(1)$，无命中乘积 $V_0\asymp U^{-1/2}$。取相邻奇偶阶 $j\asymp U^{1/4}$ 作 Bonferroni 容斥，模数至多 $Y_0^{j+1}=H^{o(1)}$，独立模型截尾误差至多 $(1+S_0)^{j+1}/j!$，乘 $\log U$ 仍趋零。

将 (5) 用于 G，先估计至少有一个 $\mathcal D$ 因子的位置。每个非空平方自由乘积只出现一次，全部局部指标为 1。所得质量为
$$
 c M_G(|I|+O(\sqrt H))(1-V_0)+o(HM_G)=c|I|M_G+o(HM_G).
$$
其中真素数本身只贡献 $O(Y_0 L H^{1/10})$，可忽略。另对 $p\le Z_0$ 用 (5) 求和，早期 $n\le H/L^3$ 贡献 $\ll HM_G L^{-3}\sum_{p\le Z_0}1/p$ 加总余项。晚期只有 $z_{H/L^3}\le p\le Z_0$ 可出现，倒数和为 $o(1)$。故这些小素因子的贡献为 $o(HM_G)$。

### 4.3　用尾组筛处理接近半水平的模数

固定 $1/3<\alpha<1/2$，再取固定 $j_0$ 使 W 的水平指数小于 $(1/2-\alpha)/2$。移动筛时直接取 $W=G$。对 $Y_0<p\le H^\alpha$，只看不含 $\mathcal D$ 因子的 p 倍数。用 W 加权和上一节的存活容斥。此时 (5) 的 d 截止须放宽至 $H^{\alpha'}$，其中 $\alpha<\alpha'<1/2-\beta$，足以吸收 $Y_0^{j+1}$。模数 $p d'$ 中只有 p 超过 $Y_0$，故无重复。总质量至多
$$
 c H M_W\sum_{Y_0<p\le H^\alpha}\frac1p
 \left(V_0+O((1+S_0)^{j+1}/j!)\right)+o(HM_W)=o(HM_W).
$$
外和为 $O(\log U)$。记这些位置的并集为 T。因 $G>0$ 蕴含 $W\ge1$，
$$
 \sum_{n\in T} f(n)G(n)
 \le \left(\sum_{n\in T} f(n)W(n)\right)^{1/2}
      \left(\sum_{n<H} f(n)G(n)^2\right)^{1/2}=o_\alpha(HM_G).
$$
最后一步用 $M_W/M_G=O_\alpha(1)$ 和 (2)–(3)。这一步避免把全余类观察范围偷增至 $H^{1/2+\beta}$。

### 4.4　真正接近平方根的半素数

余下合数只能是 $n=rs$，$H^\alpha<r\le s$ 均为素数。无须 f 具有额外分布，对全部这些实际乘积有
$$
 \sum_{r,s:\ rs<H,\ H^\alpha<r\le s}\log(rs)G(rs)
 \ll HM_G\big(\log(1/(2\alpha))+o_\alpha(1)\big)+O_A(H/L^A). \tag{6}
$$
这里和式只取素数 r,s。对每个 $r\le\sqrt H$，在 $r\le s<H/r$ 对 s 作最大前缀 BV。每个 e 均小于 r，行 $s\equiv H/r\bmod e$ 用模逆解释，是约化行。水平至多 $H^{1/10}$，远小于 $(H/r)^{1/2}$。在该区间 $\log(rs)/\log s\le 3$，故可用真实 θ 加权和作上界。主项 $\ll HM_G/r$，取整及 BV 余项合计可吸收。再用 Mertens 即得 (6)，隐常数不随 $\alpha$ 增大。P37 的移动窄带同理将对数因子换为 $O(L^{-1/8})$。

先固定 $\alpha$ 取上极限，再让 $\alpha\uparrow1/2$。这给 (4) 首式。由 (3) 相减得第二式。证毕。

## 5　混合与自配对的区别

### 5.1　混合误差和自配对的下侧

以下 G 先取固定筛，$J=(H/2,H)$。因 $h$ 在真素数上非正、在合数上非负，分别估计两种符号后取较大者，无需相加。反射素数小于 Z 的部分平凡为 $O(ZL^2)$。由 (4)，
$$
 |B_f-B_\theta|\le c|J|L M_G+o(\mathfrak S H),\qquad
 R_\theta-R_f\le 2cHL M_G+o(\mathfrak S H). \tag{7}
$$
第二式只需在原有素数对中计算被删去的权重，每端各付一次。真实端换为 Λ 仅增加 $O(\sqrt H L^3)$。这些估计没有预设真实主项。

混合误差随 c 的线性阶一般不能改进为 $o(c)$ 的一致系数。v4 §5 中同 c 的两条 $\mathcal I_1$ 序列在 E 上差为 $(c/2+o(1))\mathfrak S H$，因为 v3 正见证给半主项，负见证为零。故至少一个偏离真值不小于 $(c/4-o(1))\mathfrak S H$。这里先固定 c 再令 H 增大。若另知 $B_\theta\ge\kappa\mathfrak S H$，混合零见证就必须满足 $c\ge 2\kappa/C_G$，其中 $C_G=\limsup_{H\to\infty} LM_G/\mathfrak S<\infty$，允许只沿目标列取上极限。这是必要界，未证明常数最优。

### 5.2　自配对上界与达到上界的全局状态

**定理 B。** 再假设 v3 精确排除规则，即固定初段后 $n\in I_Y,\ (n,W_Y)>1$ 时 $f(n)=0$。则
$$
 \limsup_{H\to\infty}\frac{R_f(H)}{\mathfrak S H\log\log H}
 \le c e^{-\gamma}. \tag{8}
$$
对于每个固定 $0<c\le1$，对任何预先指定的充分稀疏偶数列 $E=(H_j)$，$H_{j+1}\ge H_j^2$，有一条全局二值序列，在该列上比值收敛到右端。它满足 v3 的 $\mathcal I_0$ 清单和 (1)。另有同 c、同清单的状态在该列上 $R_f=O(\mathfrak S H)$。

**上界。** 至少一端为真素数的贡献至多 $2\sum_{m<H}\theta(m)f(H-m)\ll \mathfrak S H$，由固定筛 (3) 即得。对合数两端舍弃任一端小于 $H/L^5$ 的位置，代价 $O(H/L^3)$。改取移动筛 G。若 $f(H-n)>0$，支撑规则迫使 $G(n)=1$。故剩余贡献至多
$$
 L\sum_{n<H,\ n\text{ 合}} f(n)G(n)
 =(c e^{-\gamma}+o(1))\mathfrak S H U
$$
由 (4) 和移动筛的主项得到。

**达到上界。** 如 v4 §5，固定足够长的初段，强制 $[H_j-H_{j-1},H_j]$ 和中心为零，内部按 $x+y=H_j,\ x<y$ 配对。令
$$
 C(n)=\frac{W_Y}{\varphi(W_Y)}1_{(n,W_Y)=1},\quad
 p_n=C(n)/\log n,\quad r_n=(1-c)1_{n\in\mathbb P}+c p_n .
$$
每一对使用同一个均匀随机数 V，以 $V\le r_n$ 为 n 的入选条件，不同对独立。如此边际不变，联合入选概率为 $\min(r_x,r_y)$。每对至多两个坐标，v4 §5 的逐行集中、立方体碰撞和有界差分证明完全适用。特别是任意两个不同立方体顶点的取值一旦指定，剩余自由参数至多有 $O_k(X^{k-1})$ 种，同块的顶点值对仅 $O(X)$ 种，故碰撞比例 $O_k(1/X)$。因此任意固定阶 Gowers 比较及由它推出的 A、S 均保留。初段和强制带的处理与 v3 一致。

在 $x,y\ge H/L^5$ 且均通过各自筛选时，Mertens 一致给
$$
 p_x,p_y=(e^\gamma+o(1))/U,\qquad
 \min(r_x,r_y)\log x\log y
 \ge (c e^{-\gamma}+o(1))U C(x)C(y).
$$
未通过时右侧为零。v3 §4.3 的双端筛积给该内部区间的有序和 $\sum C(x)C(H-x)\sim\mathfrak S H$。具体地，按两端二进段切分，用 v3 §3 的分组容斥，上界和余项的模数为 $H^{o(1)}$。两端共同筛的素数局部因子为 $(1-\nu_p/p)/(1-1/p)^2$，$\nu_p$ 为 $0,H\bmod p$ 的不同值数，单端筛的局部因子为 1。最小截止以上的乘积尾为 $1+o(1)$。去掉中心及两端短区间的平凡代价为 $O(H/L^3+L^2)$。由此得到期望下界。单块变动不超过 $2L^2$，故集中误差 $O(\sqrt H L^{5/2})$ 几乎必然最终成立。与上界合并即得等号。

若每个坐标使用独立随机数，边际仍为 $r_n$，期望展开只涉及 $\theta*\theta,\theta*C,C*C$。第一项由固定筛控制，后两项用 v3 双端及单端筛积，均为 $O(\mathfrak S H)$。同样的集中估计给第二个状态。两条序列都可一次固定到所有尺度。证毕。

**信息含义。** 在精确给 c 的条件类中，同一对状态的混合平均、任意固定阶一致性及自卷积平均可以同时合格，而指定自配对的差仍达到 $(ce^{-\gamma}+o(1))\mathfrak S H U$。若报告必须兼容真 θ，可给商报告加上 $0\le c\le r$ 的上界。任给 $r>0$，选 $0<c\le\min(1,r)$，两状态和 θ 都可兼容。这只证明估值上的差距，不能据此宣称零配对。自配对零见证另见下一节。

### 5.3　补上互斥构造的端点 $c=1/2$

这里证明的是约化输入、(1)、v3 支撑和 $\mathcal I_1$ 的混合平均与指定谱清单下的 **$R_f=0$**。不要求 $B_f=0$，也不声称这条状态有全部高阶 Gowers 比较。

对每个充分大的二进段 $Y/2<n<Y$，取 $w=\log Y/\log\log Y$，令 $\mathcal R_Y$ 和 $b_Y$ 为 v4 §7.1 的
$$
 \mathcal R_Y=\mathbb P\cap(\sqrt Y e^{-w}/2,\sqrt Y/2],\qquad
 b_Y(x)=\sum_{r\in\mathcal R_Y}\frac{\log x}{r\log(x/r)} .
$$
令 $s(n)$ 为 $n=rt,\ r\in\mathcal R_Y,\ t$ 为素数的指标。设分数入选率
$$
 a(n)=(1-b_Y(n)/2)1_{n\in\mathbb P}+s(n)/2.
$$
二进端点取零。由 v4 §7.1–7.2，$a(n)\log n-\theta(n)$ 在该段上的全余类前缀总误差对每个固定半水平以下的截止有任意对数节省。两侧都是原来确定性新增量及删除期望的一半。其证明只用单段估计，二进拼接时对 $Y\le X^{1-\delta}$ 用平凡行界，对其余 $Y\le2X$ 使用指数 $1/2-\delta/2$ 的估计，$O(\log X)$ 段损失可吸收。这里非互素行因新因子均超过所用局部截止而没有变动。新增合数满足 v3 支撑。

现在取 $r_n=(a(n)+p_n)/2$。在素数上 $b_Y(n)/2\sim2/\log\log Y$，而 $p_n\sim e^\gamma/\log\log Y$。因 $e^\gamma<2$，充分大后 $a(n)+p_n\le1$。在合数上 $a(n)\le1/2,\ p_n=o(1)$。端点同样成立。因此每对可以按 $r_x,r_y,1-r_x-r_y$ 互斥抽样。取 v4 §5 同样的强制零带，保证所有指定大 H 的 $R_f(H)=0$。全余类期望减 θ 为 $d_X/2$ 加任意对数节省，抽样误差和混合清单按 v2 §6、v3 §4.3 控制。正见证可直接用定理 B。因此在这套清单中，即使允许的系数区间仅为 $[0,1/2]$，仍有兼容真 θ 的自配对正、零共同报告。这个端点是充分条件，未证明必要性。

## 6　无需整个全余类向量的主项刚性

**定理 C。** 不用 (1)，也不要求 v3 支撑。对固定筛 G，只需以下输入。§6.1 另给总计三个标量的充分版本。

1. 两个真实中心的标量估计
$$
 \sum_{n<H}h(n)G(n)=o(\mathfrak S H/L),\qquad
 \sum_{n<H} f(n)G(n)^2=O(\mathfrak S H/L).
$$
2. 对每个固定 $1/3<\alpha<1/2$，一个非负原始统计量
$$
 T_\alpha(f)=\sum_{p\le H^\alpha}\sum_{\substack{p<n<H\\p\mid n}} f(n)
 =o(\mathfrak S H/L).
$$

则 $|B_f-B_\theta|+|R_f-R_\theta|=o(\mathfrak S H)$。第一组由约化行 $q\le H^{1/5}$ 的任意对数节省推出。第二组只需 p 为素数的零行，真值为零。$\alpha$ 可只取任一固定递增趋于 $1/2$ 的序列。没有把这一列假设说成一个固定半水平以下的截止。

**证明。** 最小素因子不超过 $H^\alpha$ 的合数总 f 质量至多 $T_\alpha$。其 G 加权质量至多
$$
 \sqrt{T_\alpha\sum fG^2}=o(\mathfrak S H/L).
$$
其余由 (6) 再令 $\alpha\uparrow1/2$。由第一个标量估计，素数删除量也同阶，故 $\sum |h|G=o(\mathfrak S H/L)$。对 B 直接在反射素数处使用 G。对 R 使用
$$
 |R_f-R_\theta|\le\sum_{n<H}|h(n)|(f(H-n)+\theta(H-n)).
$$
若 $H-n$ 与全部筛素数互素，用 $G(n)=1$。其余反射点要么为小素数，要么属于上述小因子合数，合计代价至多 $L(2\sum_{p<Z}\log p+T_\alpha)$。证毕。

这加强了 P38 所需输入。P38 由全余类估计先给小因子任意对数节省，再用平凡除数二阶矩。这里二阶矩直接对 f 用真实约化报告控制，因此只需临界尺度小 o。对 $c=0$，(1) 蕴含定理 C 的全部条件。固定目标的估值刚性仍不等于目标严格正性。

### 6.1　把非互素条件压成一个给定的标量

在允许增加确定观测时，可以用单一的非负权重族
$$
 T_*(H;f)=\sum_{p\le\sqrt H}\left(1-\frac{2\log p}{L}\right)
 \sum_{p<n<H,\ p\mid n} f(n)
$$
代替第二组条件，只需 $T_*=o(\mathfrak S H/L)$。因为每个固定 $\alpha<1/2$ 都有 $(1-2\alpha)T_\alpha\le T_*$。该观测在 θ 上精确为零。它确实读到接近半水平的零行，不能声称只凭所有固定 b 的误差估计就能按原精度读出这个值。

因此仅用三个预先给定的标量表达式，就有一套保证主项刚性的充分条件。三个表达式均线性作用于 f，$G^2$ 是已知算术系数。若它们的报告分别给出 $|\sum hG|\le a,\ \sum fG^2\le b_2,\ T_*\le t$，则在任何同一兼容状态中
$$
 \sum |h|G\le a+2\sqrt{b_2 t/(1-2\alpha)}
 +2\sum_{r,s:\ rs<H,\ H^\alpha<r\le s}\log(rs)G(rs)
$$
末项只取素数 r,s。$B$ 的绝对误差至多是此式右侧乘 L 再加 $O(ZL^2)$，$R$ 的误差至多是右侧乘 $2L$ 再加 $Lt/(1-2\alpha)+O(ZL^2)$。这是联合上界，未把重复读数视作独立测量。它允许在看到预算后对合法的 $\alpha$ 取最优值，若用渐近版本 (6) 则仍要注意固定参数的量词。没有证明三个方向均为必要，也未把主项误差阈值称为严格正性阈值。

## 7　v4 式 (11)、(12) 的显式分离方向

P38 对 P37 支撑可直接用 G。v4 的允许集更大，小因子合数原本也能参与补偿。下面给它们加上**同一批全余类观测生成的负项**，并控制同一模数上的多行收费。

固定 $1/3<\alpha<b<1/2$。取 §3 的固定筛 G 及尾组 W，选 $j_0$ 使 W 的水平 $H^\beta$ 满足 $\alpha+\beta<b$。被去掉的前 $j_0$ 组素数均不小于 $H^{2^{-j_0}/120}$，而 $H-n<H$，故这几组实际命中数之和不超过 $120\cdot2^{j_0}$。于是有固定常数
$$
 0\le G(n)\le K W(n),\qquad K=2^{120\cdot2^{j_0}}.
$$
K 只依赖所选间距，可能极大。取带符号函数
$$
 g(n)=G(n)-K W(n)\sum_{p\le H^\alpha}1_{p\mid n}. \tag{9}
$$
若 n 有任一小素因子，则 $g(n)\le0$，即使 G 极大也成立。对所有 $p>H^\alpha$ 的素数，$g(p)=G(p)$。在 $1\le n<H$ 此式用前缀 $t=H-1$ 表示；没有乘上两个未知观测值。负项逐项为
$$
 -K\lambda_e^{W}\,1_{p\mid n,\ e\mid H-n}.
$$
$(p,e)>1$ 时行为空，否则是 $q=pe\le H^b$ 的单行，$(a,q)=p$。每 q 行系数绝对值之和至多 $1+K\omega(q)$。不能因为每个 $(p,e)$ 只出现一次就免费忽略 $\omega(q)$。

### 7.1　削去素因子特别多的模数

取 $T=\lceil100\log\log H\rceil$，删去负项中 $\omega(q)>T$ 的行，得 $\tilde g$。对任意 $0\le v(n)\le\log n$，
$$
 \left|\sum_{n<H}v(n)(g(n)-\tilde g(n))\right|
 \le 2KHL\sum_{q\le H^b,\ \omega(q)>T}\frac{\omega(q)}q
 \ll_K HL\,2^{-T}\sum_{q\le H}\frac{4^{\omega(q)}}q
 \ll_K H/L^{50}. \tag{10}
$$
最后用 Euler 乘积 $O(L^4)$。故 $\tilde g/(1+KT)$ 是 v4 两个对偶问题的合法归一化方向。若需要对 q 使用完整区间 J，可用两次前缀并多付因子 2。这里直接使用全区间。

### 7.2　对全部候选状态的下界

令 $\Delta_b(H)$ 为 v4 §8 的距离，要求混合配对为零，允许另加自配对为零，亦可要求 Λ 端为零。对任一候选分数向量 v，禁位上 $v=0$。在大素数上 $g\ge0$，每个被迫删去、反射为大素数的 p 贡献 $\log p$。在小素数上最坏损失 $O_K(H^{\alpha+\beta}L)$，因为 $W\le H^\beta$ 且 p 只有一个素因子。小因子合数贡献非负，其余合数按 (6) 收费。因此
$$
 \boxed{
 (1+KT)\Delta_b(H)\ \ge\
 \frac{B_\theta(H)}{L}
 -C\frac{\mathfrak S H}{L}\big(\log(1/(2\alpha))+o_\alpha(1)\big)
 -O_{\alpha,b}(H/L^{40}) .} \tag{11}
$$
这里 C 为与 $\alpha,b$ 无关的绝对常数。反射素数 $m<Z$ 的损失至多 $O(ZL)$，已吸收。证明对每个候选 v 同时成立，由 (10) 分别应用于 v 与 θ 并取下确界即可。仅要求混合零配对时也可直接代入 v4 式 (12)。同时要求自配对零时可行集更小，同一下界仍成立。

若只要求自配对为零，则每个不同素数对 $x+y=H$ 的两个入选率之和至多 1，故删去的权重至少 $\min(\log x,\log y)\ge\log x\log y/L$。两素数均大于 $H^\alpha$ 时两处 G 均为 1。中心及小端至多损失 $O(H^\alpha L+L)$。因此 (11) 替换 $B_\theta$ 为 $R_\theta/2$ 后仍成立。

**推论。** 若沿某子列 $B_\theta\ge\kappa\mathfrak S H$，$\kappa>0$ 固定，则先取 $\alpha$ 充分接近 $1/2$，再取固定的 $b\in(\alpha,1/2)$，得到
$$
 \Delta_b(H)\gg_{\kappa,\alpha,b}
 \frac{\mathfrak S H}{L\log\log H}.
$$
这在整个 v4 候选多面体中显式排除了任意对数节省。P37 限制支撑时没有小因子补偿项，直接用 G 可省去这里的 $\log\log H$ 损失。没有证明损失必要。若 $B_\theta=o(\mathfrak S H)$，此检验可能失去判别力。尤其不能把真实主项下界作为免费输入。

### 7.3　进一步压缩为每个 H 一个带符号的线性观测

**定理 D。** 若可自行指定新增观测，只需一个预先给定的线性方向即可保证主项刚性。在只要求二值上界和 v3 排除规则的类上，其读数精度的小 o 不能普遍放宽为大 O。以下不要求从原商报告中免费读出它。

令
$$
 j_0=\lfloor\log_2\sqrt U\rfloor,\quad
 \beta_H=(12+4j_0)2^{-j_0}/120,\qquad
 \alpha_H=1/2-\beta_H .
$$
取与 (9) 同样的 W、K，故 $\beta_H\to0,\ K=\exp(O(\sqrt U))=L^{o(1)}$。定义
$$
 k(n)=\sum_{p\le H^{\alpha_H}}1_{p\mid n},\quad
 g_*(n)=G(n)-(2K W(n)+1)k(n),\qquad
 D_*(H;f)=\sum_{n<H}(f(n)-\theta(n))g_*(n). \tag{12}
$$
这些系数不依赖 f。只要
$$
 D_*(H;f)\ge-o(\mathfrak S H/L), \tag{13}
$$
即负部为 $o(\mathfrak S H/L)$，便有 $|R_f-R_\theta|+|B_f-B_\theta|=o(\mathfrak S H)$。绝对值为小 o 当然也足够。真实 θ 在该方向上的偏差精确为零。

**证明。** 若 $k(n)>0$ 则 $g_*(n)\le-G(n)-1$。若 $k(n)=0$ 则 $g_*(n)=G(n)$。记小因子合数集为 C，剩余合数集为 N。写 $P_G=\sum_{p<H}(\theta(p)-f(p))G(p)$。按三类位置展开即得
$$
 P_G+\sum_{n\in C}f(n)(G(n)+1)
 \le -D_*+\sum_{n\in N}\log n\,G(n)
       +\sum_{p\le H^{\alpha_H}}\log p\,(2K W(p)+1). \tag{14}
$$
最后一项 $O(KH^{1/2}L)$。N 的项为 $o(\mathfrak S H/L)$，因为对任意固定 $\alpha<1/2$，最终 $\alpha_H>\alpha$，按 (6) 先取上极限再令 $\alpha\uparrow1/2$ 即可。故 $\sum |h|G$ 和 $\sum_{n\in C} f(n)$ 都是 $o(\mathfrak S H/L)$。依 §6 的点态比较即证。这里没有使用 f 的约化分布或 $G^2$ 报告。

**准入成本。** 展开只用 $q\le\sqrt H$，负项如 (9) 逐个解 CRT。每 q 系数绝对值之和不超过 $1+(2K+1)\omega(q)$。如 (10) 删去负项中 $\omega(q)>T$ 的行，对任意 $0\le f\le\log$ 的总影响均为 $O(H/L^{49})$。删除后每 q 成本为 $L^{o(1)}$。如改用单位对偶范数，读数误差也须除以相同归一化因子。这是明确的新增接口，其模数上界随 H 逼近半水平。只给每个固定 $b<1/2$ 不能直接调用这一精度的整份读数。若只愿读固定 b，可逐个固定 $j_0$ 后配合极限使用一族方向。定理 D 说明一个方向足以控制主项，没有证明该方向是所有成功证明的必要输入。

### 7.4　单方向精度的大 O 反例

取 $H=2^t$，因而 $\mathfrak S$ 为正常数。选
$$
 H^{2/U}<p\le H^{3/U},\qquad H^{4/U}<q\le H^{5/U}
$$
为素数，选充分大的固定偶数 R，如下文所定，取 $\delta=1/(10R+100),\ Z_1=H^\delta$。要求 $H/3<n<H/2$，$p\mid n,\ q\mid H-n$，除 p、q 外无素数 $\ell<Z_1$ 整除 $n(H-n)$。对充分大 H，p、q 均小于 W 的截止 $H^{2^{-j_0}/120}$，且都大于 $z_{2H}$。同时 W 的截止最终小于 $Z_1$，因为 $2^{-j_0}/120$ 趋零而 $\delta$ 固定。因 H 是 2 的幂，p 不能整除 $H-n$，q 不能整除 n。每个满足条件的 n 唯一决定 p、q。两端都是满足 v3 支撑的合数。每一端在 W 的筛集中恰有一个不同的素因子，因此两处 $W=G=0$，而两处 $1\le k\le 1+1/\delta$，其余不同素因子至少为 $H^\delta$。

**供给证明。** 固定 p、q 后，CRT 给长度 $H/(6pq)+O(1)$ 的参数区间。对 $\ell<Z_1$ 且 $\ell\ne p,q$，须排除的参数余类数 $\nu_\ell$ 在 2 处为 1，其余为 2。独立存活乘积 $\prod(1-\nu_\ell/\ell)\asymp L^{-2}$，常数一致。为给出下界，照 §3 以 $Z_1$ 分组，用偶阶 $r_j=R+2j$ 上界 $F_j$ 和相邻奇阶下界。令 $E_j={t_j\choose r_j+1}$ 为二者之差，$t_j$ 改数命中的坏素数。逐点下界为
$$
 \prod F_j-\sum_j E_j\prod_{i\ne j}F_i .
$$
Mertens 保证各组概率和至多某绝对常数 $C_0$，单素数命中率至多 $2/3$，故各组零命中概率至少 $e^{-3C_0}$。独立模型中 $\mathbb E E_j\le C_0^{r_j+1}/(r_j+1)!$，$\mathbb E F_j$ 至少为该组零命中概率。先选 R 使 $\sum_{j\ge0}e^{3C_0}C_0^{r_j+1}/(r_j+1)!<1/2$，则上述下界的期望至少为存活乘积的一半。所有展开模数至多 $Z_1^{2R+6}<H^{1/4}$。各项取整损失至多 $2^{\omega(d)}$，每个 d 重数至多组数加一，合计 $O(H^{1/4}L^2)$，小于主项。故每对 p、q 的供给 $\gg H/(pq L^2)$。两个区间的素数倒数和分别趋于 $\log(3/2),\log(5/4)$。由唯一性，至少有 $\gg H/L^2$ 个互不相交的反射对。

任选 $\lfloor c_1 H/L^2\rfloor$ 对，$c_1>0$ 足够小，在 θ 上将它们的两端全部置为对数权。其余位置不变。于是
$$
 -D_*\asymp H/L,\qquad R_f-R_\theta\gg H.
$$
精度大 O 在这个单独接口上确实不够。若需全局序列，在 $H_{j+1}\ge H_j^2$ 的 2 幂列上逐块加入这些点。旧块总权为 $O(\sqrt H L^2)$，且 $|g_*|\le H^{1/10}+O(K H^{\beta_H}L)$，所以旧块对当前读数的影响为 $o(H/L)$。所有添加只增加自配对。由此得到同一序列在指定列上的反例。删行版由 (10) 同样成立。

**限度。** 该反例针对单独 (13) 及二值、支撑约束。未声称它满足原有全部约化、平均或 Gowers 输入。它显示的是自配对估值误差，未构造混合正零分离，亦未确定严格正性的临界常数。

## 8　封闭性、复核结论与待办

1. **原封闭域。** 对 v3 商报告，c 仍被隐去。加入上界 $c\le1/2$ 后，§5.3 给 $\mathcal I_1$ 下的自配对零见证，§5.2 给同 c 的正见证。θ 也满足这份上界。各报告中心可统一用 θ 并按 v2 事先冻结阈值。所有推理须在整份报告的兼容集上健全。相同历史决定同一下一查询，归纳到任意有限停止时刻即得共同输出。固定随机种子同理。任意有限组合、非线性后处理、误差相消、回溯均不改变同一见证已兼容全部输入的事实。该结论针对 **自配对**，端点未得混合零见证。
2. **增强输入。** 在 P38 的全余类精度下，或仅给定理 C 的观测时，原主项差距消失。不能沿用旧见证，也不能从此倒推出真素数严格正性。v4 的等价判据仍有效，(11) 给出其中一个显式方向。所需方向随 H 和精度规则改变。没有证明有限个固定方向决定一切。
3. **P37 复核。** 其 GRH 条件下每个 r 的素数进程主项至少为 $H^{0.29+o(1)}/L$，端点误差至多 $H^{0.25+o(1)}$。两线性式容斥的取整总损失 $H^{o(1)}$，汇总 r 后 $H^{1/2+o(1)}$，低于单格供给。CRT 配对确实保证非互素行与 K 的因子行，但未给全部约化行。本稿新证明不使用该 GRH 供给论断。
4. **P38 复核。** 筛项只读约化余类，半素数的第二因子有 BV 幂次余量，先固定 $\alpha$ 再取上极限的次序正确。用 §3 的显式分组筛可独立重推其主项刚性，且得定理 C。P38 的结论与 v4 §7 相容。P38 的刚性结论并不判定 v4 的零见证能否单独存在。
5. **依赖与复现。** (4)、(7)、(8) 的上界、定理 C 和对偶分离仅用本稿明示的输入、Mertens 和真实最大前缀 BV。全局达到上界还用 v3 的高阶比较与双端筛积。端点构造另用 v4 §7 的半素数分布证明。重跑 v4 有限脚本通过。下列新脚本核对筛的整值、二阶矩、联合行、截尾方向、互斥对偶和式 (14)，并不证明渐近定理。尚无外部独立复审或 Lean 验证，不涉及 GRH、ZFC 下不可证明性。

内部依据为 AMR_PAS_joint_global_v2.md 至 v4、AMR_P37_near_balanced_transport.md、AMR_P38_joint_sieve_separation.md。外部核对用 [Bombieri–Vinogradov 定理 20.2](https://public.websites.umich.edu/hlm/math775/ch20.pdf) 和 [Tao 筛法讲义，命题 14、引理 17](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/)。本稿分组上界筛自行展开，不需要对组合筛额外假定二阶矩。未引入新的研究台或 GitHub 形式化声明。

有限复现命令为 python3 PAS_reflection_check.py。测试采用小型示例分组，输出如下。

~~~text
sieve moments: 512 patterns, exact means 26872081/127733760 53746391/255467520
mixed divisibility / local support: 581 coprime rows
signed rows and penalty: 2047 points, retained row norm 33 <= 33
coupling extrema: 169 pairs of marginals
single direction (14): 16384 binary states, 512 lower sieve patterns
PASS (finite algebra only)
~~~

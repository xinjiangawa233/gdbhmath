# 六次幂反射相关：443 中间偶数层的双标记截除与有符号归约

2026-12-14（北京时间）｜独立纸面研究；未启动 Work 或 Codex，未运行 Lean，未提交研究台。冻结 N27 与原三次过渡。本文区分经典已证解析输入、依赖旧稿接口的算术结论和模型结论。

## 0. 裁决

| 状态 | 结论 |
|---|---|
| **CONDITIONAL（经典筛与 N20 接口；不需要 GRH）** | 先取六次幂目标 \(H\to\infty\)，再取 \(\epsilon\downarrow0\)。所有满足 \(j\le R/10\) 的偶层总绝对质量为 \(O_f(\epsilon^{1/100})\)，不另限 \(h\)。这剔除了 443 原中间区的一整个纵向区域。 |
| **PROVED** | 这两族非负矩，即使允许逐点优化参数，也不能逻辑上推出全中间区消失。存在通过全部这些矩不等式的单位点质量，且对应的连续因子表可以让真实三次轮廓的交错差分很大。 |
| **PROVED** | 对给定平方自由偶层，原带符号和精确变成 \(d<q,\ dq=H-m\) 的单边平方根壳层和，奇偶条件可展开为两个 Möbius 核。截去短端点的归一化误差趋零。 |
| **FAILED / OPEN** | 仅用两族矩或固定半水平的 Balanced (2) 关闭整个中间区失败；真实算术绝对质量是否趋零仍 OPEN。未得到所列有符号核的消去，N116 与逐点六次幂 Goldbach 均仍 OPEN。 |

第一条在本文采用的标签下叫 CONDITIONAL，因为它依赖由原文和旧审计重核的经典 Henriot 上界及 N20 频率接口；这不是新增数论猜想。如果把该经典定理与接口作为可引用的既有定理，它是无 GRH 的纸面推论。未声称已获外部独立验收。

## 1. 冻结对象与量词

\(H=2n^6,\ L=\log H,\ R=\log(1/\epsilon),\ 0<\epsilon<1/20\)，\(S=S(H)\gg1\) 是原二元 Goldbach 奇异级数，归一化 \(\mathcal N=L^2/(SH)\)。\(t=H-m>1,\ 1<m<H\)，只对平方自由 \(t\) 计层。令
\[
D_H G(x)=\sum_{d\mid x}\mu(d)G(\log d/L),\qquad
w(m)=\mu(m)D_H f(m).
\]
这里 \(f\) 是固定 N27，\(F=F_\epsilon\) 在 \(a_0=1/2-\epsilon\) 前恒为 1，在 \(b_0=1/2-\epsilon/2\) 后恒为 0，之间为原 \(1-3z^2+2z^3\)（\(z=(x-a_0)/(b_0-a_0)\)）。定义
\[
 X=H^\epsilon,\quad j=\#\{p\mid t:p>X\},\quad h=\#\{p\mid t:p\le X\},\quad k=j+h,
\quad
 A_{j,h}=\mathcal N\sum_{\substack{t\ {\rm sf}\\j(t)=j,\, h(t)=h}}|w(H-t)D_HF(t)|.
\]
所有 \(\limsup_H\) 沿 \(H=2n^6\)。二元上界实际对一般偶数也成立，未利用六次幂的额外结构。估计中的标记参数先固定，\(H\) 的阈值可依固定 \(\epsilon\)，但最终隐常数不依 \(\epsilon\) 或层数。固定因子层结果未被逐层求和。

原中间区 \(\mathcal M_\epsilon=\{2\mid k,\ R/3<k<4.43R,\ j+0.45h<3.47R\}\)。以下不会修改其边界的旧常数。所有关于旧裁决的比较均按原稿及现有审计，不将它们冒充本轮新结果。

## 2. 局部边界矩：大、小因子分别标记

**引理 L。** 固定 \(0<\alpha\le1,\ 0<\beta<1/2\)。则
\[
 \limsup_H\sum_{\substack{j,h\\ k\ge2,\ 2\mid k}}
     \alpha^j\beta^h A_{j,h}
 \ll_{f,\alpha,\beta}\epsilon^{1-2\alpha}.
 \tag{L}
\]
不另限 \(h\)。\(\alpha=\beta=r<1/2\) 时恢复 Growing-layers §3 的总低标记矩。

**证明。** 定义 \(J=[1/2-2\epsilon,1/2+2\epsilon]\)，\(B(t)=\#\{d\mid t:\log d/L\in J\}\)。短端点 \(t<H/L^{20}\) 上，\(|wD_HF|\ll_f\tau(H-t)\tau(t)\)；Cauchy 及 \(\sum_{m\le x}\tau(m)^2\ll x\log^3(2x)\) 给未归一化 \(O_f(HL^{-7})\)，标记不超过 1。其余 \(1-\log t/L\le20\log L/L=o_H(\epsilon)\)。偶层互补除数的 Möbius 符号相同，用 \(\sum_{d\mid t}\mu(d)=0\)，可将每对系数写为 \(F(x)+F(\log t/L-x)-1\)，只有命中 \(J\) 才非零。若最小素因子坐标 \(u_{\min}=(\log P^-(t))/L<\epsilon\)，改按是否含该素因子配对，非零差的较小除数已在 \(J\)，且 Lipschitz 常数 \(3/\epsilon\)。故
\[
 |D_HF(t)|\ll B(t)\min(1,u_{\min}/\epsilon).
 \tag{2.1}
\]

定义强乘权 \(b(p^\nu)=\alpha\) 若 \(p>X\)，否则 \(=\beta\)（\(\nu\ge1\)）；\(b_u\) 把 \(p<H^u\) 的局部值改为 0。对 \(0<u\le\epsilon\)，有
\[
 \mathcal N\sum_{\substack{t\ {\rm sf}\\P^-(t)\ge H^u}}
 |w(H-t)|\,b(t)B(t)
 \ll_{f,\alpha,\beta}(\epsilon+L^{-1})
       \epsilon^{-2\alpha}(\epsilon/u)^{2\beta}\,E_H(u),
 \tag{2.2}
\]
其中 \(E_H(u)=1\) 若 \(H^u\ge L^2\)，否则可取 \((\log L)^{O_{\alpha,\beta}(1)}\)。

核查 (2.2)：固定平方自由临界 \(d\)，写 \(t=d\ell,\ Y=\lfloor H/d\rfloor,\ g=(H,d),\ H'=H/g,\ d'=d/g\)。保留 \((d,\ell)=1\) 到提取 \(b_u(d)b_u(\ell)\) 之后。对 \(G_v(p^\nu)=|1-e^{iv\log p/L}|\)，N20 Fourier 展开给 \(G_v(H-d\ell)\le 2^{\omega(g)}G_v(H'-d'\ell)\)，即使缩放前后素因子重复也成立。用变量 \(x=Y+\ell\) 将 corrected Henriot New Thm. 5 用到 \(H'+d'Y-d'x,\ x-Y\)。两式本原、不成比例；参数 \(x_{\rm base}=Y\)、区间长度 \(Y\)（若末端为零取 \(Y-1\)）、\(\delta=1/8,\ \vartheta=1/2\)；\(Y\ge H^{.39}\) 最终成立且系数范数 \(O(H^2)\)。局部权有一致上限，增长类指数可取固定充分小的正数。这里的上界定理不要求无固定素除数；筛前因子只取 \(p>2\)。若 \(p\mid d'\)，仅第二槽有根；其余至多在 \(p\mid H'\) 合根。勘误 (0.1)–(0.2) 的精确赋值正项，分根时至多 \((G_v(p)+b_u(p))/p\)，合根时至多 \(G_v(p)b_u(p)/p\)，仍被前者界住，因为 \(b_u(p)\le1\)。筛前因子至多 \(O(S/L^2)\prod_{p\mid d}c_p\)，\(c_2=1,\ c_p=(p-1)/(p-2)\)（\(p>2\)）。\(p\mid H'\) 的修正已由 \(S(H)\) 吸收，额外单根只需按 \(p\mid d\) 记账。

Mertens 给
\[
 \sum_{p\le H} b_u(p)/p
 \le \alpha R+\beta\log(\epsilon/u)+O_{\alpha,\beta}(1).
\]
若 \(H^u<2\) 用全素数倒数和仍给这个上界；对 \(H^\epsilon\) 只需固定 \(\epsilon\) 下充分大的 \(H\)。第一槽的三段频率积分由 N20 给 \(O_f(1)\)，因此固定 \(d\) 的归一化项至多
\[
 \ll_f \frac{1}{d}\,b_u(d)2^{\omega(g)}\prod_{p\mid d}c_p
           \epsilon^{-\alpha}(\epsilon/u)^\beta .
\]
平方自由 \(d\) 上的余权由强乘 \(U(p^\nu)=b_u(p)2^{1_{p\mid H}}c_p\) 延拓。对每个二进 \(D<d\le 2D\) 用同一经典上界的一槽版本 \(Q(z)=z\)，得 \(\sum U(d)/d\ll L^{-1}\exp(\sum_{p\le2D}U(p)/p)\)（\(\log D\asymp L\)）。\(c_p-1\) 的额外倒数和有界；若 \(H^u\ge L^2\)，\(\sum_{p\mid H,\ p\ge L^2}1/p\ll1/L\)，否则 \(\sum_{p\mid H}1/p\ll1+\log\log L\)。这给第二个 \(\epsilon^{-\alpha}(\epsilon/u)^\beta\) 及 \(E_H(u)\)。至多 \(O(1+\epsilon L)\) 个二进区间，得 (2.2)。

在 \(\min u_p\ge\epsilon\) 用 \(u=\epsilon\)；否则把 \(\min u_p\) 分在 \([2^{-i-1}\epsilon,2^{-i}\epsilon)\)，令 \(u=2^{-i-1}\epsilon\)，在 (2.1) 中付出 \(2^{-i}\)。主级数比为 \(2^{2\beta-1}<1\)；\(H^u<L^2\) 的尾对固定 \(\epsilon\) 至多常数乘 \((\log L)^{O(1)}(\log L/L)^{1-2\beta}\)，在取 \(H\) 极限时消失。剩 \(\epsilon^{1-2\alpha}\)。这一步没有把 \(2^{\omega((H,d))}\) 当成固定常数，也未扩大 \(\beta=1/2\) 的端点。□

## 3. Fourier 矩：允许压低大因子标记

**引理 U。** 令 \(c=4/\pi\)。固定 \(\alpha>0,\ 1<s<\pi/2\) 时，
\[
 \limsup_H\sum_{j,h}\alpha^j s^h A_{j,h}
 \ll_{f,\alpha,s}\epsilon^{-c\alpha}.
 \tag{U}
\]
443 原用途是 \(\alpha>s\) 剪去大标记尾。新用途是 \(\alpha<1<s\)，即压低大因子多的项，保留小因子多的项。这需要分开低频两段素数和，不能直接搬用 443 的乘积重排不等式。

**证明。** 固定缩放频率 \(u,v\)，两槽用 \(G_v(p)=|1-e^{iv\log p/L}|\) 与 \(G_u(p)\) 乘第二槽的标记。强乘局部上界固定；可对平方自由 \(t\) 先提取标记，再在上界中舍去平方自由限制。对 \(m,H-m\) 用校正两槽 Henriot，正项合根修正至多
\[
 \exp\left(C_{\alpha,s}\sum_{p\mid H}G_v(p)G_u(p)/p\right).
\]
因为 \(\sum_{p\mid H}\log p/p\ll\log L\)，当任一频率绝对值 \(\le\sqrt L\) 时修正有界；全域为 \((\log L)^{O_{\alpha,s}(1)}\)。固定 \(\epsilon\) 后，第二槽相对均匀标记 \(s\) 的额外指数至多 \(2(\alpha-s)_+\sum_{X<p\le H}1/p=O_{\alpha,s}(1+R)\)。N20 的三段界和两变换的三次衰减给 \(|v|>\sqrt L\) 或 \(|u|>\sqrt L\) 的积分为 \(o_{f,\epsilon,\alpha,s}(1)\)：对第二槽三段所需负幂分别为 \(L^{(cs-2)/2}, L^{cs-2}, L^{2s-4}\)（中段及合根可乘对数幂）；第一槽用同式取 \(s=1\)。所以额外的固定 \(\epsilon\) 大常数没有进入最终低频预算。此步不能设 \(s=\pi/2\) 或交换两个极限。

剩余低频，记 \(P_Y(z)=\sum_{p\le Y}|1-e^{iz\log p/\log Y}|/p\)。小素数和恰为 \(P_X(\epsilon u)\)，且 \(|\epsilon u|\le\log X\)，可直接用 N20 的 \(c\log(1+\epsilon|u|)+O(1)\)，绝对余项不依 \(\epsilon\)。大素数和同时 \(\le c\log(1+|u|)+O(1)\) 和 \(\le c R+O(1)\)：后一条是 PNT 分部求和，主积分 \(\int_\epsilon^1|1-e^{iux}|dx/x\)；把周期函数减均值 \(c\)，其有界原函数使自变量大于 1 部分的余项 \(O(1)\)，自变量小于 1 用线性界。分部求和误差由 \(|u|/L\le 1\) 和端点误差的一致界控制。由此反射指数因子至多
\[
 C_{\alpha,s}(1+\epsilon|u|)^{cs}
         \min(1+|u|,\epsilon^{-1})^{c\alpha}.
\]
第一槽仍是 \(O_f(1)\) 的预算。反射轮廓的频率预算为
\(\left|\widehat F(u)\right|\ll\min(1,|u|^{-1},\epsilon^{-2}|u|^{-3})\)；负轴用固定紧支撑延拓。分 \(0\le |u|\le1,\ 1\le|u|\le\epsilon^{-1},\ |u|\ge\epsilon^{-1}\)。中段积分是 \(O_{\alpha,s}(\int_1^{1/\epsilon} u^{c\alpha-1}\,du)\)；外段是 \(O_{\alpha,s}(\epsilon^{-2+cs-c\alpha}\int_{1/\epsilon}^\infty u^{cs-3}\,du)\)。两者都是 \(O_{\alpha,s}(\epsilon^{-c\alpha})\)（\(\alpha>0,\ cs<2\)）。□

## 4. 拼接：整条 \(j\le R/10\)，不限 \(h\)

- 若 \(j\le R/10,\ h\le 41R/50\)，取 (L) 的 \(\alpha=1/20,\ \beta=49/100\)。权重下界的方向取决于两数均小于 1；除权后节省指数
  \[
   9/10 + \tfrac1{10}\log(1/20) + \tfrac{41}{50}\log(49/100)
   >3/200.
  \]
- 若 \(j\le R/10,\ h\ge 41R/50\)，取 (U) 的 \(\alpha=1/12,\ s=39/25<\pi/2\)。现在只有大因子标记小于 1；除权后节省指数
  \[
   \tfrac{41}{50}\log(39/25)-\tfrac1{10}\log12-\tfrac1{3\pi}>1/100.
  \]

两条取并，无需对 \(k\) 的隐常数求和。这比只控制“小 \(j\)、大 \(h\)”更强，且不是对 443 的高层常数重新优化。此后可以在剩余中间偶层直接加上 \(j>R/10\)。

还可用两族不等式线性分离 \((x,y)=(j/R,h/R)\) 的其他区域：若 \(1-2\alpha+x\log\alpha+y\log\beta>0\) 或 \(x\log\alpha+y\log s-c\alpha>0\)，该点有开邻域取得一致节省；任意严格覆盖的紧集可取有限子覆盖。不能逐点取最优后直接对零余量边界或随 \(\epsilon\) 变化的无界参数取极限。

## 5. 一个严格的矩障碍，以及它为何不是算术反例

令 \(R\) 取充分大的偶整数、\(\epsilon=e^{-R}\)，造一张非负质量表，把 1 全放在 \((j,h)=(R,0)\)，其余为 0。这一点在原 443 中间区，也在本轮剩余区。对它，两族矩左侧都是 \(\alpha^R\)。对所有 \(\alpha>0\)，
\[
 \sup_{\alpha>0}(\log\alpha-c\alpha)=-1-\log c<0,\qquad
 \sup_{\alpha>0}(\log\alpha+1-2\alpha)=-\log2<0 .
\]
故此表甚至以常数 1 通过 (U) 与 (L) 的所有参数（也通过旧的均匀特例，固定层最终均无质量）；但在中间区的质量恒为 1。因此调标记或拼接两个非负矩的任意 Markov 尾界，单凭这些矩，不可能证明全域趋零。此结论是关于这些输入的信息量，不限制真正双线性估计或其他矩。

此方向与三次轮廓的点态几何并不矛盾。令 \(K=R-2\)（偶数），取 \(K\) 个记号坐标 \(2\epsilon\)，另取两个 \(Q_0=1/2-K\epsilon\)。总和 1，全部 \(>\epsilon\)，最大坐标 \(<1/2+\epsilon\)。在足够大的 \(R\) 时，零个大坐标的子集处于 \(F=1\) 区，两个大坐标处于 \(F=0\) 区；恰有一个时，选 \(i<K/2\) 个小坐标得 \(F=1\)，选 \(i\ge K/2\) 得 \(F=0\)。于是交错差分
\[
 D_F=-2\sum_{i<K/2}(-1)^i{K\choose i}
     =-2(-1)^{K/2-1}{K-1\choose K/2-1},\qquad
 |D_F|={K\choose K/2}.
\]
所有子和对两个切点有正余量（至少 \(\epsilon/2\)），故允许足够小的异质扰动，乃至把总和略向 1 以下移动；不需要恰好重复坐标。这里的“小坐标”相对两个大坐标而言，按 443 的记号它们仍算在 \(j\) 内。论证否定了仅靠偶配对和点态光滑性就能在整个区一致断言 \(D_F=o(1)\) 的企图。**它不提供实际整数的 e.g. 正比例出现率，更不给 \(m=H-t\) 的 N27 加权下界。** 所以真实绝对质量目标仍 OPEN；不是 N135 的 PD 度量反例，也不是造出了一行满足所有算术约束的伪 Möbius。

## 6. 保留符号：单边平方根壳层与两个明确的核

对 \(t\ge H/L^{20}\) 的平方自由偶层 \(t>1\)，所有互补对中较大的 \(q>\sqrt t\) 都在 \(F=0\) 区（固定 \(\epsilon\)，大 \(H\)，\(\log\sqrt t/L>b_0\)）。平方自由排除中点平方。偶层上 \(\mu(d)=\mu(q)\)，且较小除数的 Möbius 和为零，因此有**精确等式**
\[
 D_HF(t)=\sum_{\substack{dq=t,\ d<q\\ H^{a_0}<d<\sqrt H}}
        \mu(d)\,[F(\log d/L)-1].
 \tag{6.1}
\]
不把真实移动上界 \(\sqrt t\) 替换成 \(\sqrt H\)；式中 \(d<q\) 保留了它。\((F-1)\) 在上半段可等于 \(-1\)，不可以把支撑限到三次插值区。式 (6.1) 的短端点误差已经在 §2 有无权界。

定义 \(\mathcal J(d,q)\) 为以下无符号指标：\((d,q)=1\)，\(H/L^{20}\le dq<H-1\)，\(d<q\)，\((j(dq),h(dq))\) 落在原中间不等式且 \(j>R/10\)，其中这里不写偶性条件。（非平方自由项由下面的权自动为零。）对平方自由互素的 \(d,q\)，等式
\[
 \mu(d)1_{\omega(dq)\ {\rm even}}
 =\tfrac12\big(\mu(d)\mu^2(q)+\mu^2(d)\mu(q)\big)
\]
成立，右式在任一非平方自由时自动归零。于是归一化后的**有符号**残留为（原中间区被 §4 剪掉的代价另计）
\[
 \frac{\mathcal N}{2}
 \sum_{H^{1/2-\epsilon}<d<\sqrt H}
  [F(\log d/L)-1]\!
  \sum_q\mathcal J(d,q)\,w(H-dq)
       \big(\mu(d)\mu^2(q)+\mu^2(d)\mu(q)\big).
 \tag{6.2}
\]
两侧都近平方根的尺度被显式保留；\(q\le H/d\)，在保留的短端点之外 \(q\ge H/(L^{20}d)\)。在加性关系里保留了真实 \(\mu\) 和 N27。证明 (6.2) 的双极限为零可以替代把偶层从 **有符号** Balanced 接口中剔除，但只能以 Dirichlet GRH 等原 Balanced 输入联用，也不处理奇层。要证明用户原问的 **绝对** 目标，同一等式须对乘上任意 \(|\xi_{H,\epsilon}(dq)|\le1\) 的和保持统一：取 \(\xi=\operatorname{sgn}(w(H-t)D_HF(t))\) 即见。固定 \(\xi=1\) 的消去不能用作绝对估计。

**明确失败位置。** Balanced (2) 给固定 \(b<1/2\) 时 \(\sum_{d\le H^b}|\sum_{d\mid H-m}w(m)|\ll H^{1/2+b+o(1)}+H^{(1+\gamma)/2+o(1)}\)。它不仅缺少 (6.2) 的平方自由/奇偶计数等共因子权，也不能控制一直贴到 \(H^{1/2}\) 的模数。将 \(b=1/2\) 代入使 \(H\) 幂次节省消失，不能承受 \(L^2/H\) 归一化。不能调小 \(\epsilon\) 后借固定 \(b\) 统一替代。N137/N138 的邻点平均与 N135 的弱概率极限同样没有给同一个 \(H\) 处所需的有符号二元界。

**下一步优先项（OPEN）。** 在 (6.2) 先拆出任一 \(\omega\) 计数限制的生成权，在 dyadic \(d,q\sim H^{1/2+O(\epsilon)}\) 尝试对两项的**和**做色散，而非分别逐 \(d\) 取绝对值；即先检验无计数限制的两个核是否有共同主项或抵消主项，再恢复联合分层。可用 \(\omega_{>X}\)、\(\omega_{\le X}\) 的二维系数抽取，但复参数一致性和累加损失必须额外证明。若该界失败，下一张有意义的反例应匹配实际临界壳层联合质量或可靠的局部算术统计，而非仅匹配这两族矩。未经验证的 \(o(SH/L^2)\) 不是本轮结果。

## 7. 实际来源与查重

### 相关研究资料

- 完整读入 sextic_443.md、sextic_growing_layers.md、N140_fixed_even_layer_boundary.md、sextic_balanced.md、N20 正文及 N20 独立复核。
- 实际解包并核对清单：443 checkpoint、20261214 full、full independent audit、balanced independent audit。阅读 Balanced 独立报告和七稿独立报告全文，后者 §7 专审 Growing-layers，明确不依赖 N140 的固定层界。另查看 N140 handoff 的目录，只有原稿、检查、日志与校验清单。未找到 N140 或 443 的独立整稿审计；特别是旧包中的 443 检查不是解析验收。对本轮需要的两槽接口、端点与频率重做核查。
- 对照 N135 的 PD 壳层与度量障碍以及 N137/N138 的条件化有符号回返及方差接口，并检索历史 N 系列与审计，未见它们控制同一个 \(H\) 的这条壳层，也未见以 (L)+(U) 剪 \(j\le R/10\) 的记录。未穷尽所有档案，不声明首创。N140 的增量是固定层；Growing-layers 是同一标记 \(r^k\) 的小总层数；443 是大正标记剪高层。此稿用互补配对后的边界标记与压低大素因子的 Fourier 标记一起控制一个原中间区子域。

### 近 60 天公开来源（2026-10-14 至 12-13 UTC）

本轮实际在 arXiv、Hexagon、GitHub、Goldbach.tech 联网查询（关键词包括 polynomial Goldbach exceptional set、additive energy、reflected Möbius divisor sum、fixed-target parity、sextic、square-root shell），分别核对以下原始摘要、定理接口或项目页面。以下未用于本证明的材料均未重做完整证明或 Lean 核验。

- **arXiv**：[Li–Liu 2610.26756v1](https://arxiv.org/abs/2610.26756) 的四阶矩及零点半平面下例外集；[Althöfer–Chen–Perelli–Pintz 2611.09386v1](https://arxiv.org/abs/2611.09386) 针对多项式下标的例外集，对六次给 \(N^{6/7+o(1)}\)；[Akeno 2606.29559v2](https://arxiv.org/abs/2606.29559)（12-06 更新）是几乎所有偶数的分布水平 \(1/6\)。这些量词不提供固定 \(2n^6\) 的加权壳层界。
- **Hexagon**：[Aquila 2611.01098v1](https://hexagonmath.org/2611.01098v1) 是截断 Möbius 除数和的绝对分数矩，素数源版本与这里双槽、近半壳层条件不同；[2612.00985v1](https://hexagonmath.org/2612.00985v1) 的素数补数有符号结果有零点半平面及行列式输入，§9.2 的 Goldbach 阈值是另一接口；[2611.01316v2](https://hexagonmath.org/2611.01316v2) 涉及例外集与加性能量；[2611.01251v1](https://hexagonmath.org/2611.01251v1) 的平方根以下无素数模型适用范围不同；[Droll 2611.01394v1](https://hexagonmath.org/2611.01394v1) 报告例外集指数 \(29/225+\delta\)，仍需额外机制把例外排除在所有六次幂之外，而且并不估计 (6.2)。
- **GitHub 与 Goldbach.tech**：查了 [主仓库 Roadmap](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/research/ROADMAP.md)、[命题登记](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/main/research/gaps.json)、[近期 PR](https://github.com/CGandGameEngineLearner/goldbach-proofs/pulls) 及 [研究台与反射 Chowla 状态](https://www.goldbach.tech/)。全整数反射取消与固定二元加权壳层量词不同。[Droll 源仓库](https://github.com/2batsloverandomartifactromps-dotcom/goldbach-frontier) 另列核验证书；[Karalis–Cleveland 因子数问题的平台记录](https://github.com/CGandGameEngineLearner/goldbach-proofs/issues/9202) 指向真素数补数和不同计数量词，未把平台讨论当定理。另查 [AndrewHoSMU/Goldbach](https://github.com/AndrewHoSMU/Goldbach)，其项目自列未闭假设。没有在已读来源中找到直接关闭此中间区的已核定理；索引与项目检索不构成穷尽性保证。
- **实际用到的经典来源**：[Henriot 原文 §2、Thm. 5/6](https://arxiv.org/pdf/1102.1643) 与 [2014 勘误 (0.1)–(0.2)、New Thm. 5，pp. 375–377](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nair-tenenbaum-uniform-with-respect-to-the-discriminant-erratum.pdf)，加 N20 §§4–5。本轮核对了上界阈值、区分上/下界、有界强乘权、以及正赋值密度。采用经典 PNT/Mertens 与除数二阶矩，不使用新预印本的结论作输入。

## 8. 可复现性

运行 `python3 check_443_middle.py`（仅标准库）；随附 `check_443_middle.log`。Machin 反正切交错级数与对数 atanh 级数余项在有理数域逐步检查两个严格指数。另有 160 个无中点平局的精确有理因子表核对 (6.1)，以及 6 个有理因子表核对中心二项式障碍。脚本不测试素数分布或证明筛上界，不把有限测试当成解析验收。正文、程序和日志可用附带 SHA-256 清单核对。

本轮重验了 full、443 checkpoint、full independent audit、Balanced audit 和 N140 handoff 内清单（分别 37、7、12、4、3 项），并逐字节比对重复的 N20、Growing-layers、N140 正文。用于继续审计的冻结 ZIP SHA-256：

| ZIP | SHA-256 |
|---|---|
| sextic_20261214_full.zip | `6f81ad3ac940b11bae79769d2b46f5559547900db5d69af039f5f9a60a122ba2` |
| sextic_443_checkpoint.zip | `a8de3f0caabde1229932d07f05f43d4873f26ac6610c54619571b6db9e933034` |
| sextic_1214_full_independent_audit.zip | `e8192d23477fdd94dc2b6a8f4277365196736ddda26cb4f02e5e9952bb95cc21` |
| sextic_balanced_independent_audit.zip | `77857700cac161773e7db4ff12e5f2c828ff28ae5685c56b81c63be95a232728` |

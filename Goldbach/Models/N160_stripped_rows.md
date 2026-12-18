# N160 · 剥去 Taylor 标记后的负权补偿与边界模型

2026-12-15，SG-ROW-0160-A / SG-MODEL-0160-B。PAPER-SELF。真实下界以 N159_omega27_escaping_mass 的 (A) 为外部条件。模型部分不假设真实联合分布。N116 OPEN，未独立复审，未 Lean。

## 1. 结论

沿用 N159_omega27_escaping_mass 的 26 个带、乘积集合 $\mathcal A$、$L=\log H$、$S=S(H)$、$I=(H/4,H/2]$，$\kappa=(\log2)^{26}/4$。记
$$\mathcal L_H(B)=\frac{L^2}{SH}\sum_{a\in\mathcal A}\sum_{\substack{p\in I\ {\rm prime}\\p\equiv H\bmod a}} B(a,p,m),\qquad m=(H-p)/a.$$
暂按标记计重。固定 $0<\epsilon<1/20$，取 N156 的单调三次 F，$D(m)=\sum_{d\mid m}\mu(d)F(\log d/L)$。

1. 只用经典 BV、Möbius 前缀及修正 Henriot 输入，有 $\mathcal L_H(D)=o(1)$，甚至可在每个 a 的内和外加绝对值。
2. 若 N159 (A) 成立，则
$$\mathcal L_H(1_{m\ {\rm composite}}D)=-\kappa+o(1).$$
存在固定 $\eta>0$ 与 $K=\lfloor1/\eta\rfloor$，使得对所有充分大偶数 H，至少有
$$\frac{\kappa}{2^{K+1}}\frac{SH}{L^2}$$
个**不同**素数 $p\in I$ 满足 $H-p=am$，其中 $a\in\mathcal A$，m 平方自由，$3\le\omega(m)\le K$，所有素因子在 $(H^\eta,H^{1/2+\epsilon}]$，且 $D(m)<0$。该常数非有效数值证书。尤其适用于 $H=2n^6$。
3. N158 的模型可在移动边界修改，同时匹配上述标记素数余项的极限和剥标记后的零行，保留所有固定紧源的原极限测试及 N159_parity_transfer 的固定光滑片极限，仍有 $M_H(P,P)=0$。

2026-12-15 重新读取 [Taylor 源码](https://github.com/batchatco/omega27-lean/blob/main/lean/ConcreteOmega27Theorem.lean)，blob eb628e64dfb62325dd70b2cc280a5b4d103cab55。omega27_theta_approx 要求 $1/2\le\theta<1$ 与 Omega27ClassicalInputs θ。未编译或重证，沿用 N159 的明确条件。[论文 v1](https://hexagonmath.org/2612.00982v1)。

## 2. 先剥标记再作除数和

F 是硬截断 $d\le H^s$ 的概率混合，$s\in[1/2-\epsilon,1/2-\epsilon/2]$。固定 s，展开后进程模数是 ad，允许 $(a,d)>1$。由于 $a\le\exp(52(\log(H/4))^{.002})$，模数至多 $H^{1/2-\epsilon/3}$。若 $(ad,H)>1$，则进程内的素数只能整除 H，其总贡献按 $O(L)\max_{p\mid H}\tau(H-p)^2=H^{o(1)}$ 计。

对单位进程以 $\operatorname{Li}(H/2)-\operatorname{Li}(H/4)$ 除以 $\varphi(ad)$ 为主项。设 E(q) 为区间素数计数最大单位类误差。模数重数至多 $\tau(q)$。经典 BV 给 $\sum E(q)\ll_A H/L^A$，平凡界 $E(q)\ll HL/q$ 给 $\sum\tau(q)^2 E(q)\ll HL^5$。故按 Cauchy 总误差任意对数幂节省，允许逐 a 取绝对值。

主项对每 a 的系数为
$$\frac1{\varphi(a)}\sum_{d\le H^s,(d,H)=1}\frac{\mu(d)}{\varphi(d)}
 \prod_{\ell\mid(a,d)}(1-1/\ell).$$
去掉乘积的括号内误差至多 $O(L\sum_{\ell\mid a}1/\ell)$，由硬带下端小于任意负对数幂。剩余部分由随包 sextic_double_composite §2 的删素 Möbius 前缀给任意对数幂节省。$\sum_{a\in\mathcal A}1/\varphi(a)=O(1)$ 由 Mertens 与带互斥得到。这证明第一项，亦允许任意模长不超过 1 的标记权。

## 3. 小因子尾与真实补偿

m 为素数时 $m\ge H^{1-o(1)}$ 且 $D(m)=1$。由 (A) 即得有符号等式。转为非负计数须防止少数 m 承担全部负权。

固定 a，$Y=\lfloor H/a\rfloor$，对 $Y<u\le2Y$ 用两线性式 $H+aY-au,u-Y$，第二槽为 m。第一槽以 $P^->Y^{1/4}$ 上界原素数条件，删去可能零端点。应用 N20 §§3–5、N156 §3 的修正 Henriot 上界。两式本原且非比例，系数范数 $O(H^2)$、$Y\ge H^{.9}$，故系数与长度参数可固定。除 $\ell\mid aH$ 外有两根，$\ell\mid H$ 时根合并，$\ell\mid a$ 时仅 m 槽一根。额外筛积 $\prod_{\ell\mid a}(1+O(1/\ell))=O(1)$ 一致。第一槽局部权至多 1，正赋值倒数和 $O(1)$，第二槽 Fourier 权 $|1-e^{i\xi x_\ell}|$ 及 N20 小素数放大后均至多 2，公共根乘积不超过两权之和。因此固定 a 的未归一化小因子绝对和
$$\ll_F \frac{SH}{a L^2}(\eta^{2-4/\pi}+o_H(1))$$
对 a 一致。这里 $x_\ell=\log\ell/L$，素数和可放大到 H，$\log Y\asymp L$。具体在 $|\xi|\le L$ 对 $\ell\le H^\eta$ 乘 $\max(1,1/(\eta(1+|\xi|)))$，指数额外成本 $O(1)$，标记事件取回 $\min(1,\eta(1+|\xi|))$。用 N20 的 $e^{A_H(\xi)}\ll(1+|\xi|)^{4/\pi}$ 与三次 Fourier 衰减积分，高频按 N20 原尾界。对 a 求和成本有界。

选 η 固定且足够小，使归一化小因子损失最终小于 $\kappa/4$。剩下非平方自由点按每 a 至多 $\sum_{r>H^\eta} H/(ar^2)$ 个估计，乘 $\tau(m)\le H^{o(1)}$ 可略。半素数权非负，因为较大因子至少 $\sqrt m>H^{1/2-\epsilon/2}$，故 $D=1-F(x_{\rm small})$。任一复合 m 若有素因子大于 $H^{1/2+\epsilon}$，其余乘积小于 $H^{1/2-\epsilon}$，包含大因子的除数项全零，余下总和也为零。因此所列负权部分绝对质量最终至少 $\kappa/2$。单项至多 $2^K$。每个剩余 m 的素因子均高于全部 26 个标记带，故由 $H-p$ 唯一恢复 a，计数没有重复。这里只对 m 保证宏观粗糙性，未保证其因子数为奇数。

## 4. 对 N158 的移动边界修改

取 N158 的 d、$h=(-1)^{k-1}$。在总和为 1 的坐标上，把每个 Taylor 带映为 $J_i=(\ell^{a_i}/L,2\ell^{a_i}/L]$，$\ell=\log(H/4)$。令 E 为每带至少有一坐标的事件。取 $h_H=h1_{E^c}$，定义
$$M_H=(1-h_H(x)h_H(y))d\otimes d.$$
非负、对称、$M_H(P,P)=0$。对固定紧支撑源和固定粗糙目标，最终与 N158 相同。对任意固定 $X,Y\in L^1(d)$，由逐点 $1_E\to0$ 与控制收敛，$M_H(X,Y)\to M(X,Y)$。因此保留 N156 的固定 F 有符号极限与 N159_parity_transfer 的固定光滑片极限。仅声称先 H 后粗糙截断的极限，不声称全部移动筛界。

为模拟 $I$，额外给素数源独立位置变量，均匀分布在 (0,1)，取区间 $(1/4,1/2]$，产生 1/4。对每带选一个有序标记，允许按选择计重，余坐标总和 $T=1-\sum z_i$。凡有选择，源 P 的配对密度相对于 d 恒为 1。标记组合数 $(m+26)!/m!$ 消去单纯形阶乘中对应部分；剩余 m 个坐标重标度到 1 后，雅可比与分母给 $1/T$。故剥标记后的测试 B 的配对积分为
$$\frac14\int_{\prod J_i}\prod_i\frac{dz_i}{z_i}\ \frac1T
 \int B(Tx)\,d(dx).$$
对素数余项内积分为 1，外积趋于 $(\log2)^{26}/4$。对剥后除数测试 $A_{F(T\cdot)}$ 内积分为 $-T F'(0)=0$，由 N158 卷积公式，含素数原子。绝对可积性沿用 N157 §4，T 一致接近 1。故复合行贡献趋于 $-\kappa$。此模型同时再现两项首阶数值。被修改的是整个可标记区域，孤立地只加正原子不会自动给出所需负补偿。

## 5. 结论边界

新约束迫使逃逸扇区内部还有复合余项。该约束本身仍允许零素数对。模型没有模拟全部同余、每一个实际标记或统一的移动截断。脚本只核有限代数，未重放外部解析定理。下一审计重点是 BV 模数重数、Henriot 对 a 的一致性及剥标记后的阶乘和尺度。

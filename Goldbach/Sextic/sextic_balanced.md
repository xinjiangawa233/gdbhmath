# 六次幂反射端的最大素因子归约

2026-12-14 · 工作稿 PAPER-SELF。前轮固定幂结果按暂时可用处理，此稿另给直接推导，不依赖该轮结论。只针对真实 Möbius，假定 Dirichlet GRH。N116、逐点 Goldbach 仍开放。没有修改 N27 或 P1。无独立复审、无 Lean。

## 明天从这里接续

先看式 (4)。对任意固定小 ε，可把含大素因子的反射复合数整体剔除，再把半素数的代价压到随 ε 趋零。剩余反射端至少三个素因子。下一步先检查恰好三个素因子时的权重和它与其他层的抵消，不能直接把它当作负贡献。旧稿按工作假设保留，无须先组织新复审。

## 1　结论

令 $H=2n^6,L=\log H,S=S(H)\gg1$ 为二元 Goldbach 奇异级数。沿用 N27 的 $f$，$D_F(m)=\sum_{d\mid m}\mu(d)F(\log d/L)$，$w(m)=\mu(m)D_f(m)$，$C_H=L\sum_{1<m<H} w(m)\Lambda(H-m)/(SH)$。置 $t=H-m$，以下和均限于 $1<m<H$。记 $\mathcal N=L^2/(SH)$，$\alpha=2-4/\pi$。

固定 $0<\epsilon<1/20$，$a=1/2-\epsilon,b=1/2-\epsilon/2$。辅助函数 $F$ 在 $[0,a]$ 恒为 1，在 $[b,\infty)$ 为零，中间取 $1-3x^2+2x^3$，$x=(u-a)/(b-a)$。它只用于 t 端。令 $\mathcal B$ 表示
$$
 t\text{ 平方自由},\qquad \omega(t)\ge3,\qquad P^+(t)\le H^{1/2+\epsilon}.
$$
则有
$$
 \limsup_H\left|C_H+\mathcal N\sum_{\mathcal B} w(m)D_F(t)\right|
 \ll_f \epsilon. \tag{1}
$$
对任意固定 $0<\eta<1/4$，再要求 $P^-(m),P^-(t)>H^\eta$，右端追加 $O_{f,\epsilon}(\eta^\alpha)$。先固定 ε 再取 η，两个指数不能随意同步趋零。

## 2　反射余类可求和至半水平以下

对任意固定 $b<1/2$，
$$
 \sum_{d\le H^b}\left|\sum_{d\mid H-m} w(m)\right|
 \ll H^{1/2+b+o(1)}+H^{(1+\gamma)/2+o(1)},\qquad \gamma=.4999 . \tag{2}
$$
证明只需平方自由 d 时的版本，但以下也涵盖一般 d。写 $g=(d,H),r=d/g$。若 g 非平方自由则无贡献。令 $m=gk$，$k\equiv H/g\bmod r$ 为单位类。按模 r 特征展开。非主特征的每个前缀和
$\sum_{k<H/g}w(gk)\chi(k)\ll (H/g)^{1/2}H^{o(1)}$，
直接用 inputs/03 稿 §2.2 第一类 (9) 的非主情形与 Perron。具体地，固定 $\sigma=1/2+\delta$，用该稿的删因子 L 比值和绝对收敛修正 Euler 积，竖线增长为 $(H(3+|t|))^{o(1)}$。半整数端点、初线 2、高 $H^{10}$，移至该竖线，截断与水平误差由系数除数界吸收，再令 δ 任意小。小端点可直接估计。特征展开系数模之和不超过 1。

主特征单独用除数展开。将样条除数写成 $a_0a_1$，$a_0\mid g,a_1\mid k$，因 $(k,g)=1$。写 $k=a_1j$，只需平方自由 $a_1\le H^\gamma$ 且 $(a_1,gr)=1$。内和是删去 $gra_1$ 素因子的 Möbius 前缀，GRH 下模至多 $(H/(ga_1))^{1/2}H^{o(1)}$。故主项含特征系数后至多
$H^{(1+\gamma)/2+o(1)}/(\sqrt g\varphi(r))$。对 $g\mid H$ 求和损失 $H^{o(1)}$，且 $\sum_{r\le H}1/\varphi(r)\ll\log H$，得 (2)。$m=1$ 的端点每 d 至多常数。

## 3　双侧小因子尾和大素因子删除

由 (2) 及 $|F|\le1$，$\mathcal N\sum w(m)D_F(t)=o(1)$。若 $P^+(t)>H^{1/2+\epsilon}$，记该素数为 p，则 $t=pk$ 有 $k<H^a$。含 p 的除数全部超出支撑，其他除数的权重全为 1，故
$$ D_F(t)=\sum_{d\mid k}\mu(d)=1_{k=1}. \tag{3} $$
因此这一整部分恰保留大素数。以 $\mathcal N$ 归一化的大素数和等于 $C_H+o(1)$，如上轮 §5：小于 $H/L^{10}$ 的端点用 Cauchy 与除数平方和，真素数幂用约数界，大素数用 $\log t/L=1+O(\log L/L)$ 和 N20 的绝对质量界。

双侧同时用 N20 的 Fourier 乘积和 Henriot 勘误 New Theorem 5。两槽局部值 $u,v\in[0,2]$，即使素数整除 H，仍有 $uv\le u+v$。因此局部乘积除筛因子 $O(S/L^2)$ 外，至多为两个单槽指数上界之积。两个轮廓均可作紧支撑 $C^1$ 延拓，二阶导数有界变差，Fourier 衰减为三次。N20 §§4–5 的三段频率积分可分别做；任一槽标记小素因子后局部值仍不超过 2。因此
$$
 \limsup_H\mathcal N\sum_{\min(P^-(m),P^-(t))\le H^\eta}|D_f(m)D_F(t)|
 \ll_{f,\epsilon}\eta^\alpha .
$$
这一步的常数可随 ε 恶化。t 非平方自由而无小因子时，某 $p>H^\eta$ 满足 $p^2\mid t$，共有 $O(H^{1-\eta})$ 项，用约数界即可。再令 η 降至零，全部非平方自由 t 贡献为 $o(1)$。小素数 t 也由端点界删除。$t=1$ 单独忽略。

## 4　半素数边界，常数独立于 ε

若 $t=pq$，$p<q\le H^{1/2+\epsilon}$，先删去 $t<H/L^{10}$，因 $|D_F(pq)|\le4$，成本 $o(1)$。于是 $H^{1/2-\epsilon}/L^{10}\le p\le\sqrt H$，两因子均大于 $H^{1/3}$。若 $p\mid H$，按 $H/p$ 个倍数和约数界处理，总归一化成本 $o(1)$。

固定其余 p，令 $Y=\lfloor H/p\rfloor$。有一致估计
$$
 \sum_{p<q\le Y,\ q\ {\rm prime},\ H-pq>1}|D_f(H-pq)|
 \ll_f \frac{SH}{pL^2}.
$$
核查方式如下。对 $Y<u\le 2Y$ 取两槽 $H+pY-pu,u-Y$，对应 $q=u-Y$。两式本原、不可约、非比例，因 $p\nmid H$ 第一槽一直正。若需删除端点直接用非负性。乘积系数范数 $O(H^2)$，$Y\gg H^{1/2}$，Henriot 的长度参数取 $1/2$、系数参数取 $1/8$ 足够，增长类的辅助指数取足够小。第二槽用 $1_{P^->Y^{1/4}}$ 上界所考察素数的指标。第一槽为 N20 的 Fourier 非负乘积。对 $r\nmid pH$ 有两个不同根，对 $r\mid H$ 有一个公共根，对 $r=p$ 仅第二槽有根。故根数筛积 $\ll S/(\log Y)^2$，多出的 p 局部损失有界；正赋值和仍至多两槽局部值之和除以 r。第二槽指数和 $\sum_{Y^{1/4}<r\le Y}1/r=O(1)$，第一槽非负素数和放大到 H，按 N20 三段积分，总成本 $O_f(1)$。这里 $\log Y\asymp L$。这给出上式，常数独立于 ε。对 p 求和由 Mertens 只花
$\log((1/2)/(1/2-\epsilon))+o(1)\ll\epsilon+o(1)$。故 (1) 成立。

## 5　留下的三因子项

令 $\mathcal B_\eta=\mathcal B\cap\{P^-(m),P^-(t)>H^\eta\}$。综合得到
$$
 C_H=-\mathcal N\sum_{\mathcal B_\eta} w(m)D_F(t)
 +O_f(\epsilon)+O_{f,\epsilon}(\eta^\alpha)+o_{f,\epsilon,\eta}(1). \tag{4}
$$
若 $t=pqr$ 是三个不同素数的乘积，$t\ge H/L^{10}$ 且最大因子 $\le H^{1/2-2\epsilon}$，则各单因子权为 1，双因子指数至少 $1/2+2\epsilon-10\log L/L>b$，所以 $D_F(t)=-2$。这部分在 (4) 右侧取正系数 2，仍乘有符号 w。其他三因子边界、四因子及以上都未证明可忽略。一般地，若 $t\ge H/L^{10}$ 平方自由、因子数为偶数且无除数指数落在 $[1/2-2\epsilon,1/2+2\epsilon]$，互补除数一小一大、Möbius 值相同，故 $D_F(t)=0$。此点态事实不能直接对 ε 取极限，尤其不能忽略因子个数随 η 变化造成的损失。

### 依赖说明

本轮直接调用 03 的非主特征 Dirichlet 级数估计及 N20 所用 Henriot 勘误上界，未重审外部原证明。§4 改变线性式和系数参数，是后续最应核对的部分。N27 未改。前轮工作稿随附仅供恢复。有限程序检查除数权和互补恒等式，不能验证解析估计。

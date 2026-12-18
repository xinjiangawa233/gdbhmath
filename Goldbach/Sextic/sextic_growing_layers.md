# N140 的增长层数版本：把偶层误差缩到对数阶中间区

2026-12-14 · PAPER-SELF。这里的绝对界使用 Henriot 勘误上界与 N20 的 Fourier 输入，无须 GRH。把它用于 balanced 的有符号结论时仍用 Dirichlet GRH。此稿是在读到 N140 后的增量，未验证全部偶层相加趋零。无 Lean。

## 1　结论

使用 N140 的 $H,L,S,m+t=H,w(m),F_\epsilon$，$\mathcal N=L^2/(SH)$，$0<\epsilon<1/20$，$R=\log(1/\epsilon)$。固定真实的 N27 不变。只对 $1<m<H$、平方自由 $t>1$ 定义
$$
 A_k(\epsilon,H)=\mathcal N\sum_{\omega(t)=k}|w(m)D_{F_\epsilon}(t)| .
$$
按 H 先趋于无穷、ε 再趋零的顺序，有
$$
 \limsup_H \sum_{2\mid k,\ 2\le k\le R/3} A_k\ll_f \epsilon^{(2-\log 6)/3}, \tag{1}
$$
$$
 \limsup_H \sum_{k\ge 5R} A_k\ll_f \epsilon^{5\log(3/2)-6/\pi}. \tag{2}
$$
两指数均为正。故原三次过渡 F 的偶层只剩 $R/3<k<5R$ 可能贡献非消失质量。更一般地可用任意 $a>0$ 满足 $a<1$ 且 $1-a+a\log(a/2)>0$ 取代 1/3，指数相应改成该表达式。最大端点约为 0.373。若只改变辅助 F 的过渡为固定光滑过渡的缩放，(2) 的 5 可换成任意 $b>4e/\pi$，并不改变 N27。以下不依赖 N140 的 k 相关隐常数。

## 2　同时标记临界除数与因子个数

写 $u_p=\log p/L$，$J=[1/2-2\epsilon,1/2+2\epsilon]$，
$B(t)=\#\{d\mid t:\log d/L\in J\}$。对固定 $0<r<1/2$，$0<u\le 1/20$，有
$$
 \mathcal N\sum_{P^-(t)\ge H^u} |w(m)|r^{\omega(t)}B(t)
 \ll_{r,f} (\epsilon+1/L)u^{-2r}\,E_H(u), \tag{3}
$$
这里及本节限 t 平方自由。$H^u\ge L^2$ 时 $E_H(u)=1$，其余时可取 $(\log L)^{O_r(1)}$。常数独立于 u、ε、H。

固定一个临界 d，写 $t=dj,Y=\lfloor H/d\rfloor\ge H^{.39}$（充分大 H），$g=(H,d)$。只需 d 平方自由，$P^-(d)\ge H^u$。写 $H'=H/g,d'=d/g$，$m=g(H'-d'j)$。对 N20 Fourier 槽
$F_v(m)=\prod_{p\mid m}|1-p^{iv/L}|$ 有 $F_v(m)\le2^{\omega(g)} F_v(H'-d'j)$。另一槽可用 $r^{\omega(j)}1_{P^-(j)\ge H^u}$，因为 t 平方自由推出 $(d,j)=1$，提取 $r^{\omega(d)}$ 后才舍去互素条件。对 $j=x-Y$ 使用两本原线性式 $H'+d'Y-d'x,x-Y$；若末端为零则缩短至 $Y-1$，正项上界允许补齐其他端点。系数范数 $O(H^2)$，取固定参数 $1/8$ 和区间参数 $1/2$。如 balanced §4，筛积为
$$
 \ll S L^{-2}\prod_{p\mid d,p>2}(p-1)/(p-2)
$$
因为 $p\mid d'$ 时第一槽无根，合根只在 $p\mid H'$。正赋值局部项至多两槽值之和除以 p。第二槽指数积 $\ll_r u^{-r}$（若 $H^u<2$ 用全积也够），第一槽 Fourier 积分 $O_f(1)$。故 (3) 左侧至多
$$
 \ll_{r,f} u^{-r}
 \sum_{\log d/L\in J} \frac{G(d)}d,\qquad
 G(p^a)=r\,1_{p\ge H^u}2^{1_{p\mid H}}c(p),\quad
 c(2)=1,\quad c(p)=\frac{p-1}{p-2}\ (p>2),
$$
G 强乘，已经放宽 d 的平方自由限制。

对每个二进区间 $D<d\le2D$，一槽 Henriot（多项式 x）给
$\sum G(d)/d\ll_r L^{-1}\exp(\sum_{p\le2D}G(p)/p)$。D 在 $H^{.39}$ 与 $H^{.61}$ 之间。$c(p)-1$ 的额外倒数和有界；$p\mid H,p\ge L^2$ 的倒数和 $O(1/L)$，全部 $p\mid H$ 的倒数和 $O(1+\log\log L)$。所以每段贡献 $\ll_r L^{-1}u^{-r}E_H(u)$。临界带只需 $O(1+\epsilon L)$ 段，得 (3)。这里没有对每个固定 k 单独调用系数依赖 k 的上界。

## 3　偶层的局部配对与低阶和

先删去 $t<H/L^{20}$，此时 $\sum_{t<H/L^{20}}\tau(t)\tau(H-t)\ll H L^{-7}$。以下取 $t\ge H/L^{20}$。平方自由偶数层 k≥2 有
$$
 |D_{F_\epsilon}(t)|\ll B(t)\min(1,u_{P^-(t)}/\epsilon). \tag{4}
$$
当最小指数不小于 ε，用互补配对和 $\sum_{d\mid t}\mu(d)=0$，将每一对的系数改成 $F(x)+F(\log t/L-x)-1$，非零者必在临界带内。最小指数小于 ε 时，按是否含最小素因子配对，每对是 $F(x)-F(x+u_{\min})$，非零要求 $x\in[1/2-2\epsilon,1/2-\epsilon/2]$；Lipschitz 界给 (4)。这一步把衰减乘在临界除数的个数上，避免乘 $2^k$。

最小指数 $\ge\epsilon$ 用 (3) 取 $u=\epsilon$。其余分成 $2^{-j-1}\epsilon\le u_{\min}<2^{-j}\epsilon$，付出 $O(2^{-j})$，再用 (3) 的下端点。$H^u<L^2$ 的段在 H 极限中消失，因为固定 ε 时其级数尾至多 $O_{r,\epsilon}((\log L)^{O_r(1)}(\log L/L)^{1-2r})$。于是
$$ \limsup_H\sum_{2\mid k,\ k\ge2}r^k A_k\ll_{r,f}\epsilon^{1-2r}. $$
对 $k\le aR$ 除去权重成本至多 $r^{-aR}$，选 $r=a/2$ 得 (1)。

## 4　高层的加权 Fourier 界

取 $s=3/2$，$c=4/\pi$。对平方自由 t 有
$$
 \limsup_H\sum_{k\ge1}s^k A_k\ll_f\epsilon^{-cs}. \tag{5}
$$
双侧 Fourier 反演后用 Henriot 对 $F_v(m)$ 和 $s^{\omega(t)}F_u(t)$，上界可舍去平方自由。两个强乘性局部值至多 2 和 $2s$。由 N20 与 fixed_floor §3 的精确赋值核查，归一化后的上界为常数乘
$$
 \exp(A_H(v)+s A_H(u))\,
 \exp\left(\sum_{p\mid H}\frac{s F_v(p)F_u(p)}p\right),\qquad
 A_H(v)=\sum_{p\le H} F_v(p)/p .
$$
最后因子至多 $(\log L)^{O_s(1)}$；当 $|v|\le\sqrt L$ 或 $|u|\le\sqrt L$，它为 $O_s(1)$，由 $F_v(p)\le |v|\log p/L$ 及 $\sum_{p\mid H}\log p/p\ll\log L$。因此不能简单在全频率上吞入一个依赖 H 的常数。

固定 ε 后，N20 三段界给出 $\exp(A_H(v))\ll(1+|v|)^c$ 于 $|v|\le L$，到 $L^2$ 用 $L^c(\log L)^{4(2-c)}$，更外用 $O(L^2)$。相同估计取 s 次幂用于 u。两个 Fourier 变换固定 ε 时均 $O_{f,\epsilon}((1+|v|)^{-3})$。因 $cs=6/\pi<2$ 且 $2s<4$，任一频率超过 $\sqrt L$ 后积分有 L 的负幂节省，足以吸收上述对数因子；此处先取 H 极限。剩余低频使用固定的 f，和 F 在负轴上与 ε 无关的平滑紧支撑延拓。由一阶导数绝对积分及三阶分布导数的总变差，
$$ |\widehat F_\epsilon(u)|\ll \min(1,|u|^{-1},\epsilon^{-2}|u|^{-3}). $$
在 $1/\epsilon$ 分割，$\int|\widehat F_\epsilon(u)|(1+|u|)^{cs}du\ll_s\epsilon^{-cs}$，证明 (5)。乘 $s^{-5R}$ 得 (2)。若采用固定 $C^\infty$ 过渡的缩放，则可用任意固定 $s>1$，以 $O_j(\epsilon^{1-j}|u|^{-j})$ 取代三阶界，选 j 大于 $2s+3$。$s=e$ 给阈值 $4e/\pi$。这只说明辅助过渡的推广，不把原三次过渡直接当成无穷光滑。

## 5　保留下来的问题

由 (1),(2)，偶数层的潜在绝对质量集中于因子数和 $\log(1/\epsilon)$ 同阶的范围，未控制该范围的总量。高层估计也适用于奇数层。当前低层方法用到 $2r<1$，高层则要求 $s>1$，没有合法的同参数重叠。特别不能凭固定层趋零或两侧尾界宣称所有偶层都消失。

资料包括同目录 N140 及 balanced 独立审稿、上层 local/inputs/ 下 N20、fixed_floor、balanced。无新外部预印本假设。建议核查 (3) 中 $g=(H,d)$ 的损失和 (4) 的最小因子配对，以及 (5) 中合根处对数因子的处理。

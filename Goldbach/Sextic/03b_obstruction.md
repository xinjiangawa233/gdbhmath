# N116　临界分母上的两项压力测试

目标是检验 03 的消去定理之后，哪些信息仍然不足。第一项是有限群算子上的严格反例。第二项保留真实的反射素数权，给出满足若干全局算术估计的替代序列。二者都不反驳固定 N27 标量的目标。

## 一　高导子局部矩阵的范数不趋于零

沿素数 $n\to\infty$，令 $d=1$。取素分母 $Q<q<2Q$，则 $q\nmid H$。设 $\mathcal K$ 为 03 式 (15) 中该分母的 $K$，$\mathcal K_{\rm keep}$ 为 03 第六节保留的部分。记 $\mathbf u$ 为每个分量均为 $1/\sqrt{q-1}$ 的向量。单位群正交性给
$$
 \mathbf u^{\mathsf T}\mathcal K\mathbf u=e(-H/q).
$$
删除单侧低阶行列时，$\mathbf u$ 被删除的部分范数为 $O(q^{-2/5+o(1)})$。删除局部短关系矩阵时，损失至多 $O(q^{-1/10+o(1)})$，见 03 式 (18) 之前的单素数估计。故
$$
 \left|\mathbf u^{\mathsf T}\mathcal K_{\rm keep}\mathbf u\right|\ge 1-O(q^{-1/10+o(1)}).
$$
这是两个平坦向量实现的下界。单侧分量不集中和导子大同时成立时，剩余矩阵依然可以近乎保范。

更定量地，在 (15) 中仅在以上素分母取抽象数组
$$
 X_{\chi,q}(\beta)=\sqrt H\, e(j(\beta+1/q)),\qquad
 Y_{\psi,q}(\beta)=\sqrt H\, e((H-j)(\beta+1/q)),\qquad 1<j<H-1.
$$
在其他分母置零。可在 $|\beta|\le H^\kappa/(qQ)$ 外截断。每分量均满足 (7)，右端甚至可取 $2D$。它们在 (16) 的总加权平方质量各为 $O(H/L)$，由素数定理及 (14) 立即可得。代入保留阵，$\beta$ 相位相消，两向量的常相位消去 $e(-H/q)$。由反演，积分给 $h_{q/Q}(0)/H$，截断误差任意幂小，而 $h_{q/Q}(0)=\omega(q/Q)/(q/Q)$。故所得实部为
$$
 \frac Q{M_Q}\left(\sum_{Q<q<2Q,\ q\ {\rm prime}}(q-1)\frac{\omega(q/Q)}{q/Q}+o(H/L)\right)
 =(2+o(1))H/L .
$$
归一化后趋于 $1/C_2>1$，因为素数 $n$ 时 $S\to2C_2$。**结论仅针对数组范数法**。这组数组没有被声称可由同一对整数序列在所有分母同时实现。利用分母之间的相容性仍然可能有用。

## 二　真实反射素数行的替代权

### 2.1　构造与标量

令 $D_0=H^{3/4}$，$h(x)=(4x-3)_+^6$ 于 $0\le x\le1$，在 $1$ 右侧延续该多项式后光滑截断到 $[0,2]$，左侧置零。定义
$$
 a(t)=-\sum_{r|t}\mu(r)h(\log r/L),\qquad
 w^\sharp(m)=\frac{S}{L}\,\mathbf1_{1<m<H}\,a(H-m).
$$
$h$ 只为定义测试序列，不是 P1 的候选样条。在真实素数行上，
$$
 \frac L{SH}\sum_{1<m<H}\Lambda(H-m) w^\sharp(m)
 =\frac1H\sum_{t<H-1}\Lambda(t)a(t)\longrightarrow 1 . \tag{A}
$$
对素数 $p$，$a(p)=h(\log p/L)$。在 $H/L^2\le p<H$ 一致趋于 $h(1)=1$，较小的素数由 Chebyshev 界可丢，真素数幂由约数界可丢。于是 (A) 由素数定理得到。给 $w^\sharp$ 再乘任意常数就会把极限乘以该常数。

### 2.2　全局能量很小

有
$$
 \sum_{t<H}|a(t)|^2\ll_h H/L,\qquad
 \sum_m|w^\sharp(m)|^2\ll_h S^2 H/L^3. \tag{B}
$$
证明如下。由绝对 Fourier 反演，$a(t)$ 是 $-\prod_{p|t}(1-p^{iv/L})$ 对 $\widehat h(v)dv/(2\pi)$ 的积分。令 $F_v(t)$ 为乘积的模平方，每个非平凡素数幂的局部值在 $[0,4]$。按 $\log t$ 分解，Chebyshev 界给
$$
 \sum_{t\le H} F_v(t)\log t
 \le \sum_{m\le H} F_v(m)\sum_{p^b\le H/m}4b\log p
 \ll H\sum_{m\le H}F_v(m)/m .
$$
这里 $\sum_{p^b\le y}b\log p\ll y$，一次幂以外用 $O(\sqrt y\log^2(2y))$ 并调常数。补上 $\log(H/t)\le H/t$，得
$$
 \sum_{t\le H}F_v(t)\ll\frac H L\exp\left(\sum_{p\le H}\frac{\min(4,(v\log p/L)^2)}p\right)
 \ll \frac H L(1+|v|)^4 .
$$
按 $H^{1/(1+|v|)}$ 切分。小素数用 $\sum_{p\le y}(\log p)^2/p\ll(\log y)^2$，大素数用 Mertens；若切点小于 2，直接用全和。$\widehat h(v)\ll(1+|v|)^{-7}$ 由六阶导数有界变差可得。用平方范数的三角不等式即证 (B)。在此模型中两侧全圆平方范数的乘积已经是 $O(SH/L)$，仍可出现 (A)。

### 2.3　短乘积、低模数与 Vaughan 三项

这里只检验测试序列，未改动 02 中真实 $w$ 的冻结估计。Dirichlet GRH 给任意整数 $g\le H$、$X\le H/g$，
$$
 \left|\sum_{k\le X}a(gk)\right|\ll_\epsilon H^\epsilon X\sqrt{g/D_0}. \tag{C}
$$
将 $r=r_0r_1$，其中 $r_0|g,\ (r_1,g)=1$，因 $\mu(r)\ne0$，有 $r_1|k$。写 $k=r_1 j$。支撑要求 $j<Xr_0/D_0$。由 03 式 (8) 对删有限因子的 $1/\zeta$ 用 Perron 移至 $1/2+\eta$，有 $\sum_{r_1\le Y,(r_1,g)=1}\mu(r_1)\ll H^\epsilon\sqrt Y$ 于 $1\le Y\le H$。可取半整数端点及高度 $H^{10}$，同 03 第 2.2 节的核误差。对 $h$ 作分部求和只花有界变差。故每个 $r_0$ 的贡献至多
$$
 H^\epsilon\sum_{j<Xr_0/D_0}\sqrt{X/j}\ll H^\epsilon X\sqrt{r_0/D_0}.
$$
合并除数并重新分配 $\epsilon$ 得 (C)。

Vaughan 的低截断项用 $V H^{o(1)}$。两项短卷积的模数 $g\le UV$，外系数和可能出现的对数权均至多 $H^{o(1)}$，由 (C) 及分部求和，两项合计至多
$$
 H^{1+o(1)}\sqrt{UV/D_0}=H^{3/4-\delta/2+o(1)}
$$
（乘 $S/L$ 仍吸收在小幂中）。删去 $t=H-1$ 的端点代价为 $H^{o(1)}$。所以 (3) 的归约对 $w^\sharp$ 也成立，归一化的带符号 Type-II 和趋于 1。02 的短盒与对角论证只用约数型界，亦适用。

### 2.4　未扭转宽弧检验

令 $U^\sharp(\alpha)=\sum_m w^\sharp(m)e(m\alpha)$。则 03 式 (11) 对 $U^\sharp$ 也成立，甚至可将 $H^\gamma$ 换成 $H^{1/4}$，允许任意小幂的损失。证明如下。由于反射，只需估计 $\sum_{t<H-1}a(t)e(-t\alpha)$ 的模。按 $g=(t,q)$、$r=q/g$ 分组。对模 $r$ 的特征 $\xi$，有
$$
 \sum_{k\ge1} a(gk)\xi(k)k^{-s}
 =-L(s,\xi)\sum_{b|g}\mu(b)
 \sum_{(v,g)=1}\mu(v)\xi(v)h(\log(bv)/L)v^{-s}.
$$
内多项式长度至多 $H^2$，在 $\sigma\ge1/2+\eta$ 上 $\ll H^\epsilon(3+|\Im s|)^\epsilon$。这是 03 第 2.2 节删有限因子的 $1/L$ 前缀界再分部求和，长度改成 $H^2$ 时可将 Perron 高度改成 $(H(3+|\Im s|))^{20}$。非主特征满足 (9)。主特征的极点留数 $R_{g,r}$ 满足
$$
 |R_{g,r}|\ll H^\epsilon\min(1,\sqrt{g/D_0}).
$$
确实，$v>D_0/b$，对 $1/v$ 及 $h$ 用 (C) 证明中同一 Möbius 部分和界，在互素条件中添 $r$ 即可。减去 $R_{g,r}\zeta(s)$ 后由 03 第 2.1 节和极点邻域最大模原理，余项满足 (9)。

余项照 03 的 (10) 和分子正交得到 $H^{o(1)}qD$。对主特征留数部分，分子变换的前因子平方至多 $H^{o(1)}g/r$，又
$$
 \int_{|\beta|\le D/H}\left|\sum_{k<(H-1)/g} e(gk\beta)\right|^2d\beta
 \ll H/g^2+D/g
$$
由周期 $1/g$ 和 Parseval 得到。相乘后每组至多 $H^{o(1)}(H/(rD_0)+D/r)$。合并 $\tau(q)$ 组、乘 $S/L$ 再平方的影响均可吸收进小幂。故对 $D\ge1$，
$$
 \sum_{a_0\in U_q}\int_{|\beta|\le D/H}|U^\sharp(a_0/q+\beta)|^2d\beta
 \ll H^{o(1)}D(q+H^{1/4}) . \tag{D}
$$
因此即使同时输入 (3)、(B)、(D) 与真实 $\Lambda$，也无法仅凭这些估计完成目标。

### 2.5　同一临界截断的算术反例，扭转取平均的版本

为尽量检验 03 的下一步，此处对 $d=1$ 取模 $R'=n^6$ 的本原特征，而非固定的 $n^4$。对真实 $w$，03 的 $B=\Lambda$ 证明同样逐个适用，因为 $R'>2Q$ 且 $R'\mid H$。对 $w^\sharp$，只断言以下平均结论。令 $\mathbb E_\lambda$ 表示模 $R'$ 的本原特征平均。对任意 $|v_m|\le H^{o(1)}$，$1<m<H$，设
$$
 A_\lambda(\alpha)=\sum v_m\overline{\lambda(-m)}e(m\alpha).
$$
则对每个 $\chi,\beta$，
$$
 \mathbb E_\lambda|\widehat{A_\lambda}_q(\chi,\beta)|^2\ll H^{1+o(1)} . \tag{E}
$$
本原特征占所有特征的 $\varphi(R')/R'=H^{-o(1)}$，因各素幂指数至少为 6。先扩大到全部特征，正交性把整数按模 $R'$ 分组，每组至多两项。对
$G_\chi(m)=\varphi(q)^{-1/2}\sum_{a\in U_q}\overline{\chi(a)}e(am/q)$，
有 $\sum_{m\bmod q}|G_\chi(m)|^2=q$，故 $\sum_{m<H}|G_\chi(m)|^2\ll H$。组内 Cauchy 即证 (E)。另一侧用 $\lambda(l)$ 也一样。

平均版 (7)、(16) 随即成立。在 (17) 的 Cauchy 积分中加入概率变量 $\lambda$，可得每个被删块的积分**绝对值的期望**仍满足同一上界。03 第五节的 CRT 消去不变。对 $\Lambda$ 行，非单位项仍只有素数幂例外。因此若 $\mathcal R^\sharp_\Lambda$ 表示对应保留实部，就有
$$
 \mathbb E_\lambda\left|
 \frac{L}{SH}\mathcal R^\sharp_\Lambda-
 \frac{L}{SH}T_\Lambda^\sharp
 \right|\ll H^{-\kappa/10+o(1)},\qquad
 \frac{L}{SH}T_\Lambda^\sharp\to1 .
$$
Markov 不等式说明绝大多数本原扭转的临界剩余都接近 1。这里没有对 $n$ 求平均。

**边界。** 这不是对固定 $w$ 的反例。$w^\sharp$ 依赖反射后的 $H-m$，缺少 $m$ 上的 $\mu Df$ 乘性构造；并未给它证明模 $n^4$ 的逐特征 (7)，也没有声称它满足 N115 的三剖面关系。这个例子定位了缺口。只要把两侧的联系压缩成上述选定的均方信息，即使保留真实素数、短卷积消除和宽弧节省，临界部分仍能承载正相关。后续必须在该部分使用能区别两类权的算术性质。

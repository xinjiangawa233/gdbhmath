# AMR–CAD：精确局部密度匹配的算术奇偶见证
2026-12-18｜独立纸面推导；未 Lean。延续 AMR_CAD_linear_joint_information_separation.md，针对第294轮平方自由整除 BV 已知输入，检验边际信息与真实反射支撑的联合准入。

## 0. 验收结论与边界

- PASS：对 CAD 已知平方自由整除主项，构造两个非负、在真实平方自由奇整数上定义、保持真实 Möbius 与所有点态互补恒等式的代理测度。二者匹配完整短模数前缀边际，并分别具有零和非消失的素数目标。
- PASS：在线性前缀模型中，显式界定将奇偶见证转移至真实反射素数支撑所需的带符号观测。
- OPEN：实际反射测度支撑上无条件存在同样见证；实际真实测度下的 L1 逼近距离下界；完整联合 PAS 不可达性。
- 两个代理的共同**不足**：不强制 N−n 为真实素数。因此不能将下文的零目标解释为真实 Goldbach 反例或 PAS 全域不可达证明。

## 1. 设置

取 N=2^k，L=log N，I=[a,b]=[3/8,5/8]，固定 D=√N/L^K。原 CAD 真测度
\[
\nu_N(n)=N^{-1}\Pi(N-n)\mu(n)^2\mathbf1_{n/N\in I,\ n\ odd},
\quad \Pi(n)=\mathbf1_{n\text{ prime}}\log n .
\]
对奇平方自由 d，定义 Q_d(x)=∑_{a≤n/N≤x,d|n}ν_N(n)。已复审的 294.2/294.3 给出（任意固定 A，适当选 K）
\[
\sum_{d\le D,\ d\ odd,\ sf}\sup_{x\in I}
|Q_d(x)-\mathcal A\rho(d)(x-a)|\ll_A L^{-A},
\quad
\mathcal A=\prod_{p>2}\left(1-\frac1{p(p-1)}\right),
\quad
\rho(d)=\prod_{p\mid d}\frac{p-1}{p^2-p-1}.
\tag{P1}
\]
我们只比较这些已知无符号边际，而不假设未知的 CAD 有符号长端相关。

## 2. 显式乘性权与局部密度

对奇素数 p 令 a_p=(p−1)/(p−2)，定义非负乘性权
\[
w(n)=\mathbf1_{n\ odd}\mu(n)^2\prod_{p\mid n}a_p
\]
（偶数定义为0）。其均值常数
\[
B=\frac12\prod_{p>2}(1-1/p)(1+a_p/p)>0.
\]
局部因子与1的差为 O(p^{-2})，故正乘积收敛。
在 d|n 的条件下，若 d 为奇平方自由，则由 n=dm, (m,2d)=1，
\[
w(dm)=a(d)w(m),\quad a(d)=\prod_{p\mid d}a_p.
\]
因此该乘性权的理想局部密度为
\[
\frac{a_p}{p+a_p}=\frac{p-1}{p^2-p-1}=\rho(p).
\]
归一化常数精确为二次幂 Goldbach 的奇异级数：
\[
\sigma:=\frac{\mathcal A}{B}=2\prod_{p>2}\left(1-\frac1{(p-1)^2}\right).
\tag{P2}
\]
逐素数验算：((1−1/[p(p−1)])/((1−1/p)(1+a_p/p)))=p(p−2)/(p−1)^2。无数值拟合。

定义两个非负离散代理：
\[
\boxed{\nu_N^{\pm}(n)=\frac{\sigma}N w(n)(1\pm\mu(n))\mathbf1_{n/N\in I}.}\tag{P3}
\]
ν⁺仅给偶数个不同素因子的真实平方自由奇整数赋正权；ν⁻仅给奇数个素因子的真实整数赋正权。没有修改真实 μ、素因子、整除运算或 Π。权重至多多对数阶，故也与每个平方自由算术因子结构完全兼容。未保持反射素数支撑。

## 3. 统一前缀矩估计（严格证明）

以下对任意固定 δ∈(0,1)、d≤N^{1−δ} 奇平方自由、y∈[aN/d,bN/d] 一致。令
\[
F_d^+(s)=\prod_{p\nmid2d}(1+a_p p^{-s})=\zeta(s)H_d^+(s),\quad
F_d^-(s)=\prod_{p\nmid2d}(1-a_p p^{-s})=\zeta(s)^{-1}H_d^-(s).
\]
精确 Euler 乘积为
\[
H_d^+(s)=\prod_{p\nmid2d}(1-p^{-s})(1+a_pp^{-s})\prod_{p\mid2d}(1-p^{-s}),
\]
\[
H_d^-(s)=\prod_{p\nmid2d}\frac{1-a_pp^{-s}}{1-p^{-s}}\prod_{p\mid2d}(1-p^{-s})^{-1}.
\]
将 H_d^± 的 Dirichlet 系数记 h_d^±。取 α=3/4。一般素数的绝对局部系数和分别为 1+O(p^{-1-α}+p^{-2α}) 和 1+O(p^{-1-α})，因为 a_p−1=O(1/p)。因此不整除 2d 的部分一致有界。例外素数局部绝对系数和至多 (1−p^{-α})^{-1}，其对数和 O(∑_{p|2d}p^{-α})。
将 p≤L 与 p>L 分开，前者用 ∑_{m≤L}m^{-3/4}≪L^{1/4}，后者用 ω(2d)≪L 可得同阶。因此
\[
\sum_{u\ge1}|h_d^\pm(u)|u^{-3/4}\le \exp(O(L^{1/4})).
\tag{P4}
\]
这里只是用于一致性的便利指数，不优化。

### 3.1 无符号主项

由 F_d^+=ζH_d^+ 得
\[
\sum_{m\le y,(m,2d)=1}w(m)
=yH_d^+(1)+O\left(y^{3/4}e^{O(L^{1/4})}\right),
\quad
H_d^+(1)=B\prod_{p\mid d}(1+a_p/p)^{-1}.
\]
证明：Dirichlet 卷积求和 ∑_{u≤y}h_d^+(u)⌊y/u⌋，取整误差和主项尾部用 P4。乘 a(d) 后，对 y=Nx/d，主项精确为
\[
a(d)\cdot y H_d^+(1)=NB\rho(d)x.
\]
于是对区间 n/N∈[a,x]，主项 NBρ(d)(x−a)，端点取整误差包含于上述估计。

### 3.2 有符号量

使用经典无条件 Mertens 估计
\[
M(t)=\sum_{n\le t}\mu(n)\ll t\exp(-c\sqrt{\log t}).
\]
强于此的经典估计见 Kühn–Robles–Roy, On a class of functions that satisfies explicit formulae involving the Möbius function, §1.1，https://webpages.charlotte.edu/aroy15/image/krr-class.pdf （引 Ivić §12）。本报告只使用更弱的上述零点自由区推论。

由 F_d^-=ζ^{-1}H_d^-，
\[
\sum_{m\le y,(m,2d)=1}\mu(m)w(m)=\sum_{u\le y}h_d^-(u)M(y/u).
\]
对 u≤√y，Mertens 给出 y e^{-c'√log y}∑ |h_d^-(u)|/u；对 u>√y 用 |M(y/u)|≤y/u，且由 P4 得 ∑_{u>√y}|h_d^-(u)|/u≤ y^{-1/8}e^{O(L^{1/4})}。合并，因 y≳N^δ，得一致
\[
\left|\sum_{m\le y,(m,2d)=1}\mu(m)w(m)\right|
\ll_\delta y e^{-c_\delta\sqrt L}.
\tag{P5}
\]
其中 e^{O(L^{1/4})} 可被 e^{-c√L} 吸收。又 a(d)≤L^{O(1)}（p≥3 时 log a_p=O(1/p)；经典 Mertens 素数倒数和给出）。n=dm 时 μ(n)=μ(d)μ(m)；这保留了真实 Möbius 精确乘性。

### 3.3 完整边际误差

将 P5 和 3.1 对 d 求和，∑_{d≤N^{1−δ}}1/d≪L，得到
\[
\boxed{\sum_{d\le N^{1-\delta},\ d\ odd,\ sf}\sup_{x\in I}
\left|Q_d^{\pm}(x)-\mathcal A\rho(d)(x-a)\right|
\ll_\delta e^{-c_\delta'\sqrt L}.}\tag{P6}
\]
其中 Q_d^± 为 ν^± 的相应前缀整除矩。无符号误差可用 y^{3/4}≤y\,O(N^{-δ/4}) 吸收；端点与 a(d) 的多对数损失吸收至指数常数。阈值 N^{1−δ} 仅说明此代理的统一性；真实边际与代理比较仅在原 294.2 的已知 D=√N/L^K 范围，不能把真实 BV 水平扩至更大。

结合 P1，得到对任何固定 A 适当选择 K，
\[
\sum_{d\le D}\sup_x |Q_d^{\pm}(x)-Q_d(x)|\ll_A L^{-A}.
\tag{P7}
\]
注意这是有理论保证的渐近精度，未声称实际有限 N 的全部观测精确相同。

## 4. 目标与 CAD 平台的分离

在真实方自由整数域，素数 p 有 μ(p)=−1，故
\[
\int \Pi(n)\,d\nu_N^+=0,
\qquad
\int \Pi(n)\,d\nu_N^-=\frac{2\sigma}N\sum_{p/N\in I}a_p\log p
=2\sigma(b-a)+o(1)
\tag{P8}
\]
（PNT 与 a_p=1+O(1/p)）。基线 σw/N 的目标为 σ|I|+o(1)。
逐点互补恒等式 h=v_z−μv_{n/z} 在这两个模型的整数支撑上仍精确成立。由 P7，在固定 1≤z≤D，\int v_z dν^± 均与真实 CAD 的相应短端主项一致（系数≤L，取更高固定 A）。因此平台高度的差异等于 P8 的目标差异，误差趋零。无需声称对未知带符号量也保持相同。
这给出**针对真实 CAD 已知 294.2 前缀主项的算术奇偶代理见证**：相同已知主项、真实 Möbius、真实平方自由算术与互补恒等式仍允许零/正目标。它是经典筛法奇偶障碍的针对 CAD 的显式校准，并非声称首创 Selberg 奇偶构造。

## 5. 真实反射支撑的条件性准入

真正要保持 ν_N 的支撑，显然可定义
\[
\widetilde\nu_N^{\pm}=(1\pm\mu(n))\nu_N.
\]
它们满足真实反射素数约束，目标为0、2G_N。但在这里定义
\[
B_N^{\mathrm{sgn}}=\sum_{d\le D,\ d\ odd,\ sf}\sup_{x\in I}
\left|\int_{a\le n/N\le x}\mu(n)\mathbf1_{d\mid n}\,d\nu_N\right|.
\tag{P9}
\]
每个真实代理与真测度的前缀误差总和**恰为** B_N^{sgn}。因此：
- 若 B_N^{sgn}≤ε_N（观测误差预算），则这两个真实支撑代理构成边际模型中的完整零/正见证（若 G_N 非消失）。
- 若 B_N^{sgn}>ε_N，只能判定这个特定扰动未获准入，不能排除其他扰动。
- B_N^{sgn} 的所需估计未证；它含真实 Möbius—素数反射相关，即不能以乘性 Euler 积 P4–P5 代替的那部分。
- 纵使前缀模型准入了某扰动，也未检验其它 PAS 观测、跨尺度一致性或反射权本身的精确生成定义。

## 6. AMR 登记

新的排除判据首先针对某方法实际允许的观测：若仅依赖 294.2 无符号前缀及平方自由/真实 μ 恒等式而没有额外真实反射支撑条件，该信息模型不可能统一推出正性（P3–P8）。若方法还显式调用反射素数真支撑，必须标为 UNKNOWN，不能拿 P3 冒充反例。P9 精确定位直接奇偶见证进入真支撑模型的额外证书。
真实 ν 上线性逼近距离下界仍 OPEN；本轮没有完成原目标的最强版本。下一轮宜研究 P9 是否可由既有真实算术输入推出，或寻找不需要控制全部 B_N^{sgn} 的真实支撑补偿扰动；若缺乏新输入，则登记 UNKNOWN，停止重复参数优化。

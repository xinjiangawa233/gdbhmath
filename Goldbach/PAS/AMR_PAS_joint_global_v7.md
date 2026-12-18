# PAS 联合封闭域 v7　P55 的三分之一端点与中央双线性观测

2026-12-16　纸面推导，待独立复审。只处理 P55、P58 的接合。下界直接由行假设和经典素数分布推出。上界例和由它得到的多块结论依赖 v3、P58、P59 的构造，未作独立认证。

## 1　要解决的问题

P55 把一次主项量级的混合配对差异定位到短边至少 $H^{1/3-\epsilon}/2$ 的 Type II 分块。P59 仍把精确 $1/3$ 端点列为未决。这里先控制**存在一个接近立方根的除数**的粗糙整数对总误差的贡献。去掉这部分时只按整个粗分箱决定是否保留，不在矩阵中增加额外的乘积掩码。

沿用 P55 的假设。H 沿指定的 2 幂趋于无穷，可取 $H=2^{1+6\cdot3^{j+j_0}}$。$L=\log H$，$S=2\prod_{p>2}(1-(p-1)^{-2})$，$I=[1,H/2)\cap\mathbb Z$。$\theta(n)=1_{n\ {\rm prime}}\log n$，$\Lambda$ 为真实冯·曼戈尔特函数。两个状态满足 $0\le f_i(n)\le\log n$，在上半段偶数处为零，且对每个固定 $b<1/2$、$b>0$，
$$
 \sum_{d\le H^b}\max_{t\le H}
 \left|\sum_{n\le t,\ n\equiv H\bmod d}(f_i(n)-\theta(n))\right|\prec H.
$$
这里 $\prec H$ 表示任意固定对数节省。设 $h=f_1-f_0$，且
$$
 \left|\sum_{m\in I}\Lambda(m)h(H-m)\right|\ge g_0 SH,\qquad g_0>0\text{ 固定}. \tag{1}
$$
对二进尺度 A、B，取 $A<a\le2A,\ B<b\le2B$。定义
$$
 K_{AB}(a,b)=h(H-ab)1_{ab<H/2},\qquad
 N_{AB}=\|K_{AB}\|_{2\to2}/\sqrt{AB}.
$$
掩码外直接置零，不在非法位置求值。

**定理。** 存在固定 $\eta,d_0,c>0$，可随 $g_0$ 改变，使对充分大 H 的分块族
$$
 \mathcal B=\{(A,B):\ A,B\ge H^{1/3+\eta},\quad d_0H\le AB<H/2\}
$$
有
$$
 \sum_{\mathcal B} AB\,N_{AB}\ge c SH,\qquad
 \max_{\mathcal B} N_{AB}\gg_{g_0} S/L. \tag{2}
$$
这包含短边至少 $H^{1/3}$ 的情形。不能从中任取一个预先指定的正 $\eta$，也不能把 $g_0$ 送到零而保留相同的常数。定理只讨论两状态之差。

## 2　复核 P55 所需的粗糙化步骤

取 $\beta=1/10$，先选充分大的固定偶数 R，$\kappa=\beta/(2R+6)$，$Z=H^\kappa$。令 Q 为最小素因子至少 Z 的指标，$Q(1)=1$。记 $w(m)=(f_0+f_1)(H-m)$。在 w 的支撑上 m 为奇数。

将奇素数 $p<Z$ 按 $[Z^{2^{-j-1}},Z^{2^{-j}})$ 分组。$t_j$ 计组内整除 m 的素数个数。令 $r_j=R+2j$，
$$
 F_j=\sum_{i=0}^{r_j}(-1)^i{t_j\choose i},\quad
 G=\prod_j F_j,\qquad E=\sum_j{t_j\choose r_j+1}\prod_{i\ne j}F_i.
$$
在奇数处 $0\le G-Q\le E$，由相邻 Bonferroni 和乘积望远镜得到。G、E 非负，展开为 $e\mid m$ 时系数绝对值至多 1。对 E，超出偶阶上限的组唯一。$e\le Z^{2R+6}=H^\beta$。

独立局部密度为 $1/(p-1)$，每组密度和至多绝对常数 C，零命中概率至少 $e^{-2C}$。相对组误差至多 $e^{2C}C^{r_j+1}/(r_j+1)!$。对 j 求和并用独立性，得
$$
 M_G=\sum_e\lambda_e^G/\varphi(e)\ll S/(\kappa L),\quad
 M_E\ll \epsilon_R S/(\kappa L),\quad
 \epsilon_R\le\exp(-R\log R+O(R)).
$$
用到了 Mertens 乘积 $\prod_{3\le p<Z}(1-1/(p-1))\sim e^{-\gamma}S/\log Z$。由上文行假设及真实最大前缀 Bombieri–Vinogradov，在任何区间 $J\subset I$，
$$
 \sum_{m\in J}w(m)G(m)=2|J|M_G+O_A(H/L^A)
$$
对 E 同理。全部 e 为奇数，$H\bmod e$ 为约化行，主项无需再除以 2。

令 $M=\mu_{\le\sqrt H}$，$\ell(n)=\log n$，星号为 Dirichlet 卷积。由 $(\varepsilon-M*1)^{*2}$ 在 $m\le H$ 为零得
$\Lambda=2M*\ell-M*M*1*\ell$。将有一因子大于 $T=H^{2/3}$ 的项合并。该因子唯一，只能是自由因子。对余因子 $d<m/T<H^{1/3}$，长对数因子的系数为 $\mu(d)$，长普通因子的系数为 $-(\mu*\Lambda)(d)=\mu(d)\log d$。合计为
$$
 F(m)=\log m\sum_{d\mid m,\ d<m/T}\mu(d).
$$
给 d 加 $Q(d)=1$ 得 $F_Z$。在粗糙 m 上不改变值，在所有 m 上有 $|F_Z|\le L\,2^{1/\kappa}$。展开 $F_ZG$ 后模数 $de\le H^{1/3+\beta}$，d、e 按 Z 唯一分离，条件 $m>dT$ 为区间。由 h 的零中心行估计与分部求和，$\sum_I h(H-m)F_Z(m)G(m)\prec H$。换回 Q 的误差至多 $O(2^{1/\kappa}\epsilon_R SH/\kappa)+o(H)$。阶乘衰减压过指数，先固定 R 使其小于 $g_0SH/4$。$\Lambda$ 中被 Q 删去的项贡献 $O(ZL^2+\sqrt H L^3)$。若 $R_T=\Lambda-F$ 为所有原始因子都不超过 T 的余项，则
$$
 \left|\sum_I Q(m)h(H-m)R_T(m)\right|\ge g_0 SH/2. \tag{3}
$$
在粗糙 m 上，原始二元及四元有序元组的绝对系数总和至多 $C_\kappa L$，因为 $\Omega(m)\le1/\kappa$ 且 $\tau_j(m)\le j^{\Omega(m)}$。因此任何 $m<dH$ 的元组子集，绝对贡献至多 $O_\kappa(dSH)+o(H)$。先取固定 $0<d<1/8$ 使该损失至多 $g_0 SH/8$。

## 3　新增引理　立方根附近的除数不能承载全部差异

固定 $0<\sigma<1/30$，定义
$$
 \mathcal D=\{r: H^{1/3-\sigma}\le r\le H^{1/3+\sigma},\ Q(r)=1\}.
$$
则
$$
 L\sum_{m\in I} Q(m)w(m)\,1_{\exists r\in\mathcal D:\ r\mid m}
 \ll_\kappa (\sigma+1/L)SH+o(H). \tag{4}
$$
关键是主项隐常数不依赖 $\sigma$。

**证明。** 用非负性以 $G(m)\sum_{r\in\mathcal D}1_{r\mid m}$ 控制。先对每个 r 保留完整的带符号 G 展开。模数 $re\le H^{1/3+1/30+1/10}=H^{7/15}$，全部为奇数。每个模数唯一对应一对 $(r,e)$，因为 r 的全部素因子至少 Z，e 的全部素因子小于 Z。即使 r 有平方因子仍唯一。故在总和中只支付一次固定水平 $7/15$ 的行误差。由 $\varphi(re)=\varphi(r)\varphi(e)$，未乘 L 的上界为
$$
 2|I|M_G\sum_{r\in\mathcal D}1/\varphi(r)+O_A(H/L^A).
$$
这里若在主项内将所有 G 系数提前取绝对值，将丢失所需的筛密度。

粗糙 r 有 $r/\varphi(r)\le(1-1/Z)^{-1/\kappa}\le2$，最终一致成立。每个相交二进段 $(D,2D]$ 满足 $D\ge H^{1/3-1/30}/2$。该段内粗糙数个数 $\ll_\kappa D/L$。直接用 §2 的 G 在全部整数上计数即可，取局部密度 $1/p$，忽略 2 仍是上界，每个 e 的取整代价至多常数，合计 $O(H^{1/10})$。相交段数 $O(1+\sigma L)$，故倒数和 $\ll_\kappa \sigma+1/L$。代回即得 (4)。证毕。

于是 $m$ 含上述除数时，任意 HB 元组子集的绝对贡献至多 $O_\kappa((\sigma+1/L)SH)+o(H)$。在 R、$\kappa$ 已固定后选充分小的固定 $\sigma$，使其对充分大 H 不超过 $g_0SH/8$。此处先选筛阶、再选窄带，绝不能把 $\kappa$ 也跟着 $\sigma$ 缩小。

## 4　分组与掩码

把各原始变量按 $[H^{j\delta},H^{(j+1)\delta})$ 分箱，$\delta=\sigma/16$，保留原来的个别截断和粗糙条件。每个 HB 项的粗箱总数只依赖 $\sigma$。只保留含至少一个如下代表元组的箱。代表须有 $dH\le m<H/2$，且 m 没有 $\mathcal D$ 内的除数。选择仅由确定性整数条件决定，不读 h。

对代表，指数和至少 $1-\sigma/4$，各指数不超过 $2/3$。必有某个分组使两边指数都至少 $1/3-\sigma/4$。若某因子达到该下限，单独取它，补集也达到。否则依次相乘至首次越过该下限，所得指数小于 $2/3-\sigma/2$，补集仍足够。两组乘积都是 m 的粗糙除数，因而实际都严格大于 $H^{1/3+\sigma}$。每组最多四个变量，回到整个粗箱时指数减少不超过 $4\delta$，故两组乘积在整箱均大于 $H^{1/3+3\sigma/4}$。

每箱固定上述分组，整箱内各自卷积压成两个已知系数向量 $\alpha,\xi$。**不能**在这个箱内再筛掉含 $\mathcal D$ 因子的元组。那将引入依赖两边的额外掩码。只对两组乘积作二进切分，保留 $AB\ge dH/4,\ AB<H/2$ 的块。取 $\eta=\sigma/2,\ d_0=d/4$，对充分大 H，块的两个二进下端点都至少为 $H^{1/3+\eta}$。所有好代表以及所有满足代表条件的元组都被保留。未保留的元组必属小乘积或含窄带除数两者之一。原始元组在各自有标号的 HB 项内只计一次。由 (3)、(4)，保留的带符号总和绝对值至少 $g_0SH/4$。

在每个二进块，含对数的一边系数点态 $O_\kappa(L)$，另一边 $O_\kappa(1)$。两边支撑均粗糙，各有 $O_\kappa(A/L),O_\kappa(B/L)$ 个位置，故 $\|\alpha\|_2\|\xi\|_2\ll_\kappa\sqrt{AB}$。唯一的跨边截断仍为 $ab<H/2$。每块每箱最多贡献 $O_\kappa(AB N_{AB})$，粗箱数为固定常数。于是得到 (2) 的加权下界。固定 A 后 B 只有 $O_d(1)$ 种，故 $|\mathcal B|\ll_d L$ 且 $\sum AB\ll_d HL$，推出最大值下界。证毕。

## 5　对联合报告的实际含义

**一般下界。** 对指定主项差距 $g_0$，在上述中央块中若两个状态的 $N_{AB}$ 全部为 $o(1/L)$（一致），或 $\sum AB N_{AB}=o(H)$，就排除该差距。若给每个未知核共同的矩阵中心和归一化算子半径 $r_{AB}$，则 $N_{AB}\le2r_{AB}$。更经济的是只读 §4 固定粗箱内的带符号压缩双线性和。对每个块把所有箱的有符号值按 HB 系数加总，记为 $T_{AB}(f)$。若给定其绝对误差半径 $s_{AB}$，则
$$
 g_0SH/4\le\left|\sum_{\mathcal B}(T_{AB}(f_1)-T_{AB}(f_0))\right|
 \le2\sum_{\mathcal B}s_{AB}.
$$
对非独立联合误差，可直接取总和在误差集上的振幅，不能重复读取以降低原始误差。若整份增强报告仍有共同见证，任何有限迭代及自适应查询仍给相同记录。上述方向是检验新增观测的成本，并没有证明其真实值能由旧报告读出。

**P58 条件推论。** 若 P58 的主项差距例及其统一上界 $N_{AB}\le C/L$ 成立，新的块族是原有族的子集，故最大值量级仍为 $1/L$。而且至少 $\gg L$ 个不同块有
$$
 |T_{AB}(f_1)-T_{AB}(f_0)|\gg AB/L,\qquad N_{AB}\gg 1/L.
$$
证明为每块上界 $C' AB/L$，总差至少 $g_0SH/4$。把低于 $\lambda AB/L$ 的块全部相加，取充分小的固定 $\lambda$ 即使其总贡献小于 $g_0SH/8$。其余每块至多 $O(H/L)$，必须有 $\gg L$ 块。这也说明删去任意 $o(L)$ 个块后，剩余带符号总差仍为主项量级。没有证明单个预选块必有差异，更不能据此说精确读一个块永远无用。

**边界。** 本稿并未重新认证 P58 从连续剖面向整数状态的转移。多块推论需要其逐块上界，一般下界不需要。P55 所用的是未校准的一端真实 Λ 的混合报告。这里不把核差当成真素数核，不把主项分离当成严格正性，不把固定 $g_0$ 的内缩幅度当成所有方法的统一常数。也未证明全余类校准后仍有这样的反例。精确常数、一般偶数、双端真实展开与严格正性仍分别待查。

依据 AMR_P55_central_rough_spectral_floor.md §§1–5、P54 §2、P58 §7 及两份 P59 复核。经典输入见 [Bombieri–Vinogradov 定理 20.2](https://public.websites.umich.edu/hlm/math775/ch20.pdf)。在所用固定半水平以下，用较大截止的最大前缀定理和单调性即可，Λ 换 θ 的素幂损失逐行 $O(\sqrt H L^2)$。未从研究台导入新的形式化声明。

## 6　有限自测

运行 python3 PAS_central_endpoint_check.py。以 1/240 为指数单位，对示例宽度 1/60 枚举二元、四元分组。标记 strip 仅表示所选两组中有一组落入窄带，interior 不保证其他除数都避开窄带。另以小素数组验证合并模数唯一性、筛均值和逐点上界。测试宽度并非定理允许的定量选择，有限检查不认证渐近估计。

~~~text
grouping at sigma=1/60: {'tested': 3999564, 'strip': 529738, 'interior': 3469826}
unique modulus products: 14399 sieve mean: 18239/69120
PASS: 5000 odd inputs, finite checks only
~~~

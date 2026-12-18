# N115–N116　最终裁决

2026-12-12。**N115 接口 PASS，N116 为 PARTIAL，逐点六次幂 Goldbach 仍 OPEN。** 本轮没有得到 $\limsup C_{2n^6}<0.007437119444172$，也没有得到 $0.007$ 上界。文中的 PROVED 指给出纸面证明，涉及 GRH 时单列。新证明均待独立对抗性复审，未运行 Lean，未领取或提交任何研究台任务。

## 一　验收表

|项目|裁决|可用范围|
|---|---|---|
|N27、P1 A、P2、N20|PASS，冻结输入|P1 继承审计交付件的计算环境信任范围，未重跑。N20 使用三个固定光滑剖面，未接受一般铰链 P3|
|N115 联合恒等式及正性|PASS|01 给普通均值、中心化、反射、签名矩、负部和真素数恢复。无需额外假定 $A_1=o(H)$|
|旧层上界不足|PROVED|02 式 (5) 的固定层系数公式及精确有理区间，只排除指定的独立分层预算|
|Vaughan 分盒与平方预算|PASS，依冻结 GRH Type-I|02 保留短乘积、交换后的不同对数损失和对角项。没有把非对角的充分界判为已证|
|EH v4 原 Henriot、原混合误差、撤回的窄带 $d_3$|FAIL 或撤回，不用|旧证明的错误不蕴含对应目标命题为假|
|原标量未扭转宽弧|PROVED，GRH|03 式 (11)–(12)，另给 $M^2D\le H^{1-\kappa}$ 的均匀宽度修复|
|模 $n^4$ 的反射扭转与临界截断|PROVED，GRH|03 式 (6)–(20)，对每个 $n$、任一本原扭转，含真 $\Lambda$ 及原 Vaughan 卷积两版|
|低阶关系消去|PROVED|03 式 (18) 是有限群有符号算子估计。放回逐扭转和时用 GRH 均方|
|仅凭剩余阵范数和能量闭合|METHOD-OBSTRUCTION|03b 的平坦向量和替代权。03c 给同模数、同截断的加强版，取扭转平均，不对 $n$ 取平均|
|外部移位素数或谱猜想直接代入|NEEDS-VERIFICATION 或不适用|没有把新近预印本及其自述的形式化结论当作新公理|
|真实 $w(m)=\mu(m)Df(m)$ 的临界有符号和|OPEN|缺少 03 式 (21) 的单侧抵消|

## 二　预算和最小剩余问题

$H=2n^6$，$S=S(H)$，$L=\log H$。P1 A 的上界为
$$
 0.179471294496914+0.126620972+0.190189173781
 =0.496281440277914.
$$
直接联合可得
$$
 \liminf\frac{G}{SH}\ge 0.007437119444172-\limsup C_H,\quad
 C_H=2E_H-1+o(1).
$$
故 $E_H$ 的严格门槛为 $0.503718559722086$。若将来有 $\limsup C_H\le0.007$，归一化表示量下极限至少为 $0.000437119444172$，足以扣除真素数幂。等号落在严格门槛上时没有这个保证。

有理区间重算给
$$
 0.045494930533568832\le S_{\ge6}\le0.045494930533568833
$$
（连续偶数层净矩）。即便 $j=2,4$ 有精确渐近，单独给尾层净量乘常数的上界也须把乘数压到 $1.081735694031716968$ 以下才有可能靠该预算过关。此为参考临界值的向上取整，实际判定用 02 表中的区间或精确式。

**复审时可固定参数。** 取 $\delta=1/40$，$U=V=H^{9/80}$，$\kappa=1/100$，$Q=\sqrt H$。取任一模 $n^4$ 的本原特征 $\lambda_n$。使用 03 式 (15) 及第六节全部限制，保留原相位、符号和 $Q/M_Q$。此时

- $H^{0.49}<q\le2H^{0.5}$，$|\beta|\le H^{0.01}/(qQ)\le H^{-0.98}$。
- $q$ 中不属于与 $2n$ 互素的恰一次素因子那一部分的乘积 $b\le H^{0.01}$。两个低阶因子与联合关系因子各至多 $H^{0.01}$。
- $\chi,\psi,(\chi\psi)^6$ 的导子各大于 $H^{0.47}$。这是上述限制的推论，不能反向用这三个导子条件代替原限制。
- $B=P$ 保留 $d\mid\operatorname{rad}(n)$ 且 $d\le H^{0.01}$。直接取 $B=\Lambda$ 只需 $d=1$，无需冻结的 Type-I。
- 式 (19) 丢弃的未归一化总量为 $O_\epsilon(H^{0.999+\epsilon})$。这只是丢弃部分的估计。对整个临界区域没有得到同类节省。

令 $\mathcal R_B$ 如 03 第六节。对这组固定参数，剩余等价目标为
$$
 \boxed{\displaystyle
 \limsup_{n\to\infty}\frac{\log(2n^6)}{2n^6 S(2n^6)}
 \,\mathcal R_B(n,\lambda_n,1/100)<0.007437119444172 .}
$$
只需任选一种 $B$。$n$ 逐个取，不容许留下稀疏例外。$\mathcal R_B$ 不取绝对值，也不要求趋零。

## 三　为什么到这里仍然停住

即便舍去低阶和所有短关系，单个素分母的矩阵仍可在平坦向量上近乎保范。03b 第一节把这类向量在素分母上相加，单靠分量均方界允许的结果就达到 $(2+o(1))H/L$。该构造属于抽象数组。

03b 第二节另构造了真实整数序列
$$
 w^\sharp(m)=-\frac S L\sum_{r\mid H-m}\mu(r)(4\log r/L-3)_+^6\quad (1<m<H).
$$
它的真实反射素数相关趋于 1，满足短模数、低卷积消去及未扭转宽弧检查。03c 进一步说明，在完全相同的模 $n^4$ 和截断下，绝大多数扭转仍保留这个正相关。这里“绝大多数”只在每个固定 $n$ 的特征集合内使用。此例没有 $m$ 一侧的固定样条结构，也未取得逐个扭转的 (7)。不能据此否定 N116。

**后续优先级。** 首先复审 03 第 2.3 节硬端点、式 (15) 的归一化、第 5 节张量积截断以及 03c 式 (2)。若均通过，下一项具体攻击目标是在 (15) 的临界段保留
$L^{(b)}(s-iv/L,\theta)/L^{(b)}(s,\theta)$ 与另一侧 $-L'/L$ 或三个 Vaughan 因子的相对相位，证明上框中的单侧式。候选引理应说明哪一处必须用到 $m$ 而非 $H-m$ 的 Euler 因子，或哪一处必须同时用到对所有本原扭转成立的约束。只改善平均平方估计或只验证低阶特征退化，尚不足以绕过这两个压力测试。

## 四　近期文献和公开进展的逐项核查

检索重点为 2026 年 10 月中旬至 12 月 12 日，另查早期方法来源。下列“报告”“声称”仅指原网页、摘要、定理或仓库所述。未复核外部全部证明，未自行编译其 Lean 工程。未查到可以直接代入本轮逐点标量的完整定理，检索并非穷尽性证明。

|原始入口|核对结果及适用性|
|---|---|
|[Aquila 2612.00985v1 版本页](https://hexagonmath.org/2612.00985v1) 和 [§9.2 PDF](https://hexagonmath.org/pdf/2612.00985v1#page=28)，12 月 10 日|核对 (20)–(22) 与 P1–P3。页面标注 AI 生成且无人类理解核验。Theorem A 的输入 I 含指定 v1 的 $H_2'$ 与 QRH，输入 II 再涉及 Guo 仿射论证。即使给 $c<1/2$ 的 (J)，逐模绝对值后在 $S\asymp1$ 的子列预算可到 $L^{2-c}$，得不出本题。|
|[Aquila 2611.00959v1](https://hexagonmath.org/pdf/2611.00959v1) 与 [2611.01316v2](https://hexagonmath.org/pdf/2611.01316v2)|前者的带状辅助素数反射估计明列为假设。后者 12 月 6 日版 Theorem 1 是 GRH 下例外集结论，没有排除每个孤立例外。|
|[Lü–Wang–Wu 2610.20242 版本记录](https://arxiv.org/abs/2610.20242) 与 [正文](https://arxiv.org/pdf/2610.20242)|10 月 14 日 v1，11 月 19 日 v2。论文声称解决固定移位 $\mu(p+2)$ 消去。Aquila 所引输入指定 v1；不能通过 v2 的摘要或编号完成该审计，也没有 $H-p$ 上的 N27 加权式。|
|[Lichtman 2611.28392v1](https://arxiv.org/pdf/2611.28392) 和 [Guo 2608.23500](https://arxiv.org/pdf/2608.23500)|前者含相邻整数的二元 Möbius 相关，后者讨论对数加权的跨尺度相关。移位、权和底层测度均需另证迁移。|
|[Visio-Vanitas 的 Goldbach–Chowla 仓库](https://github.com/Visio-Vanitas/goldbach-chowla)|README 将 GRH 下两个全整数相关与 Theorem C 的移位素数推论分开，并另列一个 large-shift Lean 定理名。未把后者认定为反射素数定理。即使接受 Theorem C 的陈述，仍只足以处理单独的 $A_1/H$。|
|[Goldbach.tech 变更记录](https://www.goldbach.tech/research-changes?lang=en)、[PR 8317](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/8317)、[PR 8324](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/8324)|8317 的六个固定目标归约明确列出 11 项仍开放的估计。8324 开设筛与奇偶分站。新增任务或归约通过不等于核心估计通过。|
|[sieve-parity 工具库 Part II](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit)|README 给 1A 的活动粗糙乘子 $m>W^2$，排除 $m=1$。2A–2C 的定理表保留 Titchmarsh、窄窗、Ford 或多线性解析输入。未能独立读取完整的 ZArith 源码树，未采用公开简报的更强措辞。|
|[Huixi Li–Zhixin Liu 2610.26756v1](https://arxiv.org/pdf/2610.26756)、[Althöfer 等 2611.09386v1](https://arxiv.org/pdf/2611.09386)|前者在零点实部上界条件下给例外集平方根量级。后者 Theorem 1 在六次情形给 $O_\epsilon(N^{6/7+\epsilon})$ 个例外指标，正文说明使用外部零点输入。即使全盘接受也没有零例外结论。|
|[山东大学李嘉旻、刘建亚 11 月 13 日原发布](https://mrc.sdu.edu.cn/info/1018/2193.htm) 与 [Shoal 12 月 12 日状态](https://shoal.club/shoal/goldbach-spectral-bridge/blob/main/README.md)|与上一行作者及论文不同。机构发布要求 GRH 以外的谱条件。Shoal 报告 GRH 加 S 的链条已形式化，同时列明 S 仍开放，更强的 R 在 GRH 下被反驳。不引入 S。|
|[Hexagon 2612.00983v1](https://hexagonmath.org/pdf/2612.00983v1) 与 [arXiv 2611.09007](https://arxiv.org/abs/2611.09007)|前者明列额外的逐点 A4；后者 v2 于 11 月 21 日撤稿。均不能作为闭合依据。|
|[Henriot 2014 勘误](https://doi.org/10.1017/S0305004114000280) 与 [Durham 作者站有关光滑检测的论文 §2](https://www.maths.dur.ac.uk/users/pankaj.vishe/30.pdf#page=4)|前者用于区分 N20 与 v4 的筛积。后者回溯 Heath-Brown 型检测的归一化。03 另证所需检测和导数界，不调用该文的几何定理。|

同时检索了个人研究站和大学页面，包括 [Tao 的研究博客](https://terrytao.wordpress.com/) 和 Oxford 数学系的公开检索结果。未据此引入额外定理。[Lin 24868587](https://zenodo.org/records/24868587) 与 [Karalis–Cleveland 24915629](https://zenodo.org/records/24915629) 原条目在本次访问中未能读取，保留 NEEDS-VERIFICATION。没有据二手摘要把它们用于推导。

## 五　复现与文件范围

下载完整 ZIP 并解压，在主目录以 Python 3 运行下列命令。实际日志生成环境为 Python 3.12.16，只用标准库，启用断言。

~~~bash
sha256sum -c SHA256SUMS
python3 verification/reproduce.py
~~~

- 01、02、03 为主文，03b、03c 为压力测试。03a 是中途保存的均方引理，已完整并入 03，压缩包只保留合并稿。
- inputs 保存原始任务 ZIP。verification/input_hashes.log 是外层与 Gemini 审计内层两套清单的实际验证日志。原任务包不含 P1 全套上游依赖。
- budget.py、layers.py 及日志给出精确预算与连续层区间。identities.py 及日志检查有限的最大公因数分组、反射同余、除数检测归一化和局部关系计数。reproduce.py 已重跑三份脚本并逐字比较日志。
- 有限检查不处理无穷极限，纸面证明依靠正文的分析估计。没有随机抽样、未执行证书或声称检验全部充分大的整数。

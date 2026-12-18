# AMR-P07 — N160–N194 代表性历史回测与 U 类增量

2026-12-16 · RETROSPECTIVE / SELECTED ROUTES。P01 的 P/A/S/OUT 不变，P02–P06 的预测与历史评分不回填。只做档案回测，不新增数学证明，不重新验证外部论文、Lean 或数值证书。本轮读取主要原稿的定义、关键公式和末尾决策，部分只读头尾；并非逐号全覆盖。严格区分最终二元 Goldbach、固定宏观奇因子质量、N173 P_+、N188A 交叉重叠。

## 1. 新增历史对照

|路线|冻结框架回顾标签|具体缺口与限制|
|---|---|---|
|N160 fixed-power odd|P（同目标子问题）|经典 PNT/BV 计算真实双标记 prime–triple 的 Type I；余有符号 TII 的下界，足以推出固定宏观奇因子正质量。不是 Goldbach 证明。|
|N162 fixed odd|P（同一子问题）|单标记均方消掉较小 d；余 R_t 单侧下界，或 E_Y^+ 聚合节省。不同参数行不能混用，第三行继承待审谱输入。|
|N167|S/P 相邻|长 Ramanujan 中心与加权碰撞能量；互补弧的实际加权平方范数仍无所需上界。未把加权范数当无权 Parseval。|
|N171|P（模型）|全部固定半水平以下可逆类及亚幂粗糙度仍兼容奇偶偏置，模型随 H 变，非真实素数，不能推广至固定幂粗糙。|
|N172-CAP|P 相邻|短 Selberg 权的固定幂粗糙合数容量（原稿声称 <.878）；仍缺足够质量且指定奇偶的真实代理或直接奇质量。|
|N177|OUT/P 相邻|完全乘性重标记隔离目标素数；不利符号赋值能使所有素数边相容，圈打包容量被合数边限制。非真 Liouville。|
|N178|OUT/P 相邻|真实素数图八圈正质量，但同分量左符号恒定，圈乘积不恢复绝对方向；剩真正的双标记加权 Liouville 单侧缺口。|
|N182|OUT/P 相邻|固定 prime window 的乘法扩张密度趋零，固定密度 inverse 接口不能直接用；需相对尺度的 signed prime-row。|
|N184|OUT/S 相邻|锚点/零角增广和普通全局秩不能给出真实分量的符号收缩。非零角的实际算术输入仍缺。|
|N186|OUT/P 相邻|GRH 与下筛支持的实际 composite-only folded rank；粗糙合数可覆盖全部指定折叠类，秩不区分素/合。非一般张量工具反证。|
|N190|OUT/P 相邻|大元组全坐标粗筛不满足 L2 预算，两坐标权预算可行，但加权 mixed hit 与原未知 overlap 可比。|
|N191|OUT|双部线性检测器和 exact unfolded joint histogram 恢复的有限代数，不能推出真正正重叠；不适用于 folded 或仅单张直方图。|
|N192A|OUT|精确整数单模数边缘蕴含矩消失及小素幂约束，分数代理与二值解分离；不排除其他合数替代，不推出真实交叉下界。|
|N194|OUT/A/P 相邻|大模近重叠可由非零移位解释，缺精确对角的末端模数或新算术耦合。不是普通 A 的已证等价，也非 Goldbach 反例。|

## 2. U21 子目标绕行

P06 U21 为逃逸质量与固定宏观剖面桥梁。N159 的 Taylor 条件输入即便有效，也不能提供固定幂次的三素因子质量。N160 §1–5 直接取 p1∈(H^.01,H^.02], p2∈(H^.025,H^.05]，J=(H/4,H/2]，G(k) 计 H-k=p1 p2 q（q 真素数）。原稿计算

    (L/(SH)) sum_{k∈J} Λ(k)G(k)=κ_*+(L/(SH))TII+o(1),
    κ_*=(1/4)∫_.01^.02 ∫_.025^.05 dx dy/[xy(1-x-y)]
       ∈(.126509252871157,.126509252871158).

严格 liminf L TII/(SH)>−κ_* 足以给出 ≫SH/L² 个真 prime–triple。高素数幂可删除；各因子都大于固定幂次。不调用 Taylor QRH/RE 输入。N162 第一行以 Macro-short 保持同一标记区间并缩减余项，另两行是更窄子集、不同依赖。未重新独立证明 N160/N162；继承 PAPER-SELF 证据等级。

裁决：U21 = RESOLVED-BYPASS（仅 fixed-macro odd witness 子目标，PAPER-SELF）。原本必须从逃逸质量转移的想法已不再必要，直接同子目标的正性充分条件回到 P 型真实固定靶的有符号 Type-II。未证明 Type-II 或原转移估计。这个见证只排除 N158 的特定 opposite-parity model，不保证 PP，也不保证 N195 的具体区间见证或 N173 P_+（权重不同）。因此不把该子目标绕行计为主目标闭合，U20/U22 仍 OPEN。

## 3. 新增 U 条目

U23（N177/N178/N184）：乘性标号/图分量的绝对符号锚。圈闭合和秩对分量整体符号不敏感；真素数边具有左端符号常量。需要真实带符号分量质量或独立锚定机制。OPEN（P/S 候选，原图论机制适用域明确）。

U24（N182）：稀疏 prime window 的相对尺度与固定密度逆定理接口。固定窗的所有乘法扩张仍落于含窗内素因子的集合，密度上界为窗素数倒数和 O(1/log H)。固定阈值逆定理不能提供相对 o(q_H)；需相对逆机制或替代算术变换。OPEN（P 邻接，不直接标 A）。

U25（N193/N194）：局部近重叠与精确对角之间的定量识别。N194 将大模近重叠中非零移位解释出来，未给出末端精确对角所需的量。OPEN（A/P 邻接）；不能由当前框架断定与普通平均反例传播等价。

N186/N192A 的新代数诊断保留为辅助结果，不为每一代理模型另开 U；它们未证明独立根本障碍。N190 的全坐标预算问题登记为 U03 相邻的具体技术缺陷；两坐标权可行但与原 overlap 可比，不能单独结案。U01–20、U22 按 P06 原状态。统计：累计 25 条；6 项原目标层面的旧绕行结案，1 项子目标层面的新绕行结案（U21），18 项仍 OPEN；若只统计主目标级结案，则 19 项未获主目标级结案。0 项已严格证明独立根本障碍。不是盲测准确率，也不表示三类核心等价。

## 4. 实际读取与限制

- AMR_P01_frozen_prediction_protocol.md；AMR_P06_N155_N228_selected_backtest.md。
- N160_fixed_power_odd_type_I.md，主要 §1–5；N162_fixed_odd_reduction.md，原稿主要式 (1)–(2)、末节；N167_weighted_center.md，结论与末节。
- N171_all_moduli_barrier.md，头尾；N172_fixed_power_capacity_transfer.md，头尾。
- N177_multiplicative_label_obstruction.md；N178_prime_cycles.md；N182_relative_inverse_and_dilation_barrier.md；N184_anchored_incidence_and_component_rigidity.md；N186_composite_only_folded_rank.md；N190_maynard_support_budget_and_pair_weight.md；N191_bipartite_detector_and_cyclotomic_recovery.md；N192A_integer_marginal_rigidity.md；N194_large_modulus_off_diagonal_dispersion.md：实际读取原稿，输出主要保留头尾，不声称逐式复审。

本轮实际分页清点 Library 最近文件，定位 N196–219 及 N224/226 等尚未详细读取者；后续按原稿补查。N160–194 其他分支仍未逐条评分；无新外部检索（本轮历史档案任务）。冻结 P/A/S，保留所有旧评分与证据边界。

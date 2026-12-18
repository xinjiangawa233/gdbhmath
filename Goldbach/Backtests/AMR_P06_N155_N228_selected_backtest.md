# AMR-P06 — N155–N228 代表性路线回测

2026-12-16。RETROSPECTIVE / SELECTED ROUTES。P01 冻结 P/A/S/OUT 不变；P02–P05 评分不回填。仅历史记录对照，不新做数学证明、独立复审、Lean 或外部文献更新。范围并非 N155–228 逐号全覆盖。主目标仍是至多 Dirichlet GRH 下所有充分大 n 的二元 Goldbach；N116、N195、N222 各自目标不能混同。

## 1. 实际路线对照

|路线|回测标签|原稿支持的结论与限制|
|---|---|---|
|N156|P 相邻，正向辅助|固定宏观剖面源的截断 Möbius 行消去 (A)/(B)，排除 N154 的特定 rank-one lift，不排除任意壳内耦合。|
|N158|P（模型）|canonical d，h=(-1)^(k-1)，M=(1-h(x)h(y))d⊗d，M(P,P)=0；满足规定 unsigned inequalities 和 N156 rows，但不强制 N154 精确独立 rough totals/pushforward。|
|N159|OUT，U21|外部条件性 Omega=27 质量逃逸固定宏观地板，不能替代 compact odd mass。模型兼容不是真实算术反例。|
|N173|P|真实标记的 rough reflected Chowla 接口与联合除数统计；继承待审 N172-CAP。未得 prime–odd-composite 正下界。|
|N195|A/S/P 相邻，U22|外部 Li Lemmas 3–7 条件适配，compact triple witness；V_B(.01,.97)<625/320252 的严格 limsup 充分推出 N173 P_+ 正下界（不是 N116 或 PP）。真实中心化行的非对角未控制。|
|N210–211|P/S 相邻（检索片段）|双 rough squarefree parity kernel、低行任意 dual 未解决；高行 spectral annihilation 不给低行界。不得把 signed short mean 与 squared correlation 等同。|
|N220–221|P（模型）|固定 canonical coupling、有限地板边际校正及单符号指数观测；N221 中心响应迭代极限差 1/18750。未保全全部算术或 N154/N157 约束，非阈值反例。|
|N222|P|固定阶标记的半水平以下单符号消去；具体超半水平标记 Q(H,rho)，待证。其消失仅排除某些模型，不足以直接完成 Goldbach。|
|N223、225、227|P（检索片段）|固定靶模数频谱、primitive quadratic reduction、真实无符号质量；不提供所需 signed cancellation。|
|N228|A/P|实际 rough Möbius global relative U2 与混合加法均方（原稿条件性）；权重冻结于 H，r=H 仍可异常。改符号模型保真实 support 及能量极限，不保真 Möbius 或 GRH 角色和。|

## 2. U 类状态

U20（联合因子剖面）保持 OPEN。N156 排除特定 rank-one lift 是直接的局部成果；N158 证明另一种 canonical 奇偶耦合满足新增约束并无 PP。N222 找到一个明确的 parity-sensitive detector，但尚未证明所需 Q 消失，且即便消失也不够排除所有模型或推出原目标。不把这些局部进展升级成整体结案；不通过另一个无直接连接的残差名称强行销账。

U21（新增，N159）：固定宏观剖面测试的逃逸质量与跨尺度耦合。OPEN。外部 Omega=27 结论即便成立，所用 26 个小因子指数趋零，故其归一化质量不在固定 compact support 内。需要真正固定幂次的奇因子质量或能联系两扇区的算术机制。N195 提供具体 compact triple witness 的条件充分接口，但目标方差尚未证明，且 Li 依赖待核。候选绕行，不结案。

U22（新增，N195/N210）：compact triple witness 的 cofactor 中心化行范数与低行任意 dual 的独立估计。OPEN（P/S 候选）。不能由全局平均能量或高行消去直接推出；也未严格归约为冻结 P/A/S 中的某一项。与 U21 有依赖关系，不宣称是第二个根本墙。N195 不能被误报为直接 Goldbach 充分条件。

U01–U19 状态沿用 P05；U18 的原绝对消失命题仍 OPEN，绕行结案仅指原主目标。累计 22 条登记、6 个历史绕行结案、16 OPEN、0 个严格确认独立核心。本轮无新增整体结案；数目是管理登记，不是独立障碍数量或预测准确率。

## 3. 最清晰的新证据：N222 → N228

N222 实际检测量 Q(H,rho)=rho L²/(S H) sum_{m+t=H, gcd(m,H)=1, m,t H^rho-rough} mu(t) times # {p|m, q|m: p in [H^.30,H^.31], q in [H^.33,H^.34] prime}。标记的联合模数 pq 在 H^.63–.65，超出半水平单符号引理的适用范围。N228 冻结 a,b 权于 H，令 Q_add(r) 为相应卷积，原稿给 lim_H S(H)²/H sum_r |Q_add(r)|² = C4 rho² W_rho(1)² D(1/rho-1)²，后者 rho→0 为零。没有 Q_add(H) 点值或沿重新计算的六次幂稀疏靶的平均结论。N228 的实际支撑改符号构造证明全局 U2 接口本身不足，不是真 Möbius 反例。回测上这是 A/P 同时出现的具体链条，不是 A=P 的证明。

## 4. 来源与读取范围

实际读取的主要文件：
- AMR_P05_N_series_bypass.md，检索结案段；
- N156_macro_profile_signed_rows.md，头尾；N158_canonical_parity_model.md，头尾；N159_omega27_escaping_mass.md，头尾；
- N173_joint_divisors_and_rough_chowla.md，L1–90 部分；N195_cofactor_projection_compact_triple_transfer.md，原稿主要定义、条件与结论（输出部分截断）；
- N221_growing_layer_canonical_obstruction.md，定义及结论；N222_multimark_and_canonical_separator.md，头尾；N228_relative_U2_rough_mobius.md，头尾；
- N155、N210–211、N220、N223、N225、N227：检索摘录，低证据覆盖。N159 报告 N156/N158 后续独立 AI 复审状态，本轮未重开该审计原件，不独立升级其裁决。

下一阶段：检索未覆盖的 N160–194、N196–219、N224–227 等原稿和较新记录；重点核对 N195 的真实低行残差与 U21/U22 的具体绕行桥梁。不是新增数学路线；不优化模型参数。不得将本报告当作全 N 系列回测完成。

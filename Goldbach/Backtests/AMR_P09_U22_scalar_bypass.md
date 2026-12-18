# AMR-P09 — U22 的同见证标量绕行及 N202–211 补查

2026-12-16. RETROSPECTIVE + PAPER-SELF（本轮独立写出的直接 Type-I 归约，待复审）。冻结 P01 的 P/A/S/OUT；不回填历史预测、不报盲测命中。主目标 2n^6=p+q 仍 OPEN。

## 1. 历史补查

实际重新读取 P01、P04–P08、N195、N202、N210、N211，另读 N203–206 的头尾与关键结论（不是逐式独立复审）。

|路线|回顾分类|实际证据边界|
|---|---|---|
|N202|P/S 邻接|高行等价于粗糙平方自由真实互补核的平方范数；保留原参考，未控制带权非对角。|
|N203|P/S 邻接|任意有界、与 r 无关的短除数标记消去，稀疏素数窗删除；不含常数标记、不允许任意 r 权。|
|N204|P/S 邻接|结构化联合标记 Gram 与原始平方中的公因子删除；无标记 primitive 双仿射相关仍未知。|
|N205|P/S 邻接|真实 invisible semiprime 分量范数下界，否定仅靠短标记的通用有界重构；不下界总方差。|
|N206|辅助/P 邻接|优势素因子和 balanced 层承担 log 2 与 1-log 2 的有符号补偿；是行第一矩，非方差分额。纠正混合协方差的潜在同义反复。|
|N210|P/S 邻接|低行双粗糙平方自由核及任意行对偶目标；指出 CLAR-14 E1 的短均值平方与绝对相关平方等同无效；不判其算术结论为假。|
|N211|S 邻接|H^.8 到 H^.97 的有理频率局部投影能量 O(H^(-.01+o(1)))，不是剩余投影估计，不覆盖低行。|

## 2. U22 同一 compact B 的直接标量绕行（新纸面归约）

保留 N195 的三个固定因子窗、中心掩码、非负 B(x)=log x 乘三个 bump；H=2n^6, L=log H, S=S(H), h_H=H^-1 sum B(x) -> h >=125/2714。Q_B=(HS)^-1 sum_x B(x) theta(H-x)。N195 §1 给 Q_B <= (5 log 2+o(1)) P_+，依赖 N172-CAP 归一化。以下直接处理同一个 Q_B，不使用 Li 投影定理及 N199–N211 的余因子方差。

令 a,b 为原前两素因子窗，G_ab(x) 为 N198/N205 的 log x/log(x/(ab)) 乘三个 bump 和中央掩码；有界且一致 BV O(1)。J_ab=int G_ab(x) dx。Q'=H^.4994，D_ab=floor(Q'/(ab)) >> H^.0004。令

 L_ab(v)=-sum_{d|v,d<=D_ab} mu(d)log d,
 R_ab(v)=-sum_{d|v,d>D_ab} mu(d)log d.

Lambda=L_ab+R_ab 为精确恒等式。原 Q_B 的 theta(v) 可换成 Lambda(v)：在 v<=H/(ab) 的高次素幂数 O(sqrt(H/(ab)) log H)，以 O(L²) 权重界，总误差 /H 为 O(H^(-.2505) L^O(1))（粗略 sum_{a,b}(ab)^-1/2 <= O(H^.2495)）。原 k=H-abv 为中央真正素数。若 (ab,H)>1 则 k 不可能是该中央素数，故只需 (ab,H)=1。

Type-I 贡献为

 -(HS)^-1 sum_{a,b} sum_{d<=D_ab} mu(d)log d sum_{k=H mod abd} theta(k) G_ab(H-k).

若 (d,H)>1 则内和为零（中央素数不可能是 H 的素因子）。在 Dirichlet GRH 下，单位 AP 的加权素数和等于 J_ab/phi(abd)+O(H^.5 L^C)，由标准 GRH theta AP 及 BV 分部求和。三元组数 <= Q' sum_ab 1/(ab) = O(Q')；绝对汇总除以 H 后为 O(H^(-.0006) L^O(1))。无须余因子行 occupancy 或大筛。

一致地 phi(abd)=ab phi(d)(1+O(1/a+1/b))，包括 d 与 a,b 共享因子时。替换误差因 sum_{d<=D}|mu(d)|log d/phi(d) << L² 及 a>=H^.011、b>=H^.26 而为 o(1)。N202 §4 的受限 Mertens 卷积（只取 E={p:p|H}，不用其 row occupancy）给

 -sum_{d<=D_ab,(d,H)=1} mu(d)log d/phi(d)=S(H)+O_J(L^-J),

因为 Euler 积 K_E=prod_{p|H} p/(p-1) prod_{p not|H}(1-1/(p-1)^2)=S(H)。uniform D_ab >> H^.0004；固定幂次下 PNT 误差可任意对数节省。故短项 = H^-1 sum_{a,b,(ab,H)=1} J_ab/(ab)+o(1)=h_H+o(1)。最后等号是逐 ab 在 v 的固定幂窗的 PNT/BV，汇总误差由 sum 1/(ab)=O(1) 控制；漏掉 a,b|H 的倒数质量 o(1)。

因此

 Q_B=h_H+T_B+o(1),
 T_B=(HS)^-1 sum_{a,b,(ab,H)=1} sum_v theta(H-abv) G_ab(abv) R_ab(v).

严格 liminf T_B > -125/2714 即足以得到同一个 Q_B>c>0 的最终统一下界（严格 liminf 与 h 的实际值比较亦可）。然后沿用 N195 §1 的原 P_+ 转移，在 N172-CAP 归一化有效的前提下推出 liminf P_+>0。该余项是固定靶、实际权重的带符号算术交叉和；P 型子目标，未证明其所需下界。其 modulus abd>Q'，不能用前述逐模 GRH 总和再消掉。它不是 N116 的 .007437119444172 目标，也不是原 variance .0019 的证明。

## 3. 裁决及统计

U22: RESOLVED-BYPASS（子目标/同一 Q_B，PAPER-SELF，待独立复审），原 variance 和任意 row-dual 估计仍 OPEN。此处不是证明 U22 方差与 P 等价，而是用具体替代充分接口消除其在同一见证任务中的必要性。若复审发现不可修复错误则撤回本次升级。U01–U21、U23–U26 不改。26 登记，9 管理结案（6 主目标+3 子目标），17 OPEN；主目标级未结案仍为 20。0 个严格确认独立根本墙，不表示不存在独立墙。PAS 定义冻结。N202–211 原稿已覆盖关键内容（N203–206 未逐式复审）；其他 N 系列分支未全查。没有新外部检索（内部历史整理及经典输入的直接应用），没有 Lean 或独立复审，不宣称新数论突破或优先权。

## 4. 来源索引

- AMR_P01_frozen_prediction_protocol.md；P08；P04；P05；P06；P07。
- N195；N202；N203；N204；N205；N206；N210；N211。

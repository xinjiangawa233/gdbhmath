# 从六次幂哥德巴赫到联合信息｜研究选集

[外部依赖与复核范围](DEPENDENCIES.md) · [历史回测](Backtests/) · [P1 逐格复算](P1/ledger/README.md) · [R22 证明](R22/)

研究整理与提交 · [@xinjiangawa233](https://github.com/xinjiangawa233) · AI 辅助推导、编程与复核 · [逐篇索引](INDEX.md)

署名仅指本选集的整理和提交。引用的论文、上游证明与复审材料归各自贡献者。

这里追问两个问题。对充分大的整数 n，怎样保证 2n⁶ 是两个素数之和？一份估计即使对许多统计量都很准确，是否仍漏掉了决定某个固定目标的相关性？第一个问题仍然开放。第二个问题可以拆成有限模型、真实算术和证明接口，分别复核。

本文为研究选集索引。原稿的条件、版本与未决项以各篇正文为准。部分中间稿和外部依赖未收齐。相同编号的不同稿件按文件名区分。文中历史检索和审稿状态沿用原稿，未重新核对外部来源。项目内部复算不等于同行评审。

## 先选一个问题

| 读者的问题 | 建议顺序 | 最值得检查的地方 |
|---|---|---|
| 多张统计表能精确匹配，能否直接取整？ | [分数匹配](Rows/N191A_simultaneous_marginals.md) → [整数刚性](Rows/N192A_integer_marginal_rigidity.md) | 首篇的取整允许多大偏差？第二篇哪些约束必须精确？不要把两种精度混用 |
| 奇偶模型能否伪装成真实算术？ | [Models](Models) 中 N155 → N158 → N159 parity transfer → N160 fixed power | 区分连续模型中的消去与真实整数行上的误差。另一对 N159 omega27 和 N160 stripped rows 单独读 |
| 控制对角项后还缺什么？ | [Rows](Rows) 中 N194 → N195 → N196 | 检查大模数重叠、三素数见证与非对角和之间还需要的估计 |
| 联合标记数量增加能否发现缺失信息？ | [Marks](Marks) 中 N218、N219、N221、N222 | N218 为条件估计，N219 给有限模型，N221 涉及连续模型。核对 N222 分离量超出了哪个预算 |
| 为什么均匀性估计不直接给固定目标？ | [绝对质量](Marks/N227_sparse_uniformity_and_absolute_mass.md) → [相对 U²](Marks/N228_relative_U2_rough_mobius.md) | 区分平均控制、稀疏支撑与指定位置的有符号抵消 |
| 如何审核一条判为不可达的路线？ | [AMR 入门](AMR/README.md) → [机制比较](AMR/Wall_mechanism_comparison.md) → [联合信息](AMR/Goldbach_joint_information_wall_notes.md) | 先检查原路线是否还有未登记信息。P78–81 作为待审扩展，依赖 PAS v3 等前稿，完整 I1 未解决 |

## 可单独复用的两项 Lean 声明

- [三次短区间刚性](Lean/CubicShortIntervalRigidity.lean)。固定三次整数多项式，区间起点至少为常数乘以区间长度加一的三次方时，三项多项式值之和相等迫使两组三元组仅差排列。
- [四次幂平方和切片](Lean/QuarticSquareSlice.lean)。对取自 A 的两组三元组，同时要求四次幂和相等、平方和差固定为 h，计数上界为常数乘以 M 的任意小正次幂和集合大小的三次方。

两份源码依赖 Mathlib。本次未编译，未锁定工具链。请复核对应声明及公理输出。四次幂源码沿用原文件的 [Apache-2.0](Lean/Apache-2.0.txt) 标注，保留上游改编说明。

## P1 的三个预算项

[原始接口](P1/01_scope.md) · [闭合推导](P1/N114.md) · [复审](P1/02_proof_audit.md) · [计算边界](P1/04_verdict.md)

固定 N27 样条方案 A。外围 0.179471294496914，低层十格 0.126620972，高层 55 格 0.190189173781。总上界 0.496281440277914，比阈值 0.499707469 低 0.003426028722086。此结论继承原计算环境假设，只覆盖指定 P1 子问题。[逐格复算目录](P1/ledger/README.md)提供合计所需的输入。完整底层计算包未收录。

## 本次复现

在本目录运行 `python3 P1/budget.py` 检查精确加法及一处向上取整。运行 `python3 AMR/examples/overlap.py` 检查四格模型。[Checks](Checks) 下脚本可逐个运行，部分依赖 SymPy，同名 .log 保存本次输出。N219 完成 570 项有理检查，N222 完成 34 项组合与 4 项指数检查，N227 为有限诊断，N228 完成 2498 项检查。P78–81 四个脚本也已运行。有限测试不能证明渐近估计。

## 与 gdbhmath 对读

- [小模数统计与修改行数](https://github.com/fchvvjchvccj-cmyk/gdbhmath/blob/main/docs/assets/PRIME-ENDPOINT-EDITS.md) 对读 N191A、N192A，比较保留哪些计数。
- [筛后补数与奇偶](https://github.com/fchvvjchvccj-cmyk/gdbhmath/blob/main/docs/assets/ROUGH-PARITY.md) 对读 N219、N222，比较标记可见的因子信息。

这些是主题关联，不代表命题等价。欢迎用 [复审模板](AMR/REVIEW.md) 指明某个遗漏条件及其影响。

## CAD 专题

[八篇阅读顺序、原稿定位和未决问题](CAD/README.md) · 从反射扰动到真实支撑与前缀对偶。

## 前置研究

- [六次幂反射的证明链与剩余缺口](Sextic/README.md)
- [PAS 原稿、版本依赖和复核地图](PAS/README.md)


[CAD 原稿选编与公式定位 · 第 291–296 轮](CAD/source/README.md)

[P1 方案 B 备用档案](P1/variant-B/README.md)保留更高余量的候选计算，正式引用仍以方案 A 为准。

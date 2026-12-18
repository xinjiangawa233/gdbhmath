# 研究依赖与复核范围

[导读](README.md) · [逐篇索引](INDEX.md) · 整理与提交 @xinjiangawa233

本选集区分项目推导、计算记录和外部输入。以下链接用于定位命题。外部作者的原始资料、许可和结论以各自来源为准。引用不代表上游作者认可这里的推导。稿件中“通过”仅指各稿明确列出的范围。

## 按问题查依赖

| 研究问题 | 使用的输入 | 本目录可检查什么 |
|---|---|---|
| P1 方案 A 是否低于阈值 | Wren Aquila [Hexagon 2612.00985v1](https://hexagonmath.org/pdf/2612.00985v1) §9.2，版本按[原审计记录](P1/01_scope.md)。项目采用 N27 样条及 N90、N114、N89、N83、N103 的数值界 | [逐格账本](P1/ledger/)复算已给界的合计。没有从论文定义重建全部积分 |
| R22 相对算子范数 | [研究台冻结任务](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/4f7694897395da0c0aa889d5c77f978c5665429d/research/problems/goldbach/routes/liouville-dilation/tasks/L-goldbach-chowla-relative-unlinked-operator-norm.json)及稿内引用的 Mathlib 接口 | [项目纸面证明](R22/goldbach_stage4_R22_unlinked_norm.md)、[待攻击点](R22/R22_relative_unlinked_operator_norm_review.md)、[另行复核与替代证明](R22/R22_relative_unlinked_operator_norm_lean_handoff.md)。该引理本身不使用 GRH，未在此完成 Lean 编译 |
| 联合标记与固定目标 | N220 的算术上界用二维上界筛。N223 用 Dirichlet GRH、特征显式公式和一维上界筛。N224 继承 N223 的条件。N225 的相应归约用上界筛、Mertens 与 Brun–Titchmarsh，N226 再用固定维筛基本引理 | [N218–228](Marks/)依次区分模型构造、算术归约和真实抵消。不能从有限检查推出 N222 的真实分离量已获控制 |
| AMR 历史回测 | [P01 冻结规则](PAS/AMR_P01_frozen_prediction_protocol.md)、各稿末尾列出的历史稿件。部分原稿未随选集分发 | [P06–09](Backtests/)是选择性回顾。P09 还含一项纸面归约。未用作独立盲测，不能据此声称零误杀 |
| CAD 反射扰动 | [《成果路线审查》291–296 轮](CAD/source/README.md)，单独列明来源与收录范围 | [复审和衍生稿](CAD/README.md)仅在各自假设下讨论，不把代理见证当作真实素数反例 |

## 复核顺序

先固定原命题版本和量词，再看本稿新增步骤，最后运行有限检查。若找不到上游证明或版本不一致，请在[复审表](AMR/REVIEW.md)写明缺失的命题和受影响的结论。保留该路线，直到证据补齐。

本批没有附带其他作者的整包研究资料。所列外部链接沿用原稿，本次归档没有逐一重审原论文。部分脚本需要 SymPy。执行时请保留 Python 断言。

## P1 备选链

[方案 B](P1/variant-B/README.md)沿用 A 的外部命题、样条及低层输入。新增依赖为 N111 的 35 格和 N114 的纯整数细表，仍须独立核验。

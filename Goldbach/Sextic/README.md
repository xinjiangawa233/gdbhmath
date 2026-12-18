# 六次幂反射｜从连续矩到逐点算术

[选集导读](../README.md) · [逐篇索引](../INDEX.md) · 研究整理 @xinjiangawa233

目标是对每个充分大的整数 n 证明 2n⁶ 可以写成两个素数之和。**逐点目标仍开放。** 以下为按研究问题整理的历史稿件，假设和证明状态沿用各稿。早稿中的进度描述只对应写作当日。

## 如何从 P1 走到 N116

1. 读 [N20 局部化](sextic_goldbach_N20_spline_localization.md) 与 [复核](N20_spline_independent_audit.md)，再读 [N22 连续矩](sextic_goldbach_N22_exact_profile_moments.md)。先分清权重在整数行上的截取与连续因子列表上的积分。
2. 对照 [P1 预算复核](../P1/04_verdict.md) 和 [N115 接口](01_interface.md)。一个子预算满足阈值，只完成了联合正性所需的一部分。
3. [N116 算术归约](02_arithmetic_reduction.md) 给出待控量。[完整稿 03](03_new_lemma_or_obstruction.md) 含中间稿 03a 的两节。再看 [临界分母](03b_obstruction.md) 与 [同模数测试](03c_same_modulus.md)，区分平均估计和指定频率的控制。
4. [阶段裁决](04_verdict.md) 列明 0.007437119444172 这一门槛尚未跨过。[主特征与短弧能量](sextic_spectrum.md) 是后续的条件性分析。

## 为什么要保留符号

[固定偶层](N140_fixed_even_layer_boundary.md) → [增长层](sextic_growing_layers.md) → [高层截断](sextic_443.md) → [中间带](sextic_443_middle_band_report.md)。固定层的估计不自动随层数增长而一致。4.43 是原稿的截断参数，不是对逐点目标的误差上界。

配合 [最大素因子归约](sextic_balanced.md) 和 [条件复核](balanced_review.md)，再看 [标记一阶矩](marked_first_moment.md) 与 [真实行转移复核](marked_first_moment_transfer_audit.md)。连续模型中绝对质量不消失，不能单凭这一点断言真实素数行上也有相同下界。复核的第 5 节列出仍需控制的残差。后续见 [奇偶耦合](../Models/N158_canonical_parity_model.md)。

本文集没有收齐所有前置论文、外部定理和程序。独立复核指原档案中的复核过程，不表示期刊审稿或本次重新验算。

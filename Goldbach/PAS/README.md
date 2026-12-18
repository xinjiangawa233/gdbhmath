# PAS｜哪些信息能放在同一个模型里？

[AMR 入门](../AMR/README.md) · [逐篇索引](../INDEX.md) · 研究整理 @xinjiangawa233

P、A、S 分别记录筛与位置、解析与零点、谱与自守输入。两个方法各有一个反例，并不能证明合用后仍有反例。复核的关键是同一个对象能否满足所有报告的精度、量词和误差约束。

## 先选版本，再看复核

| 问题 | 原稿 | 对照阅读 |
|---|---|---|
| 怎样事先声明判据？ | [P01 初版](AMR_P01_frozen_prediction_protocol.md) | [P20 修订提案](AMR_P01_v2_P20_amendment_2026-12-16.md) 只作前瞻讨论，不重算旧评分 |
| 固定目标的观测范围是什么？ | [早期方向判据](AMR_PAS_joint_global.md)、[v2](AMR_PAS_joint_global_v2.md) | 先核对允许的操作与误差传播 |
| 非互素余类及跨尺度约束如何处理？ | [v3](AMR_PAS_joint_global_v3.md)、[v4](AMR_PAS_joint_global_v4.md) | PHY38、39 核对继承条件 |
| 反射配对和校准如何改变判据？ | [v5](AMR_PAS_joint_global_v5.md)、[v6](AMR_PAS_joint_global_v6.md) | PHY40 复核两版核心接口 |
| 中央双线性观测能否准入？ | [v7](AMR_PAS_joint_global_v7.md) | PHY41 检查离散度估计的范围 |

各版本保留原假设。引用 v3 的结论时，应按 v3 的对象、权重和误差核对。不能无证明拼接各版本的准入清单。

## 两条应用路线

- PHY42–44 分别讨论 Fourier 限制与转移、图计数与线性形式、Dirichlet 多项式长时间均值。请逐条核对推理是否引入了原观测之外的信息。
- P74、P75、P77 对应条件性二阶矩、真实四阶矩接口、短支撑混合谱矩。再读 [P78](../AMR/AMR_P78_full_window.md) 与 [P79](../AMR/AMR_P79_review_and_I1.md)，检查支撑扩展后哪些条件仍然需要补证。

在本目录依次运行 `python3 AMR_P74_check.py`、`python3 AMR_P75_check.py`、`python3 AMR_P77_check.py`。P74 需要同目录注册表。脚本仅检查有限恒等式和样例，不验证 GRH、渐近界或整个封闭定理。

**排除边界**　若无法证明待审路线完全落入相应信息范围，保留路线。代理类的见证不能用于断言所有现有数学方法均不可行。

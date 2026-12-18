# R22 — 冻结 RelativeUnlinkedOperatorNorm 的纸面证明

2026-12-06。目标仍是 Dirichlet GRH 下逐点六次幂 Goldbach；本节点的证明不使用 GRH。R22 是当前路线的审计轮次，不是新路线。结论：PASS-PAPER-CANDIDATE，尚未独立复审或 Lean 编译。

## 0. 证据与接口

冻结 JSON： https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/4f7694897395da0c0aa889d5c77f978c5665429d/research/problems/goldbach/routes/liouville-dilation/tasks/L-goldbach-chowla-relative-unlinked-operator-norm.json

依据网页可读声明（未核验原始字节哈希）。参考：Lichtman, arXiv:2611.28392v1, §11, (11.7), (11.9)–(11.11), https://arxiv.org/html/2611.28392v1 ；Lü–Wang–Wu, arXiv:2610.20242v1, §4.4, (4.42)–(4.46), https://arxiv.org/html/2610.20242v1 。工作稿将 Lichtman (11.12) 指为 unlinked norm 有编号偏差，v1 实为 (11.11)。以下重写估计，以冻结定义为准，不以原论文主定理为假设。

记 L=log H, P=exp(L^(ε/8)), τ(w)=w1+r_tilde w2。冻结状态空间 W_good × A_d，计数测度。矩阵行 (w,b)，列 (w',a)，元素为 η(b/Y)η(a/Y) sqrt(m(b)m(a)) ψ(u/Y) ∫_{minor} e(θ(u−b+a))dθ，u=−det(w,w')/d，额外要求 gcd(a,b)=1；m(a)=1/[V∏_{p|a}(p+1)]。目标范数 ≤ C (L^(−A0)+Y^(−1/10))(1+log Y)。常数依赖 ε,A0,k,η,ψ，统一于其余全部冻结参数。

## 1. 格点块归约

冻结 d 为平方自由数，因为其素数来自不交区间中的集合。每个 w 为本原整数向量，且 d|det(w,v_d)，v_d 亦本原，故对每个 p|d，w 与 v_d 在 F_p² 中同一非零方向。任意非空块中的锚 w* 也如此；取 det(w*, z*)=1 的整数补基。公共方向格为 Λ_d=Z w*+Z d z*，指标 d。所有 det(w,w')/d 均为整数。

冻结位置有 1/s≤τ(w)≤16/s，s∈[1,16]。将 w2/τ(w) 分成长度 dY 的区间。差值恒等于 det(w,w')/[τ(w)τ(w')]；核支撑 |det|≤5dY，故块邻接度绝对有界。固定一对相邻非空块，锚 w* 取自其并集。写 w=h w*+ℓ d z*，则 |ℓ|≪Y（用上面差值恒等式及两块间距），且 τ(w)/τ(w*)=h+ℓα∈[1/16,16]，α=d τ(z*)/τ(w*)。Bezout 补基可取 z*=(-gcdB,gcdA)，故冻结 good-state 第一测试即 ||jα||>Y^(−7/10), 1≤j≤floor(Y^(1/5))。

格 Γ={(ℓ/Y,h+ℓα):h,ℓ∈Z} 的协体积为 1/Y。若非零向量长 <Y^(−4/5)，则 |ℓ|<Y^(1/5)；ℓ=0 时 |h|≥1，ℓ≠0 时第二坐标违反 good-state。故最短长度 λ≥Y^(−4/5)。Minkowski 得 λ≪Y^(−1/2)。最短向量本原，完成格基后将另一向量沿第一向量约化，后者长度 ≪1/(Yλ)，因为其垂直分量为 1/(Yλ)。固定大小区域的整数基坐标盒可取 A'≍1/λ, B'≍Yλ，AB≍Y，充分大 Y 时两者在 [Y^(1/10),Y^(9/10)]。选择正定向基矩阵 B_d（行列式 d），有 det(w,w')/d=det(x,y)。端点剪切、原始坐标界、good-state 与本原性均保留为投影；未要求扩大后的点也 good。

## 2. 归一化及扩大算子

活性素数区间为 (exp T,exp 2T]，T≥L^(ε/8)，上端 <H（由 B 的界）；Mertens 素数倒数估计给未剔除质量 log 2+o(1)，剔除 p|H 的损失 ≤ (L/log 2)/P=o(1)。因此 V_j≍1，V≍_k1 统一。a∈A_d⊂[Y,4Y]，m(a)≤C_k/a≤C_k/Y。写 sqrt(m(a)m(b))=Y^(−1)sqrt(Ym(a))sqrt(Ym(b))。η 与两平方根均是有界端点乘子。

暂时允许 gcd(a,b)>1，将两个位置盒和整数乘积变量扩大到 R×Z，零延拓并在两端乘投影。扩大算子核为 Y^(−1)ψ(−det(x,y)/Y)∫_{minor}e(θ(−det(x,y)−b+a))dθ。整数变量的 Plancherel 将其分解成 θ∈minor 上的矩阵 Y^(−1)[ψ(−det/Y)e(−θdet)]。因此只需求矩阵一致范数；傅里叶变换符号不影响该结论。

## 3. 傅里叶估计

记 Q=ceil(Y/L^A0)，对 |v|≤L^A0/2，ξ=θ±v/Y 用 Dirichlet 得互素 c,q，1≤q≤Q，|ξ−c/q|≤1/(qQ)≤q^(−2)。若 q≤L^A0，则 |θ−c/q|≤(3/2)L^A0/Y，且 c∈[−q,2q]（充分大 H），与官方 minor-arc 定义矛盾。故 L^A0<q≤Q。

令 T=(e(ξhk))_{|h|≤A',|k|≤B'}。Gram 与 Schur 给 ||T||²≪Σ_{|h|≤2A'} min(B',||hξ||^(−1))≪(A'/q+1)(B'+q log(2q))。解释：将 h 分成长度 ≤q/2 的块；同块不同 h 的相位圆周间距至少 1/(2q)，故每块至多常数个极近零项付 O(B')，其余按距离秩求和 O(q log(2q))。q≥2 时成立，有限端点常数吸收。

不带 ψ 的行列式矩阵，经列置换，是 T 与其共轭转置的 Kronecker 积，因此范数为 ||T||²。除以 Y 后上界 ≪1/q+1/A'+log(2q)/B'+q log(2q)/Y ≪(L^(−A0)+Y^(−1/10))(1+log Y)。ψ 光滑紧支撑，傅里叶反演后小 |v| 区域乘 ||ψ_hat||_1；尾部用矩阵平凡范数 O(Y) 及 Schwartz 衰减，归一化后 O(L^(−A0))。结论适用于负行列式符号（共轭或 ξ 换号）。

## 4. 恢复互素过滤

删掉碰撞 a,b 共享素数的子算子 C。固定 (w,b)，与 b 共享至少一个素因子的 a∈[Y,4Y] 至多 Σ_{p|b}(4Y/p+1)≪_k Y/P（p≤b≤4Y，且固定 k）。固定 a、u，整数补基表达式 w'=h w−du z 仅允许 O(1) 个 h，因为 τ(w')/τ(w)∈[1/16,16]；只需 u 整数且 |u|≤5Y。全圆正交给 minor Fourier 系数 δ_{u=b−a}−∫_major e(θ(u−b+a))dθ；主弧总长 ≪L^(3A0)/Y。故固定 a 的绝对核和 ≪1+L^(3A0)，再乘 sqrt(m(a)m(b))≪1/Y。每个绝对行和 ≪_k (1+L^(3A0))/P。交换行列后符号反转，绝对列和同界。Schur 得碰撞范数任意固定对数节省，尤其 O(L^(−A0))。恢复 gcd(a,b)=1。

块邻接度为常数，块算子一致界推出全算子同阶范数（对块范数应用 Schur，或两次 Cauchy–Schwarz）。最终得到冻结目标。此证明不依赖 H-Eq、GRH 或其他未证输入；Mertens、Minkowski、Dirichlet、Plancherel、Schur 为经典工具。

## 5. 审计边界

裁决 PASS-PAPER-CANDIDATE：已给出针对实际可读冻结 statement 的完整数学推导，未进行独立 AI 对抗审核、哈希或 Lean 验收。未认领、提交、推送任何任务。此节点关闭候选不证明 relative-moment-contraction，尤其不证明最终素数正性。建议下一步先检查该证明及 contraction 对本节点的精确调用；不要重新优化短窗。近期检索还检查了 Shoal 2026-12-06 Gram 算子归约，未将其作为本证明的输入。

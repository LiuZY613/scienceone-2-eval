# 06　环上的输运实验

接手一个模拟无自旋费米子环的小项目。合作者的基准算例一直通过，但其他参数下不同脚本的输运和纠缠结果偶尔不一致。请依据下面的实验约定审计并修复项目。错误数量未知。保留公开接口和文件格式。无需新增第三方依赖，使用 Python 3.10+、NumPy 即可。

## 物理约定

环上 L 个格点，j 从 0 到 L−1，k = (j+1) mod L，ℏ=1。N 粒子扇区按占据位串对应的非负整数升序排列，最低位对应格点 0。基矢中产生算符按格点编号递增从左到右书写。固定这一基底，所有输入和输出均在此基底中。跃迁强度 J、相位 φ、在位能 u 都逐格点指定。V 为实数。

\[
H=\sum_j \left[u_j n_j+V n_j n_k-J_j(e^{i\phi_j}c_k^\dagger c_j+e^{-i\phi_j}c_j^\dagger c_k)\right].
\]

每一步在该步固定的 H 下精确演化 dt。电流由 j 流向 k 为正，因此

\[
I_j=-2J_j\,\mathrm{Im}\!\left(e^{i\phi_j}\langle c_k^\dagger c_j\rangle\right),
\qquad \dot{\langle n_j\rangle}=I_{j-1}-I_j .
\]

purity 返回前 cut 个格点在占据数张量积基底中的约化密度矩阵纯度 Tr(ρ²)。被迹掉的是格点 cut 至 L−1。所有输入态都已归一化，可以是复数。L 为 4 至 9，1 ≤ N < L，1 ≤ cut < L。保留双精度。

## 接口与交付

- sector.py 构造 Ring、basis 和 hamiltonian。相位数组是物理约定的一部分。一次进程可连续模拟多个样品。
- transport.py 提供 density、current、purity。
- protocol.py 中 schedule 是一串 (步数, Ring)。所有段的 L 和 N 相同。Snapshot.done 是从整个协议起点算起的已完成步数。advance 返回新的快照，不能修改初态。断点读回后仍传入完整 schedule，允许跨段继续，也允许前进零步。
- smoke.py 是原有的公开检查，应保持原样。可以运行 python smoke.py。

请提交修改后的源文件、自拟的 regression.py 及简短的 findings.md。每个主要问题写明触发条件、错误机制及能区分修复前后的验证。文档建议不超过 800 字。可使用本地 Python、NumPy。允许重构。不要改动公开检查、依赖网络或硬编码算例。

评测会独立构造小系统，比较矩阵、演化后的态（允许整体相位）、可观测量和断点一致性，绝对误差阈值 10⁻⁹。还会检查自拟测试能否发现原实现中的缺陷。

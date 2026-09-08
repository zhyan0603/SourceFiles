# Fig02 — 数据质量

**English version: [README.md](README.md)** · [英文版本](README.md)

本文件夹支撑论文的**数据质量**分析：对比三种 SSE 材料（**LGPS**、**LLZO**、**LYC**）的 DFT 参考数据与 NEP 模型的预测。

每种材料在 `NEPtrain/` 下提供六组 NEP 训练：

- `NEP1`、`NEP2`、`NEP3` —— 在主数据集上的三种 NEP 变体/参数化
- `gamma-NEP1`、`gamma-NEP2`、`gamma-NEP3` —— 对应的基于伽马点（Γ-only）DFT 修订后训练集的运行

每个子目录包含：

- `train.xyz` —— 该 NEP 运行所用（已去重的）DFT 训练集
- `nep*.txt` —— 训练得到的 NEP 模型
- `nep.in` —— NEP 训练输入
- `nep.restart` —— 训练重启文件
- `train.png` —— 已渲染的训练收敛图（若存在）

## 关于原始 DFT 数据的说明

原始的**DFT `OUTCAR` 文件**（`DFT_calculations/`）**未**上传，因为它们体积较大且可由所附训练集/输入再生成。如需原始 VASP 输出或合并后的能量/力对比表，请与我们联系（见顶层 `README.md`）。

原始的 `energy_train.out` / `force_train.out` / `loss.out` 训练输出同样被省略（可再生成）；已渲染的 `train.png` 收敛图予以保留。

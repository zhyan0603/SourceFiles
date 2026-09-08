# Fig03 — 活化能 (Ea)

**English version: [README.md](README.md)** · [英文版本](README.md)

本文件夹支撑论文的**活化能**分析：三种 SSE 材料（**LGPS**、**LLZO**/**garnet 石榴石**、**LYC**）中 Li 扩散的 Ea，通过三族机器学习势经 MD 评估得到。

每种材料的文件夹如下：

| 文件夹 | 内容 |
|--------|----------|
| `NEP_diffusion/<T>/` | 各温度下的 GPUMD/NEP MD 扩散模拟 |
| `qNEP_diffusion/<T>/` | 各温度下的 qNEP（量子精度 NEP）MD 扩散模拟 |
| `mace_diffusion/<model>/<T>/` | MACE MD 扩散模拟（mace_n1_e, mace_n1_i, mace_n2_e, mace_n2_e_les） |
| `macetrain/<model>/` | 训练好的 MACE 模型、配置与已渲染的 `prediction.png` |

每个扩散温度均保留**`msd.out`**（从中提取扩散系数/活化能的数据）。大型轨迹与热力学中间产物（`Li.trj`、`thermo.out`、`neighbor.out`、`restart.xyz`、作业日志）因可再生成而被**省略**。为可复现性保留运行脚本（`run.py`、`calc_msd.py`、`run.in`）。对于 NEP 运行，同时保留汇总输出 `average_results.txt` 与 `thermo.png`。

## `macetrain/` 中的去重

训练集 `train.xyz`、验证集 `valid.xyz`（以及 garnet 的 `train_1978.xyz` / `predicted_1978.xyz`）在**四个 MACE 模型变体之间字节完全相同**（经校验和验证）。因此它们只在 `macetrain/` 层级存放**一份**，各模型子目录通过其 `README.md` 引用。

# 面向固态电解质材料的机器学习力场训练——支撑数据

**English version: [README.md](README.md)** · [英文版本](README.md)

本文件夹包含论文背后的精简版支撑/分析数据，共享以便复现文中报告的结果。

> **Yan, Z., Tang, S. & Zhu, Y.** *A perspective on training machine learning force fields for solid-state electrolyte materials.* **npj Energy Mater.** 1, 14 (2026).
> DOI: [https://doi.org/10.1038/s44456-026-00014-4](https://doi.org/10.1038/s44456-026-00014-4)

## 内容

本数据包聚焦三种代表性**固态电解质（SSE）材料**的机器学习原子间势（MLIP）：

- **LGPS**（Li₆PS₅Cl 型硫代磷酸盐）
- **LLZO**（Li₇La₃Zr₂O₁₂ 石榴石）
- **LYC**（Li₃YCl₆ 氯化物 / 文中使用的石榴石相关相）

所用势函数框架包括 NEP（神经演化势）框架的三种实现以及 MACE 模型。数据按其所支撑的图组织如下：

| 文件夹 | 说明 | 原始大小 | 精简后 |
|--------|-------------|---------------|----------------|
| `Fig01_data_efficiency` | 训练集缩小时 NEP 精度如何演变（数据效率） | ~1.3 GB | ~350 MB |
| `Fig02_data_quality` | 使用多种 NEP 变体对 DFT 与 NEP 训练集进行对比（数据质量） | ~276 MB | ~36 MB |
| `Fig03_Ea` | 使用 NEP / qNEP / MACE 计算的扩散活化能 Ea | ~3.9 GB | ~277 MB |

*注：论文正文使用的成图（figure）未包含在本数据包中；各训练/扩散目录中保留了已渲染的 `prediction.png`、`train.png` 等图表供参考。*

## 可复现性说明与有意省略

为在保持可复现性的同时控制体积，我们做出以下取舍：

**1. 训练集已去重。**

在 `Fig01_data_efficiency` 的每个训练集规模目录（`n0`–`n5/n7`）中，`neptrain`、`gnep`、`torchnep` 三套训练共用**完全相同**的 `train.xyz`。因此我们仅在 `neptrain/` 下保留**一份**，其余两个目录通过各自的 `README.md` 指向它。同样，在 `Fig03_Ea/…/macetrain/` 中，四个 MACE 模型变体共用的完全相同 `train.xyz` / `valid.xyz`（以及 garnet 的 `train_1978.xyz` / `predicted_1978.xyz`）只在 `macetrain/` 层级存放**一份**，各模型子目录通过 `README.md` 引用。

**2. 大型/可再生中间产物不包含。**

以下文件因可再生（重新运行所附输入脚本即可）或不需要用于复算论文结果而被**省略**：`thermo.out`、`Li.trj`、`dump.xyz`、`neighbor.out`、`restart.xyz`、训练日志（`log`、`nvdmon_job-*.log`、`*_train.out`）、检查点以及作业脚本（`submit.slurm`、`*.sbatch`）。所附的 `run.in`、`run.py`、`nep.in` 与模型文件足以复现模拟。

**3. 图像仅保留已渲染结果。**

训练运行仅保留已渲染的 `prediction.png` / `train.png` / `select_*.png` / `UMAP.png` 图表，原始 `energy_train.out` / `force_train.out` 等数值输出将被丢弃。

**4. Fig02 的 DFT 原始 VASP `OUTCAR` 文件未上传。**

它们体积较大但可再生成；如需请与我们联系（见上）。

## 典型用法

扩散系数与活化能可从 `msd.out` 文件配合论文所用工具重新计算。对于 GPUMD/NEP 工作流，参见 [GPUMDkit](https://github.com/zhyan0603/GPUMDkit)；例如在某个 `diffusion/` 目录中运行 `gpumdkit.sh -plt D` 即可复现各 `README.md` 中报告的扩散系数/活化能。

## 引用

若这些数据对您的研究有帮助，请引用：

```bibtex
@article{yan2026perspective,
  title={A perspective on training machine learning force fields for solid-state electrolyte materials},
  author={Yan, Zihan and Tang, Shengjie and Zhu, Yizhou},
  journal={npj Energy Materials},
  volume={1},
  pages={14},
  year={2026},
  doi={10.1038/s44456-026-00014-4}
}
```

## 联系方式

如果您需要**完整原始数据**（原始轨迹、全部 DFT `OUTCAR` 文件、中间产物，或任何未包含在本文中的内容），欢迎联系我们：

**严子韩（Zihan Yan）** — [yanzihan@westlake.edu.cn](mailto:yanzihan@westlake.edu.cn)

我们乐于在合理请求的前提下分享完整数据集。

## 许可

除子目录另有说明外，本数据以 [MIT + NO CLAUDE License (MITNC-1.0)](../LICENSE) 发布。

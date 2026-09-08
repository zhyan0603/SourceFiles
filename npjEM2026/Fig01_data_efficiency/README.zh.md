# Fig01 — 数据效率

**English version: [README.md](README.md)** · [英文版本](README.md)

本文件夹支撑论文的**数据效率**分析：当 DFT 训练集缩小时，NEP 模型的精度如何变化。

对于三种材料（**LGPS**、**LLZO**、**LYC**），原始训练集通过最远点采样（farthest-point sampling, FPS，在 [GPUMDkit](https://github.com/zhyan0603/GPUMDkit) 中实现）按 1/2ⁿ 因子逐步缩减。缩小后的数据集编号如下：

- `Fig01_data_efficiency/LGPS/n0 … n5`
- `Fig01_data_efficiency/LLZO/n0 … n7`
- `Fig01_data_efficiency/LYC/n0 … n5`

其中 `n0` 为完整数据集，`n1`、`n2`、… 分别为其 1/2、1/4、…。

每个 `n#/` 目录包含四部分：

| 文件夹 | 内容 |
|--------|----------|
| `neptrain/` | 使用 GPUMD 内置训练器（GPU 版）进行 NEP 训练；存放**唯一共享的 `train.xyz`** |
| `gnep/` | 使用 **gnep**（GPU NEP）实现进行训练；复用 `../neptrain/train.xyz`（见本地 README） |
| `torchnep/` | 使用 **torchnep**（PyTorch NEP）实现进行训练；复用 `../neptrain/train.xyz`（见本地 README） |
| `diffusion/` | 针对该缩减模型在多个温度下进行的 MD 扩散模拟；各温度下包含 `msd.out`、`run.in` 与初始结构 `model.xyz` |

每个扩散温度仅保留均方位移 `msd.out`；大型的 `thermo.out` / `neighbor.out` / `dump.xyz` / `restart.xyz` 中间产物被省略（可再生成）。在某个 `diffusion/` 目录下运行 `gpumdkit.sh -plt D` 即可重新计算扩散系数与活化能（示例见 `LLZO/README.md`）。

## 去重

在每个 `n#` 内，`neptrain/`、`gnep/`、`torchnep/` 的 `train.xyz` **字节完全相同**（经校验和验证）。因此仅保留 `neptrain/train.xyz` 一份，另两个文件夹通过各自的 `README.md` 指向它。

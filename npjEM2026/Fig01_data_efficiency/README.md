# Fig01 — Data efficiency

**中文版本：[README.zh.md](README.zh.md)** · [Chinese version](README.zh.md)

This folder supports the **data-efficiency** analysis of the paper: how the accuracy of a NEP model changes as the size of the DFT training set is reduced.

For each of the three materials (**LGPS**, **LLZO**, **LYC**), the original training set is progressively reduced by factors of 1/2ⁿ (via farthest-point sampling, FPS, implemented in [GPUMDkit](https://github.com/zhyan0603/GPUMDkit)). The reduced datasets are numbered:

- `Fig01_data_efficiency/LGPS/n0 … n5`
- `Fig01_data_efficiency/LLZO/n0 … n7`
- `Fig01_data_efficiency/LYC/n0 … n5`

where `n0` is the full data set and `n1`, `n2`, … are 1/2, 1/4, … of it.

Each `n#/` directory contains four parts:

| Folder | Contents |
|--------|----------|
| `neptrain/` | NEP training with the GPUMD built-in trainer (GPU version). Houses the **single shared copy** of `train.xyz`. |
| `gnep/` | NEP training with the **gnep** (GPU NEP) implementation. Reuses `../neptrain/train.xyz` (see local README). |
| `torchnep/` | NEP training with the **torchnep** (PyTorch NEP) implementation. Reuses `../neptrain/train.xyz` (see local README). |
| `diffusion/` | MD diffusion runs at several temperatures for that reduced model. Contains per-temperature `msd.out`, `run.in`, and the initial `model.xyz`. |

For each diffusion temperature the mean-squared displacement `msd.out` is kept; the large `thermo.out` / `neighbor.out` / `dump.xyz` / `restart.xyz` intermediates are omitted (regenerable). Use `gpumdkit.sh -plt D` inside a `diffusion/` folder to recompute the diffusivity and activation energy (reported in the `LLZO/README.md` example).

## De-duplication

`train.xyz` is byte-identical across `neptrain/`, `gnep/`, and `torchnep/` within each `n#` (verified by checksum). Only the `neptrain/train.xyz` copy is stored; the other two folders point to it via their `README.md`.

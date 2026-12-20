# Supporting data for "A perspective on training machine learning force fields for solid-state electrolyte materials"

**中文版本：[README.zh.md](README.zh.md)** · [Chinese version](README.zh.md)

> **Yan, Z., Tang, S. & Zhu, Y.** *A perspective on training machine learning force fields for solid-state electrolyte materials.* **npj Energy Mater.** 1, 14 (2026).
> DOI: [https://doi.org/10.1038/s44456-026-00014-4](https://doi.org/10.1038/s44456-026-00014-4)

This folder contains the condensed supporting and analysis data behind the paper, shared so that the reported results can be reproduced.

## Contents

The package focuses on machine-learned interatomic potentials (MLIPs) for three representative **solid-state electrolyte (SSE)** materials:

- **LGPS** (Li₆PS₅Cl-type thiophosphate)
- **LLZO** (Li₇La₃Zr₂O₁₂ garnet)
- **LYC** (Li₃YCl₆ chloride / garnet-related phase used in the paper)

Three variants of the NEP (neuroevolution potential) framework and the MACE model are used. The data is organized by the figures it supports:

| Folder | Description | Original size | Condensed size |
|--------|-------------|---------------|----------------|
| `Fig01_data_efficiency` | How NEP accuracy evolves as the training set is reduced (data efficiency). | ~1.3 GB | ~350 MB |
| `Fig02_data_quality` | Comparison of DFT vs. NEP training sets (data quality) using several NEP variants. | ~276 MB | ~36 MB |
| `Fig03_Ea` | Activation energy (Ea) for diffusion computed with NEP / qNEP / MACE. | ~3.9 GB | ~277 MB |

*Note: The rendered publication figures are not included in this package; the per-run rendered plots (e.g. `prediction.png`, `train.png`) are retained for reference within the data directories.*

## Reproducibility notes / deliberate omissions

To keep this package reasonably small while remaining reproducible, we made the following choices:

**1. Training sets are de-duplicated.**

Within each training-set-size directory (`n0`–`n5/n7`) in `Fig01_data_efficiency`, the exact same `train.xyz` is shared by the `neptrain`, `gnep`, and `torchnep` training runs. We therefore keep **one** copy (under `neptrain/`) and point the other two folders to it via their local `README.md`. Likewise, in `Fig03_Ea/…/macetrain/`, the identical `train.xyz` / `valid.xyz` (and, for garnet, `train_1978.xyz` / `predicted_1978.xyz`) shared by all four MACE model variants are stored **once** at the `macetrain/` level and referenced by each model subfolder.

**2. Large / regenerable intermediate outputs are excluded.**

Files such as `thermo.out`, `Li.trj`, `dump.xyz`, `neighbor.out`, `restart.xyz`, training logs (`log`, `nvdmon_job-*.log`, `*_train.out`), checkpoints, and job scripts (`submit.slurm`, `*.sbatch`) are **excluded** because they are either regenerable by re-running the included inputs/scripts or are not needed to recompute the reported results. The included `run.in`, `run.py`, `nep.in`, and model files are sufficient to reproduce the simulations.

**3. Only plotted results are kept as images.**

For training runs, the already-rendered `prediction.png` / `train.png` / `select_*.png` / `UMAP.png` figures are retained, while the raw `energy_train.out` / `force_train.out` / etc. are dropped.

**4. Fig02 raw DFT `OUTCAR` files are not uploaded.**

They are large and can be regenerated; if you need them, please contact us (see below).

## Typical usage

Diffusivities and activation energies can be recomputed from the `msd.out` files with the tools used in the paper. For GPUMD/NEP workflows, see the [GPUMDkit](https://github.com/zhyan0603/GPUMDkit) package; e.g. `gpumdkit.sh -plt D` in a `diffusion/` folder reproduces the diffusivity/Ea values reported in each `README.md`.

## Citation

If you find these data useful in your work, please cite:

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

## Contact

If you need the **full raw data** (original trajectories, all DFT `OUTCAR` files, intermediate outputs, or anything not included here), please feel free to contact us:

**Zihan Yan (严子韩)** — [yanzihan@westlake.edu.cn](mailto:yanzihan@westlake.edu.cn)

We are happy to share the complete datasets upon reasonable request.

## License

Released under the [MIT + NO CLAUDE License (MITNC-1.0)](../LICENSE) unless a subfolder states otherwise.

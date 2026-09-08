# Fig03 — Activation energy (Ea)

**中文版本：[README.zh.md](README.zh.md)** · [Chinese version](README.zh.md)

This folder supports the **activation-energy** analysis of the paper: Ea of Li diffusion for the three SSE materials (**LGPS**, **LLZO**/**garnet**, **LYC**), evaluated with three families of machine-learned potentials through MD.

For each material the folders are:

| Folder | Contents |
|--------|----------|
| `NEP_diffusion/<T>/` | GPUMD/NEP MD diffusion runs at each temperature. |
| `qNEP_diffusion/<T>/` | qNEP (quantum-accurate NEP) MD diffusion runs at each temperature. |
| `mace_diffusion/<model>/<T>/` | MACE MD diffusion runs (mace_n1_e, mace_n1_i, mace_n2_e, mace_n2_e_les). |
| `macetrain/<model>/` | Trained MACE models, configs, and rendered `prediction.png`. |

For every diffusion temperature the **`msd.out`** is kept (this is the datum from which the diffusivity / Ea is extracted). The large trajectory and thermodynamics intermediates (`Li.trj`, `thermo.out`, `neighbor.out`, `restart.xyz`, job logs) are **omitted** as they are regenerable. Run scripts (`run.py`, `calc_msd.py`, `run.in`) are retained for reproducibility. For the NEP runs, the `average_results.txt` and `thermo.png` summarized outputs are also kept.

## De-duplication in `macetrain/`

The training set `train.xyz`, validation set `valid.xyz` (and, for garnet, `train_1978.xyz` / `predicted_1978.xyz`) are **byte-identical across all four MACE model variants** (verified by checksum). These are therefore stored **once** at the `macetrain/` level and referenced by each model subfolder via its `README.md`.

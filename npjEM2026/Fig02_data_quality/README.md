# Fig02 — Data quality

**中文版本：[README.zh.md](README.zh.md)** · [Chinese version](README.zh.md)

This folder supports the **data-quality** analysis of the paper: comparison of the DFT reference data and the NEP model predictions for the three SSE materials (**LGPS**, **LLZO**, **LYC**).

For each material, six NEP training runs are provided under `NEPtrain/`:

- `NEP1`, `NEP2`, `NEP3` — three NEP variants / parametrizations on the primary dataset.
- `gamma-NEP1`, `gamma-NEP2`, `gamma-NEP3` — the corresponding runs obtained after the gamma-point (Γ-only) DFT revision of the training set.

Each subfolder contains:

- `train.xyz` — the (de-duplicated) DFT training set used for that NEP run.
- `nep*.txt` — the trained NEP model(s).
- `nep.in` — the NEP training input.
- `nep.restart` — the training restart file.
- `train.png` — rendered training convergence (where available).

## Note on the raw DFT data

The original **DFT `OUTCAR` files** (`DFT_calculations/`) are **not** uploaded here because they are large and can be regenerated from the included training sets / inputs. If you need the raw VASP outputs or a merged energy/force comparison table, please contact us (see the top-level `README.md`).

The raw `energy_train.out` / `force_train.out` / `loss.out` training outputs are likewise omitted (regenerable); the rendered `train.png` convergence plots are kept.

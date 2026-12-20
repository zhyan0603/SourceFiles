# NEP training: NEPstd

This folder holds the baseline **NEPstd** model together with its convergence and parity outputs.

The training set is not duplicated here: it is the 2024-structure `train.xyz` of [`ChemMater2024/NEP_train`](../../../ChemMater2024/NEP_train).

Partial training hyperparameters were adjusted relative to that work, because of NEP version and implementation differences and for training/simulation efficiency. The resulting model is `nep_std.txt`; `plt_nep_result.py` regenerates `train.png`.

If you use the data here, please also cite our earlier work:

> *Chem. Mater.* 2024, 36, 11551–11557 — [Impact of Lithium Nonstoichiometry on Ionic Diffusion in Tetragonal Garnet-Type Li₇La₃Zr₂O₁₂](https://pubs.acs.org/doi/10.1021/acs.chemmater.4c02454)

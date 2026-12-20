# Supporting data for "Impact of Lithium Nonstoichiometry on Ionic Diffusion in Tetragonal Garnet-Type Li₇La₃Zr₂O₁₂"

> **Yan, Z. & Zhu, Y.** *Impact of lithium nonstoichiometry on ionic diffusion in tetragonal garnet-type Li₇La₃Zr₂O₁₂.* **Chem. Mater.** 36, 11551–11557 (2024).
> DOI: [https://doi.org/10.1021/acs.chemmater.4c02454](https://doi.org/10.1021/acs.chemmater.4c02454)

This folder contains the NEP-MD datasets, inputs, and plotting scripts behind the paper, shared so that the reported results can be reproduced.

## Contents

| Folder | Description |
|--------|-------------|
| `Arrhenius/` | NEP-MD diffusion runs at 700–1200 K for the pristine cell and eight defect variants, plus the Arrhenius plot. |
| `Lattice/` | Lattice constants versus temperature from GPUMD and from the literature, plus Figure 3. |
| `NEP_train/` | NEP training input, trained model, the 2024-structure training set, and the convergence outputs. |

**`Arrhenius/`** — one subfolder per composition (`pristine`, `O_vac`, `2O_vac`, `4O_vac`, `8O_vac`, `removeO_Ovac`, `removeO_4Ovac`, `removeLi_Ovac`, `removeLi_4Ovac`). Each temperature directory holds `msd.out`, the mean-squared-displacement history from which the diffusivity is extracted; where applicable, `get_lattice/avg_thermo.txt` holds the averaged lattice constants. `plt_arrhenius.py` and `plt_fig6_lattice.py` regenerate the Arrhenius and lattice figures.

**`Lattice/`** — `lattice_gpumd.txt` and `lattice_chenyan.txt` hold the calculated and reference lattice constants; `plt_lattice.py` / `plt_lattice2.py` regenerate Figure 3.

**`NEP_train/`** — `nep.in` and `nep.txt` are the training input and the trained model, `train.xyz` holds the 2024 structures, and `loss.out` / `energy_train.out` / `force_train.out` / `stress_train.out` / `virial_train.out` are the convergence and parity outputs. `README.md` there records the NEP version and the full hyperparameter set.

## Citation

If you find these data useful in your work, please cite:

```bibtex
@article{yan2024impact,
  title={Impact of lithium nonstoichiometry on ionic diffusion in tetragonal garnet-type {Li$_7$La$_3$Zr$_2$O$_{12}$}},
  author={Yan, Zihan and Zhu, Yizhou},
  journal={Chemistry of Materials},
  volume={36},
  number={23},
  pages={11551--11557},
  year={2024},
  publisher={ACS Publications},
  url={https://doi.org/10.1021/acs.chemmater.4c02454}
}
```

## Contact

If you have any questions about this dataset, please contact **Zihan Yan** — [yanzihan@westlake.edu.cn](mailto:yanzihan@westlake.edu.cn).

## License

Released under the [MIT + NO CLAUDE License (MITNC-1.0)](../LICENSE) unless a subfolder states otherwise.

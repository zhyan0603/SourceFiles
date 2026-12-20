# Supporting data for "Improving robustness and training efficiency of machine-learned potentials by incorporating short-range empirical potentials"

> **Yan, Z., Fan, Z. & Zhu, Y.** *Improving robustness and training efficiency of machine-learned potentials by incorporating short-range empirical potentials.* **J. Chem. Inf. Model.** 66, 1406–1413 (2026).
> DOI: [https://doi.org/10.1021/acs.jcim.5c02335](https://doi.org/10.1021/acs.jcim.5c02335)

This folder contains the datasets, training runs, and analysis scripts behind the paper, shared so that the reported results can be reproduced.

## Contents

| Folder | Description |
|--------|-------------|
| `Active_learning/` | Active-learning trajectories for three runs (`NEP802`, `NEP161`, `NEP207-ZBL`). |
| `Dimer/` | Li–Li dimer (bond-breaking) curves for NEPstd and NEP802, with and without the ZBL potential. |
| `NEP_train/` | NEP training runs: the NEPstd baseline and the NEP-ZBL variants. |
| `PCA_UMAP/` | PCA / UMAP maps of the Li descriptors for the 1978-, 802-, and 25-structure sets. |
| `Performance/` | Per-model benchmarks (MSD, RDF, phase-transition behaviour) and the performance plots. |
| `SI_NEP_ZBL.pdf` | Supporting information of the paper. |

**`Active_learning/`** — `NEP802/README.md` tabulates every exploration iteration: MD length, the sampled temperature ranges, the number of structures kept, the failure ratio, and whether the model was updated.

**`NEP_train/`** — `NEP25-ZBL_train` and `NEP802-ZBL_train` carry the complete training data (`train.xyz`, `nep.in`, `nep.txt`, and the convergence outputs); `NEPstd_train` holds the baseline model and its outputs, and points to `ChemMater2024/NEP_train` for the training set; `NEP161_train`, `NEP802_train`, and `NEP207-ZBL_train` point to the final iteration of the corresponding active-learning run, where the training set is stored.

**`Performance/`** — one subfolder per model (`NEPstd`, `NEP25-ZBL`, `NEP802`, `NEP802-ZBL`, `NEP207-ZBL`), each with `msd/`, `rdf/`, and `phasetransition/` data; `plt_performance.py` regenerates the figures.

## Citation

If you find these data useful in your work, please cite:

```bibtex
@article{yan2026improving,
  title={Improving robustness and training efficiency of machine-learned potentials by incorporating short-range empirical potentials},
  author={Yan, Zihan and Fan, Zheyong and Zhu, Yizhou},
  journal={Journal of Chemical Information and Modeling},
  volume={66},
  number={3},
  pages={1406--1413},
  year={2026},
  doi={10.1021/acs.jcim.5c02335},
  publisher={ACS Publications}
}
```

This paper only demonstrates that the ZBL method improves training efficiency and the robustness of the force field. The NEP-ZBL framework itself was originally proposed in the following paper; if you use the framework in your work, please also cite it:

```bibtex
@article{liu2023large,
  title={Large-scale machine-learning molecular dynamics simulation of primary radiation damage in tungsten},
  author={Liu, Jiahui and Byggm{\"a}star, Jesper and Fan, Zheyong and Qian, Ping and Su, Yanjing},
  journal={Physical Review B},
  volume={108},
  number={5},
  pages={054312},
  year={2023},
  doi={10.1103/PhysRevB.108.054312},
  publisher={APS}
}
```

## Contact

If you have any questions about this dataset, please contact **Zihan Yan** — [yanzihan@westlake.edu.cn](mailto:yanzihan@westlake.edu.cn).

## License

Released under the [MIT + NO CLAUDE License (MITNC-1.0)](../LICENSE) unless a subfolder states otherwise.

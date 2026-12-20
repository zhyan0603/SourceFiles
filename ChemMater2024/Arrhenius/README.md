# Arrhenius analysis

NEP-MD diffusion runs at 700–1200 K for the pristine tetragonal Li₇La₃Zr₂O₁₂ cell and eight defect variants. Folder names follow the naming used in the paper:

| Subfolder | Cell |
|-----------|------|
| `pristine` | Stoichiometric cell. |
| `O_vac`, `2O_vac`, `4O_vac`, `8O_vac` | Cells with 1, 2, 4, and 8 oxygen vacancies. |
| `removeLi_Ovac`, `removeLi_4Ovac` | Cells obtained by additionally removing Li. |
| `removeO_Ovac`, `removeO_4Ovac` | Cells obtained by additionally removing O. |

The exact defect definitions are given in the paper; the labels here are only the directory names.

Each temperature folder (`700K` … `1200K`) holds `msd.out`, the mean-squared-displacement history of every species, from which the diffusivity is extracted. `get_lattice/avg_thermo.txt` holds the lattice constants averaged over the run.

`plt_arrhenius.py` builds the Arrhenius plot (`Arrhenius.pdf`); `plt_fig6_lattice.py` builds `Figure6_lattice_vacancy.pdf`.

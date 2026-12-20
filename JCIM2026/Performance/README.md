# Performance benchmarks

One subfolder per model (`NEPstd`, `NEP25-ZBL`, `NEP802`, `NEP802-ZBL`, `NEP207-ZBL`), each containing:

- `msd/` — mean-squared displacement at 800 K and 1000 K.
- `rdf/` — radial distribution functions at 600–1300 K.
- `phasetransition/` — `heating/` (600 → 1200 K) and `cooling/` (1200 → 600 K) runs.
- `<model>-performance.png` — the rendered summary for that model.

`plt_performance.py` regenerates the plots; `Figure1.png` and `Figure4.png` are the paper figures stored here.

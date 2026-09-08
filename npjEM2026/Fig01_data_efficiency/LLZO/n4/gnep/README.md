# gnep training (LLZO, n4)

This folder contains the **gnep** (GPU NEP) training for the reduced training set "n4".

To avoid duplication, the training data is **not** repeated here. It is identical to the file used by
`neptrain/` and `torchnep/`. Use:

```
../neptrain/train.xyz
```

together with `gnep.in` and the model (`nep.txt` / `gnep.restart`) in this folder to reproduce the run.

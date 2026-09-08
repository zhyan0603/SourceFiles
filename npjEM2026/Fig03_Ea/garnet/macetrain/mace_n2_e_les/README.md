# MACE model: mace_n2_e_les (garnet)

This subfolder contains the trained MACE model files, configuration, and the rendered
`prediction.png`.

To avoid duplication, the training / validation datasets shared by all four MACE variants in
this `macetrain/` folder are **stored once at the parent level**. Use:

```
../train.xyz
../valid.xyz
../train_1978.xyz
../predicted_1978.xyz
```

(If a file listed above does not exist for this material, it was not used for that material.)

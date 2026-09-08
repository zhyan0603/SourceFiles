We reduced the dataset by factors of $1/2^n$ ($n = 1, 2, ...$) using the farthest-point sampling (FPS) algorithm implemented in our [GPUMDkit](https://github.com/zhyan0603/GPUMDkit) package. Each reduced dataset was used to train a new NEP model, while the full 1,978-structure dataset served as a test set to evaluate how prediction accuracy evolves as the training set size decreases.



Use `gpumdkit.sh -plt D` command to get the diffusivities at each `diffusion` folder.

```
T: 1100K, D_total: 1.231e-05 cm2/s
T: 1000K, D_total: 9.062e-06 cm2/s
T: 1200K, D_total: 1.588e-05 cm2/s
T: 950K, D_total: 7.484e-06 cm2/s
Ea: 0.295 eV
```


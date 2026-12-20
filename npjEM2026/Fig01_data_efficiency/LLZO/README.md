# LLZO — worked example

The dataset was reduced by factors of $1/2^n$ ($n = 1, 2, \dots$) with the farthest-point sampling (FPS) algorithm implemented in our [GPUMDkit](https://github.com/zhyan0603/GPUMDkit) package. Each reduced dataset was used to train a new NEP model, while the full 1,978-structure dataset served as a test set, so that the prediction accuracy could be tracked as the training set shrinks.

This folder is the worked example referenced from `../README.md`: run `gpumdkit.sh -plt D` inside a `diffusion/` folder to obtain the diffusivities, which for LLZO gives

```text
T: 1100K, D_total: 1.231e-05 cm2/s
T: 1000K, D_total: 9.062e-06 cm2/s
T: 1200K, D_total: 1.588e-05 cm2/s
T:  950K, D_total: 7.484e-06 cm2/s
Ea: 0.295 eV
```

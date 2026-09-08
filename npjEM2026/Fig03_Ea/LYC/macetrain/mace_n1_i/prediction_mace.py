from ase.io import read
import sys
import numpy as np

# 文件路径
ref_file = sys.argv[1]                # DFT 参考
pred_file = sys.argv[2]     # MACE 预测

# 读取（强制 extxyz 格式，确保正确解析）
ref_atoms = read(ref_file, index=":", format="extxyz")
pred_atoms = read(pred_file, index=":", format="extxyz")

if len(ref_atoms) != len(pred_atoms):
    raise ValueError("两个文件构型数量不匹配！")

energies = []      # [MACE_per_atom, DFT_per_atom]
forces_list = []   # 每原子 [MACE_Fx Fy Fz, DFT_Fx Fy Fz]

print(f"处理 {len(ref_atoms)} 个构型...")

for i in range(len(ref_atoms)):
    ref = ref_atoms[i]
    pred = pred_atoms[i]
    natoms = len(ref)
    
    # Energy (per atom)
    dft_E_total = ref.info["Energy"]
    mace_E_total = pred.info["MACE_energy"]
    energies.append([mace_E_total / natoms, dft_E_total / natoms])
    
    # Forces：新版用 calc.get_forces() 获取（旧版也兼容）
    dft_F = ref.calc.get_forces(ref) if ref.calc else np.zeros((natoms, 3))  # 如果无 calc，用零占位（但你的有）
    mace_F = pred.arrays["MACE_forces"]  # predictions 中 MACE_forces 仍在 arrays
    
    for j in range(natoms):
        forces_list.append(np.concatenate([mace_F[j], dft_F[j]]))

# 保存
np.savetxt("energy_train.out", energies, fmt="%.10f", delimiter=" ")
np.savetxt("force_train.out", forces_list, fmt="%.10f", delimiter=" ")

print("成功！energy_train.out 和 force_train.out 已生成，可以自己画 parity plot 了。")

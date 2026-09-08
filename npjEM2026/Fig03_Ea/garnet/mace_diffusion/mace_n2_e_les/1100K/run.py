import numpy as np
from ase import io, units
from ase.md.npt import NPT
from ase.md.velocitydistribution import MaxwellBoltzmannDistribution
from mace.calculators import MACECalculator
import time
from datetime import datetime

# ================== 1. 参数与路径配置 ==================
T = 1100                     # 对应 ${T}
timestep_fs = 2.0           # 0.002 ps = 2.0 fs
n_steps = 500000
model_path = '../llzo-n2-e-les.model'
data_file = f'./model_{T}K.data'
device = 'cuda'             # 使用 GPU
precision = 'float32'       # 与你的模型保持一致

# ================== 2. 结构加载与预处理 ==================
# 读取 LAMMPS data 文件
atoms = io.read(data_file, format='lammps-data', style='atomic')

# 映射原子类型 (必须与 pair_coeff * * Li La Zr O 一致)
# 假设 type 1=Li, 2=La, 3=Zr, 4=O
type_to_symbol = {1: 'Li', 2: 'La', 3: 'Zr', 4: 'O'}
symbols = [type_to_symbol[t] for t in atoms.get_array('type')]
atoms.set_chemical_symbols(symbols)

# ================== 3. 计算器设置 (MACE) ==================
calc = MACECalculator(
    model_paths=model_path,
    device=device,
    default_dtype=precision
)
atoms.set_calculator(calc)

# ================== 4. 动力学初始化 ==================
# 速度初始化 (velocity all create)
MaxwellBoltzmannDistribution(atoms, temperature_K=T, rng=np.random.default_rng(148964))

# 设置 NVT 运行器 (fix 1 all nvt temp ${T} ${T} 0.1)
# ttime 对应 LAMMPS 的 Pdamp/Tdamp，单位是 fs
dyn = NPT(
    atoms,
    timestep=timestep_fs * units.fs,
    temperature_K=T,
    ttime=100.0 * units.fs,  # 0.1 ps = 100 fs
    pfactor=None              # pfactor=None 表示 NVT
)

# ================== 5. 自定义输出函数 ==================

# --- 修正后的 Thermo 输出 (6压强分量 + 9Cell分量) ---
def write_thermo():
    step = dyn.get_number_of_steps()
    temp = atoms.get_temperature()
    pe = atoms.get_potential_energy()
    ke = atoms.get_kinetic_energy()
    
    # 获取压力分量 (ASE stress 是应力，Pressure = -Stress)
    # voigt=True 返回 [xx, yy, zz, yz, xz, xy]
    stress_voigt = atoms.get_stress(voigt=True)
    press_v = -stress_voigt / units.GPa  # 转换为 GPa
    
    # 获取 Cell 9 分量
    cell = atoms.get_cell().flatten()
    
    # 按照你 LAMMPS 中的格式顺序排列
    # ${temp} ${ke} ${pe} pxx pyy pzz pyz pxz pxy avecx...cvecz
    res = [temp, ke, pe] + list(press_v) + list(cell)
    
    with open("thermo.out", "a") as f:
        # 使用科学计数法或固定浮点数
        line = "{:.6f} " * (len(res)) + "\n"
        f.write(line.format(*res))

# --- 精简后的 Li 轨迹输出 (仅坐标，无冗余信息) ---
def write_li_trajectory():
    # 仅选择 Li 原子
    li_mask = [s == 'Li' for s in atoms.get_chemical_symbols()]
    li_pos = atoms.positions[li_mask]
    
    with open('Li.trj', 'a') as f:
        for i, pos in enumerate(li_pos, start=1):    
            f.write(f"{i:d} {pos[0]:12.6f} {pos[1]:12.6f} {pos[2]:12.6f}\n")

# 注册回调函数
dyn.attach(write_thermo, interval=100)
dyn.attach(write_li_trajectory, interval=50)

# ================== 6. 执行模拟 ==================
print(f"Starting MD simulation at {T}K with MACE ({precision})...")
start_wall_time = time.time()
start_timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
print(f"==================================================")
print(f"模拟开始时间: {start_timestamp}")
print(f"计划总步数: {n_steps}")
print(f"时间步长: {timestep_fs} fs")
print(f"==================================================")

dyn.run(n_steps)

end_wall_time = time.time()
end_timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
total_seconds = end_wall_time - start_wall_time
total_ns = (n_steps * timestep_fs) / 1e6
steps_per_second = n_steps / total_seconds
ns_per_day = (total_ns / total_seconds) * 86400

print(f"\n==================================================")
print(f"模拟结束时间: {end_timestamp}")
print(f"总消耗时间: {total_seconds:.2f} 秒 ({total_seconds/3600:.3f} 小时)")
print(f"累计模拟时长: {total_ns:.4f} ns")
print(f"--------------------------------------------------")
print(f"模拟性能 (Performance):")
print(f" - 步速: {steps_per_second:.2f} steps/s")
print(f" - 速率: {ns_per_day:.4f} ns/day")
print(f"==================================================")
print("Simulation finished.")

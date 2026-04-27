import parent_pkg.my_function as kcao
from pathlib import Path
import time
import logging
#
kcao.setup_logger()

def get_free_energy(file_path):
    free_energy = None
    # 打开文件并逐行读取
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            # 去除行首尾的空白字符（换行、空格等）
            line = line.strip()
            # 判断该行是否包含目标关键字
            if line.startswith('free_energy='):
                # 分割字符串，提取等号后面的部分
                value_str = line.split('=', 1)[1].strip()
                # 转换为浮点数
                free_energy = float(value_str)
                break  # 找到后直接退出循环，提升效率
    return free_energy

def modify_optimization_file(file_path, start, f):
    try:
        p = start + 2
        q = start + 3
        lines = file_path.read_text(encoding="utf-8").splitlines()
        a = p / (500 * f - p)
        c = q / (500 * f - q)
        lines[103] = f"    double extremum_x = find_extremum(xa, ya, n, {a}, {c});"
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}, a,c = {a},{c} ")
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
    except IndexError:
        print(f"Error: File {file_path} does not have enough lines.")

def get_sym(s, sym_map):
    if s in sym_map:
        return sym_map[s]
    elif s in ["DG_C", "csBCC","n4s2_DG","6_6_6"]:
        return [s, s]
    else:
        raise ValueError(f"无效值：{s}")
#
def main():
    f = 0.240
    start = 39
    pb = "SD_0_and_6_6_6"
    pb1, pb2 = pb.split("_and_")
    sym_map = {
        "Q220": ["Q220_I43d_Symmetry", "Q220_I43d"],
        "SP_1": ["SP_1_Pm3m_Symmetry", "SP_1_Pm3m"],
        "SG_0": ["SG_0_I4132_Symmetry", "SG_0_I4132"],
        "SD_0": ["SD_0_Fd3m_Symmetry", "SD_0_Fd3m"],
        "SP_0": ["SP_0_Pm3m_Symmetry", "SP_0_Pm3m"],
    }
    a_sym = get_sym(pb1,sym_map)
    b_sym = get_sym(pb2,sym_map)
    end = start + 6
    work_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Miktoarm_Starlike_A2B2C/k_eq_1.0_and_chi_eq_162/Ns.eq.500_RK2_Method/f_eq_fa_eq_fc_eq_{f:.3f}/Phase_Boundaries/{pb}")
    work_path.mkdir(parents=True, exist_ok=True)
    gufe_file = work_path / "Groesse_und_Freie_Energie.dat"
    for i in range(start, end):
        a_path = Path(
            f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Miktoarm_Starlike_A2B2C/k_eq_1.0_and_chi_eq_162/Ns.eq.500_RK2_Method/f_eq_fa_eq_fc_eq_{f:.3f}/ε_eq_{i:02d}over{int(500*f-i)}/{a_sym[0]}/Optimization_{a_sym[1]}_Symmetry/Optimization_of_Space_Length/size_and_free_energy.dat")
        b_path = Path(
            f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Miktoarm_Starlike_A2B2C/k_eq_1.0_and_chi_eq_162/Ns.eq.500_RK2_Method/f_eq_fa_eq_fc_eq_{f:.3f}/ε_eq_{i:02d}over{int(500*f-i)}/{b_sym[0]}/Optimization_{b_sym[1]}_Symmetry/Optimization_of_Space_Length/size_and_free_energy.dat")
        a = get_free_energy(a_path)
        b = get_free_energy(b_path)
        gufe_line = f"{i/(500*f-i):.12f} {a:18.12f} {b:18.12f}"
        gufe_file.open("a").write(gufe_line + "\n")
    #
    myfiles_path = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Miktoarm_Starlike_A2B2C/Computer_Codes/")
    oosl_c_file = myfiles_path / "Interpolation_of_Proportion_at_Boundary.f90"
    kcao.file_copy(oosl_c_file, work_path)
    oosl_file = work_path / "Interpolation_of_Proportion_at_Boundary.f90"
    # modify_optimization_file(oosl_file, start, f)
    cmd_oosl = "ifx Interpolation_of_Proportion_at_Boundary.f90  -o kcao&& nohup ./kcao &"
    kcao.command_run(cmd_oosl, work_path)
    time.sleep(3)
    #proportion_at_boundary.dat
    pab_path = work_path / "proportion_at_boundary.dat"
    pab_number = pab_path.read_text().splitlines()[0]
    logging.info(f"{pb}={pab_number}")

if __name__ == "__main__":
    main()
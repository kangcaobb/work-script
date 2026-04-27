import parent_pkg.my_function as kcao
from pathlib import Path
import time
import logging
import re
#
kcao.setup_logger()

def modify_optimization_file(file_path,name,nx,ny,nz,fa1,fa2,i):
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        lines[4] = f"integer,parameter::ngrid_x={nx}"
        lines[6] = f"integer,parameter::ngrid_y={ny}"
        lines[8] = f"integer,parameter::ngrid_z={nz}"
        lines[10] = f"integer,parameter::e1bt_chain_length_a={fa1}"
        lines[12] = f"integer,parameter::z2bt_chain_length_a={fa2}"
        lines[14] = f"integer,parameter::d3bt_chain_length_b={(500 - 2 * (fa1 + fa2)) // 2}"
        lines[16] = f"integer,parameter::v4bt_chain_length_b={(500 - 2 * (fa1 + fa2)) // 2}"
        lines[18] = f"integer,parameter::f5bt_chain_length_c={fa1 + fa2}"
        lines[110] = f"space_length_x={i}d0"
        if name in ["KP_II","hL","hC","6_6_6","8_8_4"]:
            lines[112] = f"space_length_y=(dble(ngrid_y)/dble(ngrid_x))*space_length_x"
            lines[114] = f"space_length_z=(dble(ngrid_z)/dble(ngrid_x))*space_length_x"
        elif name in ["csC6"]:
            lines[112] = f"space_length_y=dsqrt(3.d0)*space_length_x"
            lines[114] = f"space_length_z=(dble(ngrid_z)/dble(ngrid_x))*space_length_x"
        elif name in ["O70_C"]:
            lines[112] = f"space_length_y=2.d0*space_length_x"
            lines[114] = f"space_length_z=2.d0*dsqrt(3.d0)*space_length_x"
        else:
            lines[112] = f"space_length_y=space_length_x"
            lines[114] = f"space_length_z=space_length_x"
        lines[463] = f"integer,parameter::nGitter_x={nx}"
        lines[464] = f"integer,parameter::nGitter_y={ny}"
        lines[465] = f"integer,parameter::nGitter_z={nz}"
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}, nx,ny,nz = {nx},{ny},{nz} ")
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
    except IndexError:
        print(f"Error: File {file_path} does not have enough lines.")

def extract_grid_parameters(filename):
    # 定义需要提取的行号（自然行号，从1开始）
    target_line_numbers = {99, 101, 103}
    # 用于存储提取结果的字典
    grid_params = {}
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            # 遍历文件，enumerate(start=1) 使行号从1开始计数
            for line_num, line_content in enumerate(file, start=1):
                # 只处理目标行
                if line_num in target_line_numbers:
                    # 使用正则匹配：忽略空格，匹配 ngrid_x=32; 格式
                    # 正则解释：ngrid_([xyz]) 捕获 x/y/z；\s*=\s* 匹配等号（允许周围有空格）；(\d+) 捕获数字
                    match = re.search(r'ngrid_([xyz])\s*=\s*(\d+)\s*;', line_content)

                    if match:
                        axis = match.group(1)  # 得到 'x', 'y' 或 'z'
                        value = int(match.group(2))  # 得到数字 32
                        grid_params[axis] = value
        # 检查是否提取到了全部三个参数
        if len(grid_params) == 3:
            return grid_params['x'], grid_params['y'], grid_params['z']
        else:
            print(f"警告：仅提取到部分参数。当前结果：{grid_params}")
            print("请检查文件行号或格式是否正确。")
    except FileNotFoundError:
        print(f"错误：找不到文件 '{filename}'。请确保文件在当前目录下，或使用绝对路径。")

def get_i(opt_size_file):
    lines = Path(opt_size_file).read_text(encoding="utf-8").splitlines()
    for line in lines:
        line = line.strip()
        if line.startswith("size="):
            i = float(line.split("=", 1)[1].strip())
            return i

sym_map = {
        "Q220": ["Q220_I43d_Symmetry", "Q220_I43d"],
        "SP_1": ["SP_1_Pm3m_Symmetry", "SP_1_Pm3m"],
        "SG_0": ["SG_0_I4132_Symmetry", "SG_0_I4132"],
        "SD_0": ["SD_0_Fd3m_Symmetry", "SD_0_Fd3m"],
        "SP_0": ["SP_0_Pm3m_Symmetry", "SP_0_Pm3m"],
        "O70_C":["O70_C_Fddd_Symmetry", "O70_C_Fddd"],
        "SD_1": ["SD_1_Fd3m_Symmetry", "SD_1_Fd3m"],
        "SP_0_64^3": ["SP_0_64^3", "SP_Pm3m"],
        "SP_1_64^3": ["SP_1_64^3", "SP_Pm3m"],
    }
def get_sym(s):
    if s in sym_map:
        return sym_map[s]
    else:
        return [s, s]
#
def main():
    f = 0.180
    fa1 = int(500*f/6)
    fa2 = int(500 * f - fa1)
    struct_cal = ["n4s2_DG_64^3"]#,"SP_1_64^3","DG_C_64^3"
    # struct_cal = ["Q220","SP_1"]
    for s in struct_cal:
        logging.info(f"f={f},fa1={fa1},sym={s}")
        sym = get_sym(s)
        work_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Miktoarm_Starlike_A2B2C/k_eq_1.0_and_chi_eq_162/Ns.eq.500_RK2_Method/f_eq_fa_eq_fc_eq_{f:.3f}/ε_eq_{fa1:02d}over{fa2}/{sym[0]}/")
        cee_f90 = "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Miktoarm_Starlike_A2B2C/Computer_Codes/Calculation_of_Entropic_Energies.f90"
        final_files_path = work_path / f"Optimierung_{sym[1]}_Symmetry/RK2_SCFT_Calculations"
        if not final_files_path.is_dir():
            logging.warning(f"{s} dont exist")
            continue
        cal_ee_path = work_path / "Calculation_of_Entropic_Energies"
        cal_ee_path.mkdir(parents=True, exist_ok=True)
        #
        fffa = final_files_path / "final_fluctuating_field_a.dat"
        fffb = final_files_path / "final_fluctuating_field_b.dat"
        fffc = final_files_path / "final_fluctuating_field_c.dat"
        kcao.file_copy(fffa, cal_ee_path)
        kcao.file_copy(fffb, cal_ee_path)
        kcao.file_copy(fffc, cal_ee_path)
        #
        filename = work_path / f"Optimierung_{sym[1]}_Symmetry/Fabrication_of_Parameters_for_RK2_SCFT_Calculations/Fabrication_of_Parameters_for_RK2_SCFT_Calculations.c"
        nx,ny,nz = extract_grid_parameters(filename)
        kcao.file_copy(cee_f90, cal_ee_path)
        cal_ie_file = cal_ee_path / "Calculation_of_Entropic_Energies.f90"
        opt_size_file = work_path / f"Optimization_{sym[1]}_Symmetry/Optimization_of_Space_Length/size_and_free_energy.dat"
        i = get_i(opt_size_file)
        modify_optimization_file(cal_ie_file,s,nx,ny,nz,fa1,fa2,i)
        #
        cmd_cal = "ifx -o kcao Calculation_of_Entropic_Energies.f90 -mcmodel=large -shared-intel -Wl,--no-relax -lfftw3 -lm && nohup ./kcao &"
        kcao.command_run(cmd_cal, cal_ee_path)
        time.sleep(3)

if __name__ == "__main__":
    main()
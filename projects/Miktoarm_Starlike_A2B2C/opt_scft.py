import sys
from pathlib import Path
import time
import logging
import shutil
import json

package_path = "/home/kcao/桌面/python_code/my_work/"
if package_path not in sys.path:
    sys.path.append(package_path)

from parent_pkg import (
    setup_logger,
    get_best_available_gpu,
    command_run,
    file_copy,
    copy_list_files,
    rename_copy,
    update_line,
    modify_optimization_file_unified,
)

setup_logger()
# ===================== 全局默认参数 =====================
DEFAULT = {
    "zeta": "0.1",
    "epsilon": "1.0/pow(10.0,9.0)",
    "chi_ab_dp": "60.0",
    "chi_ac_dp": "162.0",
    "chi_bc_dp": "60.0",
}

# ===================== 【三合一配置】STRUCT_CONFIG+GROUP_CONFIG+STRUCT_TYPE_MAP =====================
STRUCT = {
    # SP 系列
    "SP_1": {
        "grid": {"nblok": 32, "nthread": 32, "ngrid_x": 32, "ngrid_y": 32, "ngrid_z": 32},
        "sym": "SP_1_Pm3m_Symmetry", "size": "sizePm3m", "opt": "SP_1_Pm3m", "rk2": 32},
    "SP_0": {
        "grid": {"nblok": 32, "nthread": 32, "ngrid_x": 32, "ngrid_y": 32, "ngrid_z": 32},
        "sym": "SP_0_Pm3m_Symmetry", "size": "sizePm3m", "opt": "SP_0_Pm3m", "rk2": 32},
    "SP_0_64^3": {
        "grid": {"nblok": 256, "nthread": 256, "ngrid_x": 64, "ngrid_y": 64, "ngrid_z": 64},
        "sym": "SP_0_64^3", "size": "sizePm3m", "opt": "SP_Pm3m", "rk2": 256},
    # 64^3 通用组
    "Q220": {
        "grid": {"nblok": 256, "nthread": 256, "ngrid_x": 64, "ngrid_y": 64, "ngrid_z": 64},
        "sym": "Q220_I43d_Symmetry", "size": "sizeI43d", "opt": "Q220_I43d", "rk2": 256},
    "csBCC": {
        "grid": {"nblok": 256, "nthread": 256, "ngrid_x": 64, "ngrid_y": 64, "ngrid_z": 64},
        "sym": None, "size": None, "opt": None, "rk2": 256},

    "SD_1": {
        "grid": {"nblok": 256, "nthread": 256, "ngrid_x": 64, "ngrid_y": 64, "ngrid_z": 64, "epsilon": 5e-7},
        "sym": "SD_1_Fd3m_Symmetry", "size": "sizeFd3m", "opt": "SD_1_Fd3m", "rk2": 256},
    "SD_0": {
        "grid": {"nblok": 256, "nthread": 256, "ngrid_x": 64, "ngrid_y": 64, "ngrid_z": 64,"epsilon": "5.0/pow(10.0,6.0)","zeta": "0.01"},
        "sym": "SD_0_Fd3m_Symmetry", "size": "sizeFd3m", "opt": "SD_0_Fd3m", "rk2": 256},

    "SG_0": {
        "grid": {"nblok": 256, "nthread": 256, "ngrid_x": 64, "ngrid_y": 64, "ngrid_z": 64},
        "sym": "SG_0_I4132_Symmetry", "size": "sizeI4132", "opt": "SG_0_I4132", "rk2": 256},

    "n6s3": {
        "grid": {"nblok": 256, "nthread": 256, "ngrid_x": 64, "ngrid_y": 64, "ngrid_z": 64, "epsilon": 5e-5},
        "sym": None, "size": None, "opt": None, "rk2": 256},

    # DG 组
    "DG_C": {
        "grid": {"nblok": 108, "nthread": 128, "ngrid_x": 48, "ngrid_y": 48, "ngrid_z": 48},
        "sym": None, "size": None, "opt": None, "rk2": 128},
    "n4s2_DG": {"ref": "DG"},
    "n4s2_DG_64^3": {
        "grid": {"nblok": 256, "nthread": 256, "ngrid_x": 64, "ngrid_y": 64, "ngrid_z": 64,"epsilon": "1.0/pow(10.0,6.0)"},
        "sym": None, "size": None, "opt": None, "rk2": 256},

    # O70 特殊比例
    "O70_C": {
        "grid": {"nblok": 224, "nthread": 256, "ngrid_x": 32, "ngrid_y": 64, "ngrid_z": 112, "epsilon": 5e-6},
        "sym": "O70_C_Fddd_Symmetry", "size": "sizeFddd", "opt": "O70_C_Fddd", "rk2": 256},
    "O70_C34": {
        "grid": {"nblok": 224, "nthread": 256, "ngrid_x": 32, "ngrid_y": 64, "ngrid_z": 112, "epsilon": 5e-6},
        "sym": "O70_C34_Fddd_Symmetry", "size": "sizeFddd", "opt": "O70_C34_Fddd", "rk2": 256},

    # 薄片结构
    "hL": {
        "grid": {"nblok": 30, "nthread": 32, "ngrid_x": 128, "ngrid_y": 60, "ngrid_z": 4},
        "sym": None, "size": None, "opt": None, "rk2": 32},
    "KP_II": {"ref": "hL"},
    "KP_I": {
        "grid": {"nblok": 15, "nthread": 16, "ngrid_x": 64, "ngrid_y": 60, "ngrid_z": 4},
        "sym": None, "size": None, "opt": None, "rk2": 16},
    "12_6_4": {
        "grid": {"nblok": 28, "nthread": 32, "ngrid_x": 64, "ngrid_y": 112, "ngrid_z": 4},
        "sym": None, "size": None, "opt": None, "rk2": 32},
    "hex": {"ref": "12_6_4"},
    "csC6": {"ref": "12_6_4"},
    "6_6_6": {"ref": "12_6_4"},
    "10_6_4": {
        "grid": {"nblok": 21, "nthread": 32, "ngrid_x": 64, "ngrid_y": 84, "ngrid_z": 4},
        "sym": None, "size": None, "opt": None, "rk2": 32},
    "LAM": {
        "grid": {"nblok": 4, "nthread": 4, "ngrid_x": 32, "ngrid_y": 32, "ngrid_z": 4},
        "sym": None, "size": None, "opt": None, "rk2": 4},
    "cs_KP": {"ref": "hL"},
}

# 特殊空间长度结构
SPECIAL_SPACE_LENGTH = {"O70_C", "O70_C34"}

# 固定路径
COMPUTER_CODES_PATH = Path(
    "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Miktoarm_Starlike_A2B2C/Computer_Codes/AB2C/")
MYFILES_PATH = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/myfiles")
BASE_PATH = Path(
    "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Miktoarm_Starlike_A2B2C/")
LOG_FILE = Path("/home/kcao/桌面/python_code/my_work/Miktoarm_Starlike_A2B2C/work.log")
def get_config(name):
    cfg = STRUCT.get(name)
    if not cfg:
        logging.error(f"Unknown name: {name}")
        raise SystemExit(1)
    while "ref" in cfg:
        cfg = STRUCT[cfg["ref"]]
    return cfg
# ===================== 核心功能 =====================
def modify_rk2_file(file_path, name, i, signal, fa1, fa2):
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        cfg = get_config(name)
        final = DEFAULT.copy()
        grid_cfg = cfg.get("grid")
        if grid_cfg and isinstance(grid_cfg, dict):
            final.update({k: str(v) for k, v in grid_cfg.items()})

        for k, v in final.items():
            update_line(lines, k, v)

        if name in SPECIAL_SPACE_LENGTH:
            update_line(lines, "space_length_y", "2.0*space_length_x")
            update_line(lines, "space_length_z", "2.0*sqrt(3.0)*space_length_x")
        else:
            update_line(lines, "space_length_y", "((double)(ngrid_y)/(double)(ngrid_x))*space_length_x")
            update_line(lines, "space_length_z", "((double)(ngrid_z)/(double)(ngrid_x))*space_length_x")

        update_line(lines, "e1bt_chain_length_a", fa2)
        update_line(lines, "z2bt_chain_length_b", 250 - fa2)
        update_line(lines, "signal", signal)

        s = str(i)
        if len(s) == 2:
            update_line(lines, "space_length_x", f"{i / 10.0:.1f}")
        elif len(s) in (3, 4):
            update_line(lines, "space_length_x", f"{i / 100.0:.2f}")
        else:
            update_line(lines, "space_length_x", s)

        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name} | {name}")
    except Exception as e:
        logging.error(f"Error: {e}")

def rk2_compute(name, i, cvd, signal, fa1, fa2, anfangs_path):
    f = (fa1 + fa2) / 500.0
    cfg = get_config(name)

    sym = cfg["sym"] or name
    size = cfg["size"] or f"size{name}"
    opt = cfg["opt"] or name
    rk2 = cfg["rk2"]

    base = BASE_PATH / f"k_eq_1.0_and_chi_eq_162/Ns.eq.500_RK2_Method/f_eq_fa_eq_fc_eq_{f:.3f}/ε_eq_{fa1:02d}over{fa2}"
    work = base / sym
    opti_path = work / f"Optimalisatie_{opt}_Symmetry"
    optim_path = work / f"Optimierung_{opt}_Symmetry"

    if i == 0:
        target = optim_path
        opt_size_file = work / f"Optimization_{opt}_Symmetry/Optimization_of_Space_Length/size_and_free_energy.dat"
        for line in opt_size_file.read_text().splitlines():
            if line.strip().startswith("size="):
                i = float(line.split("=")[1].strip())
                logging.info(f"Read optimal i = {i}")
                break
    else:
        if len(str(i)) == 2:
            target = opti_path / f"{size}_eq_{i / 10.0:.1f}Rg"
        else:
            target = work / f"{size}_eq_{i / 100.0:.2f}Rg"
    # 生成参数
    fop_path = target / "Fabrication_of_Parameters_for_RK2_SCFT_Calculations"
    fop_c = COMPUTER_CODES_PATH / "Fabrication_of_Parameters_for_RK2_SCFT_Calculations.c"
    file_copy(fop_c, fop_path)
    modify_rk2_file(fop_path / fop_c.name, name, i, signal, fa1, fa2)
    command_run("gcc Fabrication_of_Parameters_for_RK2_SCFT_Calculations.c -o kcao && ./kcao", fop_path)
    time.sleep(3)
    # RK2 计算
    rk2_path = target / "RK2_SCFT_Calculations"
    rk2_exe = COMPUTER_CODES_PATH / f"RK2_{rk2:03d}/AB2C_RK2_{rk2:03d}"

    if signal == 1:
        files = [
            ("final_density_field_a.dat", "Anfangs_Density_Field_a.dat"),
            ("final_density_field_b.dat", "Anfangs_Density_Field_b.dat"),
            ("final_density_field_c.dat", "Anfangs_Density_Field_c.dat"),
            ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
            ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat"),
            ("final_fluctuating_field_c.dat", "Anfangs_Fluctuating_Field_c.dat")
        ]
        rename_copy(anfangs_path, rk2_path, files)
    else:
        files = ["Anfangs_Density_Field_a.dat", "Anfangs_Density_Field_b.dat", "Anfangs_Density_Field_c.dat"]
        copy_list_files(anfangs_path, rk2_path, files)

    copy_list_files(fop_path, rk2_path, ["Integer_Parameters.dat", "Real_Parameters.dat"])
    file_copy(rk2_exe, rk2_path)
    command_run(f"CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES={cvd} ./AB2C_RK2_{rk2:03d}", rk2_path)
    #
    time.sleep(1)
    exe_in_target = rk2_path / f"AB2C_RK2_{rk2:03d}"
    exe_in_target.unlink()
    logging.info(f"Deleted executable: {exe_in_target.name}")
    #
    return rk2_path

def optimization(name, min_size, number, fa1, fa2):
    f = (fa1 + fa2) / 500.0
    cfg = get_config(name)
    size = cfg["size"] or f"size{name}"
    sym_opt = cfg["opt"] or name
    struct = cfg["sym"] or name

    base = BASE_PATH / f"k_eq_1.0_and_chi_eq_162/Ns.eq.500_RK2_Method/f_eq_fa_eq_fc_eq_{f:.3f}/ε_eq_{fa1:02d}over{fa2}"
    work = base / struct
    opt_path = work / f"Optimization_{sym_opt}_Symmetry"

    fogufe = opt_path / "Fabrication_of_Groesse_und_Freie_Energie"
    fogufe.mkdir(parents=True, exist_ok=True)
    gufe = fogufe / "Groesse_und_Freie_Energie.dat"
    stufe = fogufe / "Stufe.dat"

    if number == 10:
        start = min_size - 4
        end = min_size + 6
    elif number == 11:
        start = min_size - 5
        end = min_size + 6
    else:
        raise SystemExit("Unknown number")
    # Collect folders to keep and process data in one loop
    keep_folders = set()
    for i in range(start, end):
        folder_name = f"{size}_eq_{i / 100.0:.2f}Rg"
        keep_folders.add(folder_name)

        size_folder = work / folder_name
        src = size_folder / "RK2_SCFT_Calculations/fc_zwei.dat"
        shutil.copy2(src, fogufe / f"fc_zwei_{i}.dat")

        en = float(src.read_text().splitlines()[-1].split()[1])
        st = int(src.read_text().splitlines()[-1].split()[0])

        gufe.open("a").write(f"{i / 100.0:.12f} {en:.15f}\n")
        stufe.open("a").write(f"{st}\n")

    # Prepare optimization files and run
    oosl = opt_path / "Optimization_of_Space_Length"
    file_copy(MYFILES_PATH / "Optimization_of_Space_Length.c", oosl)
    file_copy(gufe, oosl)
    modify_optimization_file_unified(oosl / "Optimization_of_Space_Length.c", start, end)
    command_run("gcc -lm -o kcao Optimization_of_Space_Length.c && ./kcao", oosl)
    time.sleep(1)
    # Clean up unused folders
    for item in work.iterdir():
        if item.is_dir() and item.name.startswith(f"{size}_eq_") and item.name.endswith("Rg"):
            if item.name not in keep_folders:
                try:
                    shutil.rmtree(item)
                    logging.info(f"Deleted unused folder: {item.name}")
                except Exception as e:
                    logging.warning(f"Failed to delete {item.name}: {e}")
    # save result
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"f={f},{name}" + "\n")
        for line in (oosl / "size_and_free_energy.dat").read_text().splitlines():
            f.write(line + "\n")
            print(line)
#
def find_optimal_size_dynamic(name, initial_i, cvd, signal, fa1, fa2, anfangs_path):
    """
    动态寻找最优尺寸：自动爬坡找最小值 + 插值 + 动态生成计算区间
    升级1：自适应初始场，从第二个点开始自动用上一步计算结果作为输入
    升级2：自动检查点是否已存在，存在则跳过计算直接读取数据
    """
    logging.info(f"=== Starting dynamic search | name={name}, f={(fa1 + fa2) / 500} ===")
    data = {}
    i_current = initial_i
    folder_map = {}

    # ===================== 内部小工具：获取当前 i 的输出目录 =====================
    def get_target_folder(idx):
        f_val = (fa1 + fa2) / 500.0
        base = BASE_PATH / f"k_eq_1.0_and_chi_eq_162/Ns.eq.500_RK2_Method/f_eq_fa_eq_fc_eq_{f_val:.3f}/ε_eq_{fa1:02d}over{fa2}"
        cfg = get_config(name)
        sym = cfg["sym"] or name
        size = cfg["size"] or f"size{name}"
        opt = cfg["opt"] or name

        if idx == 0:
            return base / sym / f"Optimierung_{opt}_Symmetry"
        elif len(str(idx)) == 2:
            return base / sym / f"Optimalisatie_{opt}_Symmetry" / f"{size}_eq_{idx / 10.0:.1f}Rg"
        else:
            return base / sym / f"{size}_eq_{idx / 100.0:.2f}Rg"

    # ===================== 内部小工具：计算一个点，自动检查是否已存在 =====================
    def compute_point(idx):
        # 1. 如果已经算过，直接返回
        if idx in data:
            return data[idx]

        target = get_target_folder(idx)
        rk2_path = target / "RK2_SCFT_Calculations"
        fc_file = rk2_path / "fc_zwei.dat"
        # 2. 如果文件已存在 → 直接读取，跳过计算
        if fc_file.exists():
            try:
                line = fc_file.read_text().splitlines()[-1].strip()
                val = float(line.split()[-1])
                data[idx] = val
                folder_map[idx] = target
                logging.info(f"✅ Skip compute i={idx} (already exists) | value={val}")
                return
            except Exception as e:
                logging.warning(f"⚠️ Read failed i={idx}, will recompute: {e}")
        # 3. 文件不存在 → 正常计算
        logging.info(f"🚀 Starting compute i={idx}")
        if idx == i_current or len(data) == 0:
            use_anfangs = anfangs_path
        else:
            nearest_i = sorted(data.keys(), key=lambda x: abs(x - idx))[0]
            use_anfangs = folder_map[nearest_i] / "RK2_SCFT_Calculations"
            logging.info(f"Using adaptive anfangs from i={nearest_i}")

        rk2_path_new = rk2_compute(name, idx, cvd, signal, fa1, fa2, use_anfangs)
        time.sleep(3)

        line = (rk2_path_new / "fc_zwei.dat").read_text().splitlines()[-1].strip()
        val = float(line.split()[-1])

        data[idx] = val
        folder_map[idx] = target
        logging.info(f"Computed i={idx} -> {val}")
    # 1. 逐步寻找最小值点
    while True:
        compute_point(i_current)
        compute_point(i_current - 1)
        compute_point(i_current + 1)

        v_curr = data[i_current]
        v_left = data[i_current - 1]
        v_right = data[i_current + 1]

        if v_left < v_curr and v_left <= v_right:
            i_current -= 1
        elif v_right < v_curr and v_right <= v_left:
            i_current += 1
        else:
            break

    i_min = i_current
    logging.info(f"=== Found minimum point: i={i_min}, value={data[i_min]} ===")
    # 2. 抛物线插值
    x0, x1, x2 = i_min - 1, i_min, i_min + 1
    y0, y1, y2 = data[x0], data[x1], data[x2]
    numerator = y2 - y0
    denominator = 2 * (y2 - 2 * y1 + y0)
    x_opt = i_min - numerator / denominator if abs(denominator) > 1e-6 else i_min
    logging.info(f"=== Interpolated optimal size: {x_opt:.3f} ===")
    # 3. 自动确定区间
    dec_part = int(f"{x_opt:.1f}"[-1])
    left = 4 if dec_part in (4, 5, 6) else 5
    right = 5
    number = left + right + 1

    i_start = i_min - left
    i_end = i_min + right
    logging.info(f"=== Final compute range: i={i_start} ~ {i_end} ===")
    # 4. 补全所有点
    for i in range(i_start, i_end + 1):
        compute_point(i)
    # 输出结果
    logging.info("=== Final results ===")
    for i in sorted(data):
        logging.info(f"{i / 100.0:.2f}  {data[i]}")

    anfangs = get_target_folder(i_min) / "RK2_SCFT_Calculations"
    return i_min, number, anfangs
# ===================== 主函数 =====================
def run_task(f, fa1, name, mode, initial_i, signal, anfangs_path_str):
    fa2 = int(500 * f - fa1)
    anfangs = Path(anfangs_path_str)
    cvd = get_best_available_gpu([0, 1, 2, 3])
    min_size, number = None, None  # mode!=0时需要
    logging.info(f"=== 开始新任务: {name}, f={f}, fa1={fa1}, initial_i={initial_i} ===")
    if mode in (0, "auto"):
        logging.info(f"name={name}, f={(fa1 + fa2) / 500}, initial_i={initial_i}, cvd={cvd}, mode={mode}")
        min_size, number, anfangs = find_optimal_size_dynamic(name, initial_i, cvd, signal, fa1, fa2, anfangs)
    if mode in (1, "auto"):
        optimization(name, min_size, number, fa1, fa2)
    if mode in (2, "auto"):
        p = rk2_compute(name, 0, cvd, signal, fa1, fa2, anfangs)
        time.sleep(3)
        en = (p / "fc_zwei.dat").read_text().splitlines()[-1].split()[1]
        with open(LOG_FILE, "a", encoding="utf-8") as f:
                f.write(f"opt_energy = {en}" + "\n")
        logging.info(f"opt_energy = {en}")
    if mode not in (0, 1, 2, "auto"):
        logging.error(f"Invalid mode: {mode}")


def main():
    # 如果运行命令后面跟了文件名，就用那个文件名；否则默认用 tasks.json
    json_file = sys.argv[1] if len(sys.argv) > 1 else 'tasks.json'

    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            task_queue = json.load(f)
    except FileNotFoundError:
        print(f"未找到 {json_file}，请检查路径！")
        return

    logging.info(f"从 {json_file} 加载了 {len(task_queue)} 个计算任务...")
    #
    for index, task in enumerate(task_queue):
        print(f"\n[{index + 1}/{len(task_queue)}] 执行任务: {task['name']}, f={task['f']}")
        # 加上 try...except 拦截未知错误
        try:
            run_task(
                f=task["f"], fa1=task["fa1"], name=task["name"],
                mode=task["mode"], initial_i=task["initial_i"],
                signal=task["signal"], anfangs_path_str=task["anfangs_path"]
            )
            print(f"✅ 任务 {task['f']} 执行完毕。")
        except Exception as e:
            # 如果算炸了，记录在日志里，程序不会崩溃，而是继续下一个 for 循环
            error_msg = f"❌ 严重错误：任务 f={task['f']} 崩溃，错误信息: {e}"
            print(error_msg)
            logging.error(error_msg)

        time.sleep(5)

if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""
批量准备并启动反向 SCFT 计算流程：
1) 拷贝必要文件
2) 按需编译若干 Fortran/C 程序并后台运行
3) 等待关键输出文件出现后进入下一步
"""

import logging
import os
import shutil
import time
from pathlib import Path

# -------------------- 日志配置 --------------------
logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] %(levelname)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
log = logging.getLogger(__name__)

# -------------------- 全局常量 --------------------
# 所有固定文件/目录集中声明，方便维护
BASE_FILES = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/myfiles")
COMPUTE_ROOT = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0")  # noqa: E501
SPACE_LENGTH_TXT = BASE_FILES / "space_length.txt"

# Fortran / C 源码
F2R_SRC = BASE_FILES / "229_Im3m_Symmetry_F2R.f90"
FOPP_SRC = BASE_FILES / "Fabrication_of_Pressure_Potential_Field.f90"
FOEP_SRC = BASE_FILES / "Fabrication_of_Exchange_Potential_Field.f90"
FOP_C_SRC = BASE_FILES / "Fabrication_of_Parameters_for_CFA_RK2_RSCFT_Calculations.c"
RK2_EXE_SRC = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/Computer_Codes/02_Reverse_SCFT_Calculation/Pseudo_Spectral_Method/RK2_256/AB_RSCFT_CFA_RK2_256")  # noqa: E501

# -------------------- 通用工具 --------------------
def ensure_dir(path: Path) -> Path:
    """确保目录存在，返回 Path 对象。"""
    path.mkdir(parents=True, exist_ok=True)
    return path


def copy_file(src: Path, dst_dir: Path, *, preserve=True):
    """单个文件拷贝，默认保留元数据。"""
    dst = dst_dir / src.name
    method = shutil.copy2 if preserve else shutil.copy
    method(str(src), str(dst))
    log.info("Copied %s -> %s", src, dst)


def copy_files(file_list, src_dir: Path, dst_dir: Path):
    """批量拷贝文件列表，跳过不存在文件。"""
    for fname in file_list:
        if not fname:  # 防空字符串
            continue
        src = src_dir / fname
        if src.is_file():
            copy_file(src, dst_dir)
        else:
            log.warning("Source file not found: %s", src)


def wait_for_file(file_path: Path, *, interval: int = 30, max_wait=None):
    """阻塞直到文件出现或超时。"""
    waited = 0
    while not file_path.exists():
        if max_wait and waited >= max_wait:
            raise TimeoutError(f"{file_path} not found after {max_wait}s")
        log.info("Waiting for %s ... (%ds)", file_path.name, interval)
        time.sleep(interval)
        waited += interval


def run_command(cmd: str, cwd: Path, *, check=True, shell=True):
    """运行 shell 命令（默认抛出异常）。"""
    log.info("Executing: %s  (cwd=%s)", cmd, cwd)
    os.system(f"cd {cwd} && {cmd}")  # 简单写法；可换成 subprocess.run
    # import subprocess; subprocess.run(cmd, shell=shell, cwd=cwd, check=check)


# -------------------- 业务逻辑 --------------------
def read_space_length_map(txt_path: Path) -> dict[int, str]:
    """解析 space_length.txt -> {index: value}。"""
    mapping = {}
    with txt_path.open() as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            idx, val = line.split(maxsplit=1)
            mapping[int(idx)] = val.strip()
    return mapping


def modify_parameter_file(c_file: Path, idx: int, j_val: int, mapping: dict[int, str]):
    """修改 .c 文件中的两行参数。"""
    lines = c_file.read_text().splitlines(keepends=True)
    lines[78] = f" chain_length_a={j_val};\n"                   # 注意下标从 0 开始
    lines[92] = f" space_length_x={mapping[idx]};\n"
    c_file.write_text("".join(lines))
    log.info("Modified %s: chain_length_a=%d, space_length_x=%s", c_file.name, j_val, mapping[idx])


def workflow(i: int, j: int, cvd: int, mapping: dict[int, str]):
    """一次 (i,j) 的完整计算流程。"""
    log.info("Start workflow: i=%d, j=%d, CUDA_VISIBLE_DEVICES=%d", i, j, cvd)

    # 1) 构造目录
    src02 = BASE_FILES / f"FaiA.eq.0{i}over128_P_INIT/02_Generation_of_Starting_Unstable_States/FaiA.eq.0{j}over128_ACB"  # noqa: E501
    dst03 = ensure_dir(COMPUTE_ROOT / f"FaiA.eq.0{i}over128_P_INIT/03_Reverse_SCFT_Calculations/Ns.eq.128_RK2_Method/FaiA.eq.0{j}over128_ACB/CFA_RK2_RSCFT_Calculations")  # noqa: E501

    # 2) 拷贝文件
    copy_files(["Target_Density_Field_a.dat", "Target_Density_Field_b.dat"], src02, dst03)

    # 3) Fluctuating Fields
    foff_dir = ensure_dir(dst03 / "Fabrication_of_Fluctuating_Fields")
    copy_file(F2R_SRC, foff_dir)
    run_command("ifx -o kcao 229_Im3m_Symmetry_F2R.f90 && nohup ./kcao&", foff_dir)
    wait_for_file(foff_dir / "Anfangs_Fluctuating_Field_a.dat", interval=30)

    src_final = BASE_FILES / f"FaiA.eq.0{i}over128_P_INIT/03_Reverse_SCFT_Calculations/FaiA.eq.0{j}over128_ACB"
    copy_files(["final_density_field_a.dat", "final_density_field_b.dat", "final_fluctuating_field_a.dat", "final_fluctuating_field_b.dat"], src_final, foff_dir)  # noqa: E501

    # 4) Pressure & Exchange Potential
    for name, src in [("Pressure", FOPP_SRC), ("Exchange", FOEP_SRC)]:
        subdir = ensure_dir(dst03 / f"Fabrication_of_{name}_Potential_Field")
        copy_files(["Anfangs_Fluctuating_Field_a.dat", "Anfangs_Fluctuating_Field_b.dat"], foff_dir, subdir)
        copy_file(src, subdir)
        run_command(f"ifx -o kcao Fabrication_of_{name}_Potential_Field.f90 && ./kcao", subdir)
        wait_for_file(subdir / f"Anfangs_{name}_Potential_Field.dat", interval=10)
        copy_file(subdir / f"Anfangs_{name}_Potential_Field.dat", dst03)  # 拷回根目录

    # 5) Parameters
    fop_dir = ensure_dir(dst03 / "Fabrication_of_Parameters_for_CFA_RK2_RSCFT_Calculations")
    copy_file(FOP_C_SRC, fop_dir)
    c_file = fop_dir / "Fabrication_of_Parameters_for_CFA_RK2_RSCFT_Calculations.c"
    modify_parameter_file(c_file, i, j, mapping)
    run_command("gcc -lm -o kcao Fabrication_of_Parameters_for_CFA_RK2_RSCFT_Calculations.c && ./kcao", fop_dir)
    wait_for_file(fop_dir / "Integer_Parameters.dat", interval=10)
    copy_files(["Integer_Parameters.dat", "Real_Parameters.dat"], fop_dir, dst03)

    # 6) 拷贝主计算程序并启动
    copy_file(RK2_EXE_SRC, dst03)
    run_command(f"CUDA_VISIBLE_DEVICES={cvd} nohup ./AB_RSCFT_CFA_RK2_256&", dst03)

    log.info("Workflow finished for i=%d j=%d", i, j)


# -------------------- 入口 --------------------
def main():
    mapping = read_space_length_map(SPACE_LENGTH_TXT)
    workflow(i=46, j=33, cvd=0, mapping=mapping)


if __name__ == "__main__":
    main()
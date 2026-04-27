"""
学习新写法
"""
import parent_pkg.my_function as kcao
from pathlib import Path
import time
import logging
#
def modify_file(file_path, i, fa_n):
    file_path = Path(file_path)
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines(keepends=True)
        if fa_n == 2880:
            lines[10] = f"integer,parameter::e1bt_chain_length_a=1200\n"
            lines[12] = f"integer,parameter::z2bt_chain_length_a=120\n"
            lines[14] = f"integer,parameter::d3bt_chain_length_a=120\n"
            lines[16] = f"integer,parameter::v4bt_chain_length_a=120\n"
            lines[18] = f"integer,parameter::f5bt_chain_length_b=76\n"
        elif fa_n == 2976:
            lines[10] = f"integer,parameter::e1bt_chain_length_a=1240\n"
            lines[12] = f"integer,parameter::z2bt_chain_length_a=124\n"
            lines[14] = f"integer,parameter::d3bt_chain_length_a=124\n"
            lines[16] = f"integer,parameter::v4bt_chain_length_a=124\n"
            lines[18] = f"integer,parameter::f5bt_chain_length_b=70\n"
        elif fa_n == 3072:
            lines[10] = f"integer,parameter::e1bt_chain_length_a=1280\n"
            lines[12] = f"integer,parameter::z2bt_chain_length_a=128\n"
            lines[14] = f"integer,parameter::d3bt_chain_length_a=128\n"
            lines[16] = f"integer,parameter::v4bt_chain_length_a=128\n"
            lines[18] = f"integer,parameter::f5bt_chain_length_b=64\n"
        lines[184] = f"space_length_x={i}d0\n"
        file_path.write_text("".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.parent}-----{i}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")
    except Exception as e:
        logging.error(f"Unexpected error: {e}", exc_info=True)
#
log_path = Path(__file__).with_suffix('.log')
kcao.setup_logger()
f90_file = Path("/public/home/gws_ljan_39/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/FaiA.eq.3072over4096_P_INIT/chi_ab_dp.eq.160.0/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.4096_RK2_Method/sizeIm3m.eq.3.71Rg/Dendron_Like_A1A2A4A8B16_Block_Copolymer_Melt_SCFT_RK2_Pseudo_Spectral_Method_OpenMP_CPU_Computation.f90")
source_file_path = Path("/public/home/gws_ljan_39/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/FaiA.eq.2880over4096_P_INIT/chi_ab_dp.eq.160.0/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.4096_RK2_Method/Fabrication_of_Initial_Guesses")
def main():
    fa_n = 3072
    #----------------------------------path------------------------------
    base_path = Path(
        f"/public/home/gws_ljan_39/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/FaiA.eq.{fa_n}over4096_P_INIT/chi_ab_dp.eq.160.0/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.4096_RK2_Method")
    opt_size_file = base_path / "Optimization_D6F_P_Im3m_Symmetry/Optimization_of_Space_Length/size_and_free_energy.dat"
    # ------------------------------get opt size-----------------------------
    lines = Path(opt_size_file).read_text(encoding="utf-8").splitlines()
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("size="):
            i = float(line.split("=", 1)[1].strip())
    #------------------------------copy files--------------------------------
    target_file_path = base_path / f"Optimierung_D6F_P_Im3m_Symmetry"
    target_file_path.mkdir(parents=True, exist_ok=True)
    logging.info(f"Target_file_path:\n {target_file_path}")
    files_to_copy = ["Anfangs_Density_Field_a.dat", "Anfangs_Density_Field_b.dat"]
    kcao.copy_list_files(source_file_path, target_file_path, files_to_copy)
    kcao.file_copy(f90_file, target_file_path)
    #---------------------------------modify---------------------------------
    target_f90_file = target_file_path / "Dendron_Like_A1A2A4A8B16_Block_Copolymer_Melt_SCFT_RK2_Pseudo_Spectral_Method_OpenMP_CPU_Computation.f90"
    modify_file(target_f90_file, i, fa_n)
    #------------------------------cmd---------------------------------
    cmd_f90 = f"ifort -mcmodel=medium -fopenmp -o kcao Dendron_Like_A1A2A4A8B16_Block_Copolymer_Melt_SCFT_RK2_Pseudo_Spectral_Method_OpenMP_CPU_Computation.f90 -L/public/software/mathlib/fftw/3.3.4/double/lib -lfftw3_threads -lfftw3 -lm && export OMP_NUM_THREADS=6 && bsub -q serial -o kcao.out -e kcao.err -n 6 -R 'span[hosts=1]' -J OPT_P{fa_n} ./kcao"
    cmd_path = target_file_path
    kcao.execute_command(cmd_f90, cmd_path)
    time.sleep(3)

if __name__ == "__main__":
    main()
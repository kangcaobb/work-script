"""
学习新写法
"""
import parent_pkg.my_function as kcao
from pathlib import Path
import time
import logging
#
def modify_file(file_path, fa, i):
    file_path = Path(file_path)
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        lines[10] = f"integer,parameter::e1bt_chain_length_a={fa * 10 // 24}"
        lines[12] = f"integer,parameter::z2bt_chain_length_a={fa // 24}"
        lines[14] = f"integer,parameter::d3bt_chain_length_a={fa // 24}"
        lines[16] = f"integer,parameter::v4bt_chain_length_a={fa // 24}"
        lines[18] = f"integer,parameter::f5bt_chain_length_b={(4096 - fa) // 16}"
        if len(str(i)) == 2:
            lines[184] = f"space_length_x={i/10:.01f}d0"
        elif len(str(i)) == 3:
            lines[184] = f"space_length_x={i/100:.02f}d0"
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----{i}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")
    except Exception as e:
        logging.error(f"Unexpected error: {e}", exc_info=True)
#
log_path = Path(__file__).with_suffix('.log')
kcao.setup_logger(log_file=str(log_path), mode='a')
#
def sub_main(fa, fa_2, i):
    #------parameters------
    # fa = 2832
    # fa_2 = 2880
    # i = 350
    logging.info(f"fa = {fa}, fa_2 = {fa_2}, i = {i}\n")
    #----------path----------
    base_path = Path(
        f"/public/home/gws_ljan_39/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16")
    work_path = base_path / f"FaiA.eq.{fa}over4096_P_INIT/chi_ab_dp.eq.169.0/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.4096_RK2_Method"
    if len(str(i)) == 2:
        target_path = work_path / f"Optimalisatie_P_Im3m_Symmetry/sizeIm3m.eq.{i/10:.1f}Rg"
    elif len(str(i)) == 3:
        target_path = work_path / f"sizeIm3m.eq.{i/100:.2f}Rg"
    else:
        raise ValueError(f"error i ------i={i}")
    logging.info(f"target path:\n{target_path}")
    fff_dat_path = base_path / f"FaiA.eq.{fa_2}over4096_P_INIT/chi_ab_dp.eq.160.0/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.4096_RK2_Method/Optimierung_D6F_P_Im3m_Symmetry"
    anfangs_files = [
        ("final_density_field_a.dat", "Anfangs_Density_Field_a.dat"),
        ("final_density_field_b.dat", "Anfangs_Density_Field_b.dat"),
        ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
        ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat")
    ]
    f90_file = Path(
        "/public/home/gws_ljan_39/Myfiles_kcao/python_code/my_work/Dendronlike/Dendron_Like_A1A2A4A8B16_Block_Copolymer_Melt_SCFT_RK2_Pseudo_Spectral_Method_OpenMP_CPU_Computation.f90")
    #-----------final_density_field-------
    kcao.rename_copy(fff_dat_path, target_path, anfangs_files)
    #--------f90_file---------
    kcao.file_copy(f90_file, target_path)
    #-------------modify--------------
    target_f90_file = target_path / f90_file.name
    modify_file(target_f90_file, fa, i)
    #---------------cmd-------------
    cmd_f90 = f"ifort -mcmodel=medium -fopenmp -o kcao Dendron_Like_A1A2A4A8B16_Block_Copolymer_Melt_SCFT_RK2_Pseudo_Spectral_Method_OpenMP_CPU_Computation.f90 -L/public/software/mathlib/fftw/3.3.4/double/lib -lfftw3_threads -lfftw3 -lm && bsub -q serial -o kcao.out -e kcao.err -n 6 -R 'span[hosts=1]' -J {i/100:.2f}P{fa} ./kcao"
    kcao.command_popen(cmd_f90, target_path)

def main():
    fa = 2832
    fa_2 = 2880
    for i in range(344, 357):
        if i == 350:
            continue
        sub_main(fa, fa_2, i)
        time.sleep(30)

if __name__ == "__main__":
    main()
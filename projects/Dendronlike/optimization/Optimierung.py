import parent_pkg.my_function as kcao
from pathlib import Path
import time
import logging
#-------------------logging----------------
kcao.setup_logger()
#-------------------------def---------------------------
def modify_file(file_path, fa, i):
    file_path = Path(file_path)
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        lines[10] = f"integer,parameter::e1bt_chain_length_a={fa * 10 // 24}"
        lines[12] = f"integer,parameter::z2bt_chain_length_a={fa // 24}"
        lines[14] = f"integer,parameter::d3bt_chain_length_a={fa // 24}"
        lines[16] = f"integer,parameter::v4bt_chain_length_a={fa // 24}"
        lines[18] = f"integer,parameter::f5bt_chain_length_b={(4096 - fa) // 16}"
        lines[184] = f"space_length_x={i}d0"
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----{i}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")
    except Exception as e:
        logging.error(f"Unexpected error: {e}", exc_info=True)
#-------------------------path---------------------------------------

def main():
    # ----------------------------parameters---------------------------------
    fa = 3024
    min = 370
    logging.info(f"fa = {fa}, min = {min}\n")
    #---------------------------main_path-----------------------------
    base_path = Path(
        f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/Optimization/")
    work_path = base_path / f"FaiA.eq.{fa}over4096_P_INIT/chi_ab_dp.eq.160.0/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.4096_RK2_Method"
    Optimization_path = work_path / "Optimization_D6F_P_Im3m_Symmetry"
    Optimierung_path = work_path / "Optimierung_D6F_P_Im3m_Symmetry"
    # ---------------------------get opt size------------------
    i = None
    opt_size_file = Optimization_path / "Optimization_of_Space_Length/size_and_free_energy.dat"
    lines = Path(opt_size_file).read_text(encoding="utf-8").splitlines()
    for line in lines:
        line = line.strip()
        if line.startswith("size="):
            i = float(line.split("=", 1)[1].strip())
            break
    # -----------------------------------------
    fff_dat_path = base_path / f"FaiA.eq.{fa}over4096_P_INIT/chi_ab_dp.eq.160.0/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.4096_RK2_Method/sizeIm3m.eq.{min/100:.2f}Rg"
    anfangs_files = [
        ("final_density_field_a.dat", "Anfangs_Density_Field_a.dat"),
        ("final_density_field_b.dat", "Anfangs_Density_Field_b.dat"),
        ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
        ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat")
    ]
    f90_file = Path(
        "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/public_files/optimization/Dendron_Like_A1A2A4A8B16_Block_Copolymer_Melt_SCFT_RK2_Pseudo_Spectral_Method_OpenMP_CPU_Computation.f90")
    target_path = Optimierung_path
    # -----------final_density_field-------
    kcao.rename_copy(fff_dat_path, target_path, anfangs_files)
    # --------f90_file---------
    kcao.file_copy(f90_file, target_path)
    # -------------modify--------------
    target_f90_file = target_path / f90_file.name
    modify_file(target_f90_file, fa, i)
    # --------------sh-------------
    kcao_sh = Path(
        "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/public_files/optimization/kcao.sh")
    kcao.file_copy(kcao_sh, target_path)
    # ---------------cmd-------------
    cmd_sh = f"chmod +x ./kcao.sh && ./kcao.sh kcao 6"
    kcao.command_popen(cmd_sh, target_path)
    time.sleep(5)

if __name__ == "__main__":
    main()

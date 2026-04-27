import parent_pkg.my_function as kcao
from pathlib import Path
kcao.setup_logger()
import time

def plot(i, chi):
    #---------------------
    base_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.{chi}.0/00_Preparation_of_Initial_Equilibrium_Mesophase/number_of_basis_functions.eq.502/")
    plot_path = base_path / "Plot"
    final_files_path = base_path / "BI_Spectral_SCFT_Calculations"
    f2r_exe = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/public_files/229_Im3m_Symmetry_F2R/229_Im3m_Symmetry_F2R")
    final_files = [
        "final_density_field_a.dat",
        "final_density_field_b.dat",
        "final_fluctuating_field_a.dat",
        "final_fluctuating_field_b.dat"
    ]
    #-----------------------
    kcao.file_copy(f2r_exe, plot_path)
    kcao.copy_list_files(final_files_path, plot_path, final_files)
    cmd = "nohup ./229_Im3m_Symmetry_F2R &"
    kcao.command_popen(cmd, plot_path)

def main():
    i = 3072
    for chi in range(161, 171):
        plot(i, chi)
        time.sleep(60)

if __name__ == "__main__":
    main()

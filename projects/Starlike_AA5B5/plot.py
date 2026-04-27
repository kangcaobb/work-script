import parent_pkg.my_function as kcao
from pathlib import Path
import logging
kcao.setup_logger()
#------------logging-----------
log_path = Path(__file__).with_suffix('.log')
kcao.setup_logger()

def sub_main(i) -> None:
    #---------------------
    plot_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{i}over2336_P_INIT/00_Preparation_of_Initial_Equilibrium_Mesophase/number_of_basis_functions.eq.502/Plot")
    f90_file = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.1166over2336_P_INIT/00_Preparation_of_Initial_Equilibrium_Mesophase/number_of_basis_functions.eq.502/Plot/kcao")
    final_files_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{i}over2336_P_INIT/00_Preparation_of_Initial_Equilibrium_Mesophase/number_of_basis_functions.eq.502/BI_Spectral_SCFT_Calculations/")
    final_files = [
        "final_density_field_a.dat",
        "final_density_field_b.dat",
        "final_fluctuating_field_a.dat",
        "final_fluctuating_field_b.dat"
    ]
    #-----------------------
    kcao.file_copy(f90_file, plot_path)
    kcao.copy_list_files(final_files_path, plot_path, final_files)
    cmd = "nohup ./kcao&"
    kcao.command_popen(cmd, plot_path)

def main():
    for i in range(1176, 1246 + 1, 5):
        sub_main(i)


if __name__ == "__main__":
    main()

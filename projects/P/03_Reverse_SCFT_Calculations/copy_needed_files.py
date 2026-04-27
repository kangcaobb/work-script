import parent_pkg.my_function as kcao
from pathlib import Path
import logging
#-----------------logging------------
log_path = Path(__file__).with_suffix('.log')
kcao.setup_logger()
#------------------------
def sub_main(i, j):
    #--------parameters------
    # i = 64
    # j = 63
    #-----------------path-------------
    lineare_ab_path = Path("/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB")
    dp_path = lineare_ab_path / "chi_ab_dp.eq.23.0_DP"
    p_path = lineare_ab_path / "chi_ab_dp.eq.23.0_P"
    target_path = Path("/public3/kcao/My_files/temp")
    if i > j:
        abc = "CAB"
    elif i < j:
        abc = "ABC"
    else:
        raise Exception(f"Error: i = j = {i}")
    #-----------------final_fluctuating_field--------------
    fff_dat_path = p_path / f"FaiA.eq.0{i}over128_P_INIT/00_Preparation_of_Initial_Metastable_Mesostructure/number_of_basis_functions.eq.502/BI_Spectral_SCFT_Calculations"
    fff_dats = ["final_fluctuating_field_a.dat","final_fluctuating_field_b.dat"]
    target_fff_path = target_path / f"chi_ab_dp.eq.23.0_DP/FaiA.eq.0{i}over128_DP_INIT/00_Preparation_of_Initial_Metastable_Mesostructure/number_of_basis_functions.eq.502/BI_Spectral_SCFT_Calculations"
    kcao.copy_list_files(fff_dat_path, target_fff_path, fff_dats)
    #----------------------Target_Density_Field----------
    tdf_dat_path = dp_path / f"FaiA.eq.0{i}over128_DP_INIT/02_Generation_of_Starting_Unstable_States/number_of_basis_functions.eq.502/FaiA.eq.{j:03d}over128_{abc}/Spectral_SCFT_Calculation"
    tdf_dats = ["Target_Density_Field_a.dat", "Target_Density_Field_b.dat"]
    target_tdf_path = target_path / f"chi_ab_dp.eq.23.0_DP/FaiA.eq.0{i}over128_DP_INIT/02_Generation_of_Starting_Unstable_States/number_of_basis_functions.eq.502/FaiA.eq.{j:03d}over128_{abc}/Spectral_SCFT_Calculation"
    kcao.copy_list_files(tdf_dat_path, target_tdf_path, tdf_dats)

def main() -> None:
    #
    for i in range(32, 75):
        for j in range(23, 105):
            if i == j:
                continue
            sub_main(i, j)
    print("ALL DONE")

if __name__ == "__main__":
    main()

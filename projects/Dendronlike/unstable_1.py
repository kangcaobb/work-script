import parent_pkg.my_function as kcao
from pathlib import Path
import logging
#---------def-----------
def modify_file(file_path, i, j, abc):
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        if abc == "C1A1A2A4A8B16":
            if i == 2880:
                lines[46] = f" space_length=3.55102733266831;"
            elif i == 2976:
                lines[46] = f" space_length=3.64595209167352;"
            elif i == 3072:
                lines[46] = f" space_length=3.75552366017632;"
            else:
                raise Exception(f"Eorror in line i = {i}")
            lines[48] = f" e1g_fc={i - j}.0/4096.0;"
            lines[50] = f" e1g_fa={j - i*14//24}.0/4096.0;"
            lines[52] = f" z2g_fa={i//24}.0/4096.0;"
            lines[54] = f" d3g_fa={i//24}.0/4096.0;"
            lines[56] = f" v4g_fa={i//24}.0/4096.0;"
            lines[58] = f" f5g_fb={(4096-i)//16}.0/4096.0;"
        else:
            raise Exception(f"Eorror in abc = {abc}")
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----i={i}, abc = {abc}, j={j}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")
#-----------------logging------------
log_path = Path(__file__).with_suffix('.log')
kcao.setup_logger()
#-----------------------------------
def sub_main(i, j, cvd, abc):
    #------------path----------
    if abc == "C1A1A2A4A8B16":
        abc_program = Path("/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/Computer_Codes/01_Starting_Unstable_State/Spectral_Method/Nonhexagonal_Lattice/05_Type_Fuenf/01_C1A1A2A4A8B16/C1A1A2A4A8B16")
    else:
        raise Exception(f"Unknown abc {abc}")
    logging.info(f"i = {i}, abc = {abc}, j = {j}, cvd = {cvd}")
    common_path = Path("/public3/kcao/My_files/commonly_used_data")
    base_path = Path("/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16")
    work_path = base_path / f"FaiA.eq.{i:04d}over4096_P_INIT/chi_ab_dp.eq.160.0/02_Generation_of_Starting_Unstable_States/number_of_basis_functions.eq.502/PhiA.eq.{j:04d}over4096_{abc}"
    #----------------Fabrication_of_Parameters_for_Spectral_SCFT_Calculation---------
    fop_path = work_path / "Fabrication_of_Parameters_for_Spectral_SCFT_Calculation"
    fop_c_path = Path(f"/public3/kcao/My_files/commonly_used_data/Dendronlike/fop_1/{abc}/Fabrication_of_Parameters_for_Spectral_SCFT_Calculation.c")
    kcao.file_copy(fop_c_path, fop_path)
    fop_c = fop_path / "Fabrication_of_Parameters_for_Spectral_SCFT_Calculation.c"
    modify_file(fop_c, i, j, abc)
    cmd_fop = "gcc -lm -o kcao Fabrication_of_Parameters_for_Spectral_SCFT_Calculation.c && ./kcao"
    kcao.execute_command(cmd_fop, fop_path)
    rp_dat = fop_path / "Real_Parameters.dat"
    kcao.wait_for_file(rp_dat, interval=5, max_wait=30)
    #--------------------Spectral_SCFT_Calculation----------------
    ssc_path = work_path / "Spectral_SCFT_Calculation"
    final_fluctuations_path = base_path / f"FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.160.0/00_Preparation_of_Initial_Equilibrium_Mesophase/number_of_basis_functions.eq.502/BI_Spectral_SCFT_Calculations"
    base_function = [
        "lambda.dat",
        "indices_of_i.dat",
        "indices_of_j.dat",
        "indices_of_k.dat",
        "gamma_matrix.dat"
    ]
    parameters = ["Integer_Parameters.dat", "Real_Parameters.dat"]
    final_fluctuations = ["final_fluctuating_field_a.dat","final_fluctuating_field_b.dat"]
    kcao.file_copy(abc_program, ssc_path)
    kcao.copy_list_files(common_path, ssc_path, base_function)
    kcao.copy_list_files(fop_path, ssc_path, parameters)
    kcao.copy_list_files(final_fluctuations_path, ssc_path, final_fluctuations)
    cmd_ssc = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./{abc} &"
    kcao.execute_command(cmd_ssc, ssc_path)

def main() -> None:
    i = 2880  # 原fa,2880,2976,3072
    cvd = 5
    abc = "C1A1A2A4A8B16"  # C1A1A2A4A8B16,C1C2A2A4A8B16
    for j in range(1777, 1778):
        sub_main(i, j, cvd, abc)
        target_path = Path(f"/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.160.0/02_Generation_of_Starting_Unstable_States/number_of_basis_functions.eq.502/PhiA.eq.{j:04d}over4096_{abc}/Spectral_SCFT_Calculation")
        tdf_dat = target_path / "Target_Density_Field_b.dat"
        kcao.wait_for_file(tdf_dat, interval=10, max_wait=120)
        files_to_delete = [
            "C1A1A2A4A8B16",
            "C1A2A4A8B16",
            "C1C2A2A4A8B16",
            "C1C2A4A8B16",
            "C1C2C4A4A8B16",
            "C1C2C4A8B16",
            "C1C2C4C8A8B16",
            "gamma_matrix.dat",
            "indices_of_i.dat",
            "indices_of_j.dat",
            "indices_of_k.dat"
        ]
        kcao.delete_specific_files(target_path, files_to_delete)

if __name__ == "__main__":
    main()
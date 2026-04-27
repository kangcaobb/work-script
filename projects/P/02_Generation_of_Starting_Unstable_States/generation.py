import parent_pkg.my_function as kcao
from pathlib import Path
import logging
#---------def-----------
def modify_file(file_path, file_dict, i, j):
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        lines[40] = f" space_length={file_dict.get(str(i))};"
        lines[42] = f" fa={j}.0/128.0;"
        lines[44] = f" fc={i}.0/128.0-fa;"
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----i={i}, j={j}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")
#-----------------------------
def sub_main(i, j, cvd):
    #--------parameters--------
    # i = 65 #原fa
    # j = i - 1 #22到105,有增大的也有减少的
    # cvd = 7
    #------------path----------
    common_path = Path("/public3/kcao/My_files/commonly_used_data")
    work_path = Path(f"/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0_P/FaiA.eq.0{i}over128_P_INIT/02_Generation_of_Starting_Unstable_States/number_of_basis_functions.eq.502/FaiA.eq.0{j}over128_ACB")
    space_length_txt = Path(
        "/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0_P/space_length.txt")
    #----------------Fabrication_of_Parameters_for_Spectral_SCFT_Calculation---------
    fop_path = work_path / "Fabrication_of_Parameters_for_Spectral_SCFT_Calculation"
    fop_c_path = common_path / "02generation" / "Fabrication_of_Parameters_for_Spectral_SCFT_Calculation.c"
    kcao.file_copy(fop_c_path, fop_path)
    fop_c = fop_path / "Fabrication_of_Parameters_for_Spectral_SCFT_Calculations.c"
    file_dict = kcao.read_file(space_length_txt)
    modify_file(fop_c, file_dict, i, j)
    cmd_fop = "gcc -lm -o kcao Fabrication_of_Parameters_for_Spectral_SCFT_Calculations.c && ./kcao"
    kcao.execute_command(cmd_fop, fop_path)
    rp_dat = fop_path / "Real_Parameters.dat"
    kcao.wait_for_file(rp_dat, interval=5, max_wait=30)
    #--------------------Spectral_SCFT_Calculation----------------
    ssc_path = work_path / "Spectral_SCFT_Calculation"
    final_fluctuations_path = Path(f"/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0_P/FaiA.eq.0{i}over128_P_INIT/00_Preparation_of_Initial_Metastable_Mesostructure/number_of_basis_functions.eq.502/BI_Spectral_SCFT_Calculations")
    if j < i:
        acb_program = Path("/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/Computer_Codes/01_Starting_Unstable_State/Spectral_Method/Nonhexagonal_Lattice/Decreasing_Case/ACB")
    elif i < j:
        acb_program = Path(
            "/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/Computer_Codes/01_Starting_Unstable_State/Spectral_Method/Nonhexagonal_Lattice/Increasing_Case/ACB")
    else:
        raise Exception(f"Error: i = j")
    base_function = [
        "lambda.dat",
        "indices_of_i.dat",
        "indices_of_j.dat",
        "indices_of_k.dat",
        "gamma_matrix.dat"
    ]
    parameters = ["Integer_Parameters.dat", "Real_Parameters.dat"]
    final_fluctuations = ["final_fluctuating_field_a.dat","final_fluctuating_field_b.dat"]
    kcao.file_copy(acb_program, ssc_path)
    kcao.copy_list_files(common_path, ssc_path, base_function)
    kcao.copy_list_files(fop_path, ssc_path, parameters)
    kcao.copy_list_files(final_fluctuations_path, ssc_path, final_fluctuations)
    cmd_ssc = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./ACB &"
    kcao.execute_command(cmd_ssc, ssc_path)

def main() -> None:
    i = 65
    cvd = 0
    for j in range(22, 23):
        sub_main(i, j, cvd)

if __name__ == "__main__":
    main()

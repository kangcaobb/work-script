import parent_pkg.my_function as kcao
from pathlib import Path
import logging
#-----------------logging------------
log_path = Path(__file__).with_suffix('.log')
kcao.setup_logger()
#-----------------def-----------------------
def modify_file(file_path, file_dict, i, j):
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        lines[64] = f" space_length={file_dict.get(str(i))};"
        if i > j:
            lines[66] = f" e1bt_fb={i-j}.0/128.0;"
            lines[68] = f" z2bt_fa={i}.0/128.0-e1bt_fb;"
        elif i < j:
            lines[66] = f" d3bt_fa={j-i}.0/128.0;"
            lines[68] = f" e1bt_fa={i}.0/128.0;"
        else:
            raise Exception(f"Error: i = j = {i}")
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----i={i}, j={j}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")

def sub_main(i, j, cvd) -> None:
    #-------------------------path-----------------------
    if i > j:
        abc = "CAB"
        ab = "BAB"
    elif i < j:
        abc = "ABC"
        ab = "ABA"
    else:
        raise Exception(f"Error: i = j = {i}")
    chi_dp_path = Path("/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0_DP")
    work_path = chi_dp_path / f"FaiA.eq.0{i}over128_DP_INIT/04_Prediction_of_SCFT_Calculations/number_of_basis_functions.eq.502/FaiA.eq.{j:03d}over128_{abc}"
    common_path = Path("/public3/kcao/My_files/commonly_used_data")
    space_length_txt = common_path / "space_length.txt"
    #-----------------------Fabrication_of_Parameters_for_PI_Spectral_SCFT_Calculations----------------
    fop_path = work_path / "Fabrication_of_Parameters_for_PI_Spectral_SCFT_Calculations"
    fop_c_path = common_path / f"{ab}/Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations.c"
    kcao.file_copy(fop_c_path, fop_path)
    fop_c = fop_path / "Fabrication_of_Parameters_for_PI_Spectral_SCFT_Calculations.c"
    file_dict = kcao.read_file(space_length_txt)
    modify_file(fop_c, file_dict, i, j)
    cmd_fop = "gcc -lm -o kcao Fabrication_of_Parameters_for_PI_Spectral_SCFT_Calculations.c && ./kcao"
    kcao.execute_command(cmd_fop, fop_path)
    rp_dat = fop_path / "Real_Parameters.dat"
    kcao.wait_for_file(rp_dat, interval=5, max_wait=30)
    #-----------------------PI_Spectral_SCFT_Calculations------------
    pi_path = work_path / "PI_Spectral_SCFT_Calculations"
    pi_program_path = Path(f"")
    fff_dat_path = chi_dp_path / f"FaiA.eq.0{i}over128_P_INIT/03_Reverse_SCFT_Calculations/number_of_basis_functions.eq.502/FaiA.eq.{j:03d}over128_{abc}/BI_Spectral_RSCFT_Calculations"
    file_mapping = [
        ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
        ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat"),
        ("final_density_field_a.dat", "Anfangs_Density_Field_a.dat"),
        ("final_density_field_b.dat", "Anfangs_Density_Field_b.dat")
    ]
    base_function = [
        "lambda.dat",
        "indices_of_i.dat",
        "indices_of_j.dat",
        "indices_of_k.dat",
        "gamma_matrix.dat"
    ]
    parameters = ["Integer_Parameters.dat", "Real_Parameters.dat"]
    kcao.copy_list_files(common_path, pi_path, base_function)
    kcao.copy_list_files(fop_path, pi_path, parameters)
    kcao.rename_copy(fff_dat_path, pi_path, file_mapping)
    kcao.file_copy(pi_program_path, pi_path)
    cmd_pi = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./ &"
    kcao.execute_command(cmd_pi, pi_path)

def main():
    i = 74
    j = 73
    cvd = 0
    sub_main(i, j, cvd)


if __name__ == "__main__":
    main()

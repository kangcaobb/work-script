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
        lines[48] = f" space_length={file_dict.get(str(i))};"
        if i > j:
            lines[50] = f" e1bt_fb={i-j}.0/128.0;"
            lines[52] = f" z2bt_fa={i}.0/128.0-e1bt_fb;"
        elif i < j:
            lines[50] = f" d3bt_fa={j-i}.0/128.0;"
            lines[53] = f" e1bt_fa={i}.0/128.0;"
        else:
            raise Exception(f"Error: i = j = {i}")
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----i={i}, j={j}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")

def sub_main(i, j, cvd, bi_program) -> None:
    #----------------------parameters----------------------
    # i = 64
    # j = 63
    # cvd = 0
    # bi_program = "Broyden_Iterations" #Broyden_Iteraties or Broyden_Iterations
    #-------------------------path-----------------------
    if i > j:
        abc = "CAB"
        ab = "BAB"
        bi = j + 1
    elif i < j:
        abc = "ABC"
        ab = "ABA"
        bi = j - 1
    else:
        raise Exception(f"Error: i = j = {i}")
    work_path = Path(
        f"/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0_DP/FaiA.eq.0{i}over128_DP_INIT/03_Reverse_SCFT_Calculations/number_of_basis_functions.eq.502/FaiA.eq.{j:03d}over128_{abc}")
    common_path = Path("/public3/kcao/My_files/commonly_used_data")
    space_length_txt = common_path / "space_length.txt"
    #-----------------------Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations-----------
    fop_path = work_path / "Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations"
    fop_c_path = common_path / "DP/Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations.c"
    kcao.file_copy(fop_c_path, fop_path)
    fop_c = fop_path / "Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations.c"
    file_dict = kcao.read_file(space_length_txt)
    modify_file(fop_c, file_dict, i, j)
    cmd_fop = "gcc -lm -o kcao Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations.c && ./kcao"
    kcao.execute_command(cmd_fop, fop_path)
    rp_dat = fop_path / "Real_Parameters.dat"
    kcao.wait_for_file(rp_dat, interval=5, max_wait=30)
    #-----------------------BI_Spectral_RSCFT_Calculations------------
    bi_path = work_path / "BI_Spectral_RSCFT_Calculations"
    bi_program_path = Path(f"/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/Computercodes/02_Reverse_SCFT_Calculation/Spectral_Method/Nonhexagonal_Lattice/{ab}/{bi_program}/{bi_program}")
    if bi_program == "Broyden_Iterations":
        fff_dat_path = Path(f"/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0_P/FaiA.eq.0{i}over128_P_INIT/00_Preparation_of_Initial_Metastable_Mesostructure/number_of_basis_functions.eq.502/BI_Spectral_SCFT_Calculations")
        file_mapping = [
            ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
            ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat")
        ]
    elif bi_program == "Broyden_Iteraties":
        fff_dat_path = Path(f"/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0_DP/FaiA.eq.0{i}over128_DP_INIT/03_Reverse_SCFT_Calculations/number_of_basis_functions.eq.502/FaiA.eq.{bi:03d}over128_{abc}/BI_Spectral_RSCFT_Calculations")
        file_mapping = [
            ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
            ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat"),
            ("qt.dat", "initial_qt.dat"),
            ("r.dat", "initial_r.dat")
        ]
    else:
        raise Exception(f"Error: bi_program {bi_program} not found.")
    target_dat_path = Path(
        f"/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0_DP/FaiA.eq.0{i}over128_DP_INIT/02_Generation_of_Starting_Unstable_States/number_of_basis_functions.eq.502/FaiA.eq.0{j}over128_CAB/Spectral_SCFT_Calculation")
    base_function = [
        "lambda.dat",
        "indices_of_i.dat",
        "indices_of_j.dat",
        "indices_of_k.dat",
        "gamma_matrix.dat"
    ]
    parameters = ["Integer_Parameters.dat", "Real_Parameters.dat"]
    target_dat = ["Target_Density_Field_a.dat","Target_Density_Field_b.dat"]
    kcao.copy_list_files(common_path, bi_path, base_function)
    kcao.copy_list_files(fop_path, bi_path, parameters)
    kcao.copy_list_files(target_dat_path, bi_path, target_dat)
    kcao.rename_copy(fff_dat_path, bi_path, file_mapping)
    kcao.file_copy(bi_program_path, bi_path)
    cmd_bi = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./{bi_program} &"
    kcao.execute_command(cmd_bi, bi_path)

def main():
    i = 74
    j = 73
    cvd = 0
    bi_program = "Broyden_Iterations" #Broyden_Iteraties or Broyden_Iterations
    sub_main(i, j, cvd, bi_program)


if __name__ == "__main__":
    main()

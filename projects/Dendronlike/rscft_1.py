import parent_pkg.my_function as kcao
from pathlib import Path
import logging
#-----------------logging------------
log_path = Path(__file__).with_suffix('.log')
kcao.setup_logger()
#-----------------def-----------------------
def modify_file(file_path, i, j, abc):
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        if abc == "C1A1A2A4A8B16":
            if i == 2880:
                lines[54] = f" space_length=3.55102733266831;"
            elif i == 2976:
                lines[54] = f" space_length=3.64595209167352;"
            elif i == 3072:
                lines[54] = f" space_length=3.75552366017632;"
            else:
                raise Exception(f"Error in line i = {i}")
            lines[56] = f" e1g_fb={i - j}.0/4096.0;"
            lines[58] = f" e1g_fa={j - i*14//24}.0/4096.0;"
            lines[60] = f" z2g_fa={i // 24}.0/4096.0;"
            lines[62] = f" d3g_fa={i // 24}.0/4096.0;"
            lines[64] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[66] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        else:
            raise Exception(f"Error in abc = {abc}")
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----i={i}, abc = {abc}, j={j}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")
#---------------------------
error_work = "FaiA.eq.1776over4096_C1A1A2A4A8B16/20251118/Ph"
fa = "Fa"
ph = "Ph"
#-------------------
def sub_main(i, j, cvd, abc, bi_program) -> None:
    #-------------------------------------
    bi = j + 1
    #-------------------------main_path-----------------------
    if abc == "C1A1A2A4A8B16":
        bi_type = "01_B1A1A2A4A8B16"
    else:
        raise Exception(f"Unknown abc {abc}")
    logging.info(f"i = {i}, abc = {abc}, j = {j}, cvd = {cvd}")
    base_path = Path("/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16")
    work_path = base_path / f"FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.160.0/03_Reverse_SCFT_Calculations/number_of_basis_functions.eq.502/{error_work}iA.eq.{j:04d}over4096_{abc}"
    common_path = Path("/public3/kcao/My_files/commonly_used_data")
#---------------Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations-----------
    fop_path = work_path / "Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations"
    fop_c_path = common_path / f"Dendronlike/fop_rscft_1/{abc}/Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations.c"
    kcao.file_copy(fop_c_path, fop_path)
    fop_c = fop_path / "Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations.c"
    modify_file(fop_c, i, j, abc)
    cmd_fop = "gcc -lm -o kcao Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations.c && ./kcao"
    kcao.command_run(cmd_fop, fop_path)
    rp_dat = fop_path / "Real_Parameters.dat"
    kcao.wait_for_file(rp_dat, interval=5, max_wait=30)
    #-----------------------BI_Spectral_RSCFT_Calculations------------
    bi_path = work_path / "BI_Spectral_RSCFT_Calculations"
    bi_program_path = Path(f"/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/Computer_Codes/02_Reverse_SCFT_Calculation/Spectral_Method/Nonhexagonal_Lattice/05_Type_Fuenf/{bi_type}/{bi_program}/{bi_program}")
    fff_dat_path = Path(
        f"/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.160.0/03_Reverse_SCFT_Calculations/number_of_basis_functions.eq.502/{fa}iA.eq.{bi:04d}over4096_{abc}/BI_Spectral_RSCFT_Calculations")
    if bi_program == "Broyden_Iterations":
        file_mapping = [
            ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
            ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat")
        ]
    elif bi_program == "Broyden_Iteraties":
        file_mapping = [
            ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
            ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat"),
            ("qt.dat", "initial_qt.dat"),
            ("r.dat", "initial_r.dat")
        ]
    else:
        raise Exception(f"Error: bi_program {bi_program} not found.")
    target_dat_path = Path(
        f"/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.160.0/02_Generation_of_Starting_Unstable_States/number_of_basis_functions.eq.502/{ph}iA.eq.{j:04d}over4096_{abc}/Spectral_SCFT_Calculation")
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
    kcao.command_popen(cmd_bi, bi_path)

def main():
    #------------
    i = 2880  # 原fa,2880,2976,3072
    cvd = 7
    abc = "C1A1A2A4A8B16"
    bi_program = "Broyden_Iteraties"#Broyden_Iterations or Broyden_Iteraties
    flag = False
    for j in range(1791, 1790, -1):
        if flag:
            break
        sub_main(i, j, cvd, abc, bi_program)
        target_path = Path(f"/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.160.0/03_Reverse_SCFT_Calculations/number_of_basis_functions.eq.502/{error_work}iA.eq.{j:04d}over4096_C1A1A2A4A8B16/BI_Spectral_RSCFT_Calculations")
        fff_dat = target_path / "final_fluctuating_field_b.dat"
        kcao.wait_for_file(fff_dat, interval=30, max_wait=7200)
        files_to_delete = [
            "Broyden_Iteraties",
            "Broyden_Iterations",
            "gamma_matrix.dat",
            "indices_of_i.dat",
            "indices_of_j.dat",
            "indices_of_k.dat"
        ]
        kcao.delete_specific_files(target_path, files_to_delete)
        psic_dat = target_path / "difference_psicb.dat"
        for line in psic_dat.read_text().splitlines():
            psic_value = float(line.strip())
            if psic_value > 1E-13:
                logging.warning(f"psic_value {psic_value} exceeds 1E-13!!!!!!")
                flag = True
                break

if __name__ == "__main__":
    main()
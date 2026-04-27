import parent_pkg.my_function as kcao
from pathlib import Path
import logging
import time
#-----------------logging------------
# log_path = Path(__file__).with_suffix('.log')
log_path = "/home/kcao/桌面/prediction.log"
kcao.setup_logger(log_path)
#-----------------def-----------------------
def modify_file(file_path, i, j, abc, file_dict):
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        if abc == "BAAmBm":
            lines[54] = f"space_length={file_dict.get(str(i))}d0"
            lines[56] = f"e1bt_fb={i-j}.d0/4096.d0"
            lines[58] = f"z2bt_fa={j}.d0/4096.d0"
            lines[60] = f"d3bt_fa={(2336 - i) // 5}.d0/4096.d0"
        elif abc == "BAmBm":
            lines[48] = f"space_length={file_dict.get(str(i))}d0"
            lines[50] = f"e1bt_fb={i}.d0/4096.d0"
            lines[52] = f"z2bt_fa={(2336 - i) // 5}.d0/4096.d0"
        elif abc == "BBmAmBm":
            lines[50] = f"Anzahl={(2336-i-j) // 15}*increment"
            lines[62] = f"space_length={file_dict.get(str(i))}d0"
            lines[64] = f"e1bt_fb={i}.d0/4096.d0"
            lines[68] = f"d3bt_fa={(2336 - i) // 5}.d0/4096.d0-vf"
        else:
            raise Exception(f"Error in abc = {abc}")
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----abc = {abc}, i={i}, j={j}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")

def sub_main(i, j, cvd, abc) -> None:
    if abc == "BAAmBm":
        abc_2 = "CAAmBm"
        pi_type = "01_BAAmBm"
        fa = 2336 - i + j
    elif abc == "BAmBm":
        abc_2 = "CAmBm"
        pi_type = "02_BAmBm"
        fa = 2336 - i + j
    elif abc == "BBmAmBm":
        abc_2 = "CCmAmBm"
        pi_type = "03_BBmAmBm"
        fa = j
    else:
        raise Exception(f"Unknown abc {abc}")
    logging.info(f"abc = {abc}, i = {i}, j = {j:04d}, fa = {fa}, cvd = {cvd}")
    #-------------------------main_path-----------------------
    public_files_path = Path(
        "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/public_files/")
    space_length_txt = public_files_path / "space_length.txt"
    work_path = Path(
        f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{i}over2336_P_INIT/04_Prediction_of_SCFT_Calculations/number_of_basis_functions.eq.502/02_Type_Zwei/FaiA.eq.{fa:04d}over4096_{abc_2}/")
#---------------Fabrication_of_Parameters_for_PI_Spectral_SCFT_Calculations-----------
    fop_path = work_path / "Fabrication_of_Parameters_for_PI_Spectral_SCFT_Calculations"
    fop_c_path = public_files_path / f"04/{abc}/Fabrication_of_Parameters_for_PI_Spectral_SCFT_Calculations.f90"
    kcao.file_copy(fop_c_path, fop_path)
    fop_c = fop_path / "Fabrication_of_Parameters_for_PI_Spectral_SCFT_Calculations.f90"
    file_dict = kcao.read_file(space_length_txt)
    modify_file(fop_c, i, j, abc, file_dict)
    cmd_fop = "ifx Fabrication_of_Parameters_for_PI_Spectral_SCFT_Calculations.f90 -o kcao && ./kcao"
    kcao.command_run(cmd_fop, fop_path)
    rp_dat = fop_path / "Real_Parameters.dat"
    kcao.wait_for_file(rp_dat, interval=5, max_wait=30)
    #-----------------------PI_Spectral_SCFT_Calculations------------
    pi_path = work_path / "PI_Spectral_SCFT_Calculations"
    pi_program_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/Computer_Codes/03_Final_Metastable_Mesostructure/Spectral_Method/Nonhexagonal_Lattice/02_Type_Zwei/{pi_type}/Picard_Iterations/Picard_Iterations")
    fff_dat_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{i}over2336_P_INIT/03_Reverse_SCFT_Calculations/number_of_basis_functions.eq.502/02_Type_Zwei/FaiA.eq.{fa:04d}over4096_{abc_2}/BI_Spectral_RSCFT_Calculations/")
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
    kcao.copy_list_files(public_files_path, pi_path, base_function)
    kcao.copy_list_files(fop_path, pi_path, parameters)
    kcao.rename_copy(fff_dat_path, pi_path, file_mapping)
    kcao.file_copy(pi_program_path, pi_path)
    cmd_pi = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./Picard_Iterations &"
    kcao.command_popen(cmd_pi, pi_path)

def main():
    #------------
    abc = "BBmAmBm"
    for i in range(1166, 1167, 5):
        for j in range(555, 400, -15):
            cvd = (j+1) // 3 % 3
            sub_main(i, j, cvd, abc)
            time.sleep(3)

if __name__ == "__main__":
    main()
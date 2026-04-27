import parent_pkg.my_function as kcao
from pathlib import Path
import logging
import time
#-----------------logging------------
# log_path = Path(__file__).with_suffix('.log')
log_path = "/home/kcao/桌面/prediction.log"
kcao.setup_logger()
#-----------------def-----------------------
def modify_file(file_path, i, j, chi, file_dict):
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        if i > j > 7*i//12:
            lines[72] = f" Anzahl={(i - j) // 16}*increment;"
            lines[86] = f" chi_ab_dp={chi}.0;"
            if i == 3072:
                lines[88] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[88] = f" space_length={file_dict.get(str(i))};"
            lines[90] = f" e1g_fb=vf;"
            lines[92] = f" e1g_fa={i * 10 // 24}.0/4096.0-vf;"
            lines[94] = f" z2g_fa={i // 24}.0/4096.0;"
            lines[96] = f" d3g_fa={i // 24}.0/4096.0;"
            lines[98] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[100] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        elif j == 7*i//12:
            lines[66] = f" chi_ab_dp={chi}.0;"
            if i == 3072:
                lines[68] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[68] = f" space_length={file_dict.get(str(i))};"
            lines[70] = f" e1g_fb={i * 10 // 24}.0/4096.0;"
            lines[72] = f" z2g_fa={i // 24}.0/4096.0;"
            lines[74] = f" d3g_fa={i // 24}.0/4096.0;"
            lines[76] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[78] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        elif 7*i//12 > j > i//2:
            lines[72] = f" Anzahl={(7*i - 12*j) // 192}*increment;"
            lines[86] = f" chi_ab_dp={chi}.0;"
            if i == 3072:
                lines[88] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[88] = f" space_length={file_dict.get(str(i))};"
            lines[90] = f" e1g_fb={i * 10 // 24}.0/4096.0;"
            lines[92] = f" z2g_fb=vf;"
            lines[94] = f" z2g_fa={i // 24}.0/4096.0-vf;"
            lines[96] = f" d3g_fa={i // 24}.0/4096.0;"
            lines[98] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[100] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        elif j == i//2:
            lines[66] = f" chi_ab_dp={chi}.0;"
            if i == 3072:
                lines[68] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[68] = f" space_length={file_dict.get(str(i))};"
            lines[70] = f" e1g_fb={i * 10 // 24}.0/4096.0;"
            lines[72] = f" z2g_fb={i // 24}.0/4096.0;"
            lines[74] = f" d3g_fa={i // 24}.0/4096.0;"
            lines[76] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[78] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        elif i//2 > j > i//3:
            lines[72] = f" Anzahl={(i - 2 * j) // 32}*increment;"
            lines[86] = f" chi_ab_dp={chi}.0;"
            if i == 3072:
                lines[88] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[88] = f" space_length={file_dict.get(str(i))};"
            lines[90] = f" e1g_fb={i * 10 // 24}.0/4096.0;"
            lines[92] = f" z2g_fb={i // 24}.0/4096.0;"
            lines[94] = f" d3g_fb=vf;"
            lines[96] = f" d3g_fa={i // 24}.0/4096.0-vf;"
            lines[98] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[100] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        elif j == i//3:
            lines[66] = f" chi_ab_dp={chi}.0;"
            if i == 3072:
                lines[68] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[68] = f" space_length={file_dict.get(str(i))};"
            lines[70] = f" e1g_fb={i * 10 // 24}.0/4096.0;"
            lines[72] = f" z2g_fb={i // 24}.0/4096.0;"
            lines[74] = f" d3g_fb={i // 24}.0/4096.0;"
            lines[76] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[78] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        elif i//3 > j > 0:
            lines[72] = f" Anzahl={(i - 3 * j) // 48}*increment;"
            lines[86] = f" chi_ab_dp={chi}.0;"
            if i == 3072:
                lines[88] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[88] = f" space_length={file_dict.get(str(i))};"
            lines[90] = f" e1g_fb={i * 10 // 24}.0/4096.0;"
            lines[92] = f" z2g_fb={i // 24}.0/4096.0;"
            lines[94] = f" d3g_fb={i // 24}.0/4096.0;"
            lines[96] = f" v4g_fb=vf;"
            lines[98] = f" v4g_fa={i // 24}.0/4096.0-vf;"
            lines[100] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        elif j > i:
            lines[72] = f" Anzahl={(j - i) // 16}*increment;"
            lines[86] = f" chi_ab_dp={chi}.0;"
            if i == 3072:
                lines[88] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[88] = f" space_length={file_dict.get(str(i))};"
            lines[90] = f" e1g_fa={i * 10 // 24}.0/4096.0;"
            lines[92] = f" z2g_fa={i // 24}.0/4096.0;"
            lines[94] = f" d3g_fa={i // 24}.0/4096.0;"
            lines[96] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[98] = f" f5g_fb={(4096 - i) // 16}.0/4096.0-vf;"
            lines[100] = f" f5g_fa=vf;"
        else:
            raise Exception(f"Error in i = {i}, j = {j}")
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----i={i}, j={j}, chi={chi}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")

def sub_main(i, j, cvd, chi) -> None:
    #-------------------------main_path-----------------------
    if i > j > 7 * i // 12:
        abc = "C1A1A2A4A8B16"
        pi_type = "05_Type_Fuenf/01_B1A1A2A4A8B16"
    elif j == 7 * i // 12:
        abc = "C1A2A4A8B16"
        pi_type = "05_Type_Fuenf/02_B1A2A4A8B16"
    elif 7 * i // 12 > j > i // 2:
        abc = "C1C2A2A4A8B16"
        pi_type = "05_Type_Fuenf/03_B1B2A2A4A8B16"
    elif j == i // 2:
        abc = "C1C2A4A8B16"
        pi_type = "05_Type_Fuenf/04_B1B2A4A8B16"
    elif i // 2 > j > i // 3:
        abc = "C1C2C4A4A8B16"
        pi_type = "05_Type_Fuenf/05_B1B2B4A4A8B16"
    elif j == i // 3:
        abc = "C1C2C4A8B16"
        pi_type = "05_Type_Fuenf/06_B1B2B4A8B16"
    elif i // 3 > j > 0:
        abc = "C1C2C4C8A8B16"
        pi_type = "05_Type_Fuenf/07_B1B2B4B8A8B16"
    elif j > i:
        abc = "A1A2A4A8B16C16"
        pi_type = "07_Type_Sieben/A1A2A4A8B16A16"
    else:
        raise ValueError(f"error in i = {i}, j = {j}")
    logging.info(f"i = {i}, chi = {chi}, j = {j}, abc = {abc}, cvd = {cvd}")
    base_path = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16")
    work_path = base_path / f"FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.{chi}.0/04_Prediction_of_SCFT_Calculations/number_of_basis_functions.eq.502/FaiA.eq.{j:04d}over4096_{abc}"
    # work_path = Path(f"/home/kcao/桌面/FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.{chi}.0/FaiA.eq.{j:04d}over4096_{abc}")
    public_files = base_path / "public_files"
    space_length_txt = public_files / "space_length.txt"
#---------------Fabrication_of_Parameters_for_PI_Spectral_SCFT_Calculations-----------
    fop_path = work_path / "Fabrication_of_Parameters_for_PI_Spectral_SCFT_Calculations"
    fop_c_path = public_files / f"fop_pi/{abc}/Fabrication_of_Parameters_for_PI_Spectral_SCFT_Calculations.c"
    kcao.file_copy(fop_c_path, fop_path)
    fop_c = fop_path / "Fabrication_of_Parameters_for_PI_Spectral_SCFT_Calculations.c"
    file_dict = kcao.read_file(space_length_txt)
    modify_file(fop_c, i, j, chi, file_dict)
    cmd_fop = "gcc Fabrication_of_Parameters_for_PI_Spectral_SCFT_Calculations.c -o kcao -lm && ./kcao"
    kcao.command_run(cmd_fop, fop_path)
    rp_dat = fop_path / "Real_Parameters.dat"
    kcao.wait_for_file(rp_dat, interval=5, max_wait=30)
    #-----------------------PI_Spectral_SCFT_Calculations------------
    pi_path = work_path / "PI_Spectral_SCFT_Calculations"
    pi_program_path = base_path / f"Computer_Codes/03_Final_Metastable_Mesostructure/Spectral_Method/Nonhexagonal_Lattice/{pi_type}/Picard_Iterations/Picard_Iterations"
    fff_dat_path = base_path / f"FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.{chi}.0/03_Reverse_SCFT_Calculations/number_of_basis_functions.eq.502/FaiA.eq.{j:04d}over4096_{abc}/BI_Spectral_RSCFT_Calculations"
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
    kcao.copy_list_files(public_files, pi_path, base_function)
    kcao.copy_list_files(fop_path, pi_path, parameters)
    kcao.rename_copy(fff_dat_path, pi_path, file_mapping)
    kcao.file_copy(pi_program_path, pi_path)
    cmd_pi = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./Picard_Iterations &"
    kcao.command_popen(cmd_pi, pi_path)

def main():
    #------------
    i = 3072
    all_j = [1488, 3232]
    # for j in range(2016, 2496 - 1, -16):
    #     all_j.append(j)
    for chi in range(166, 170):
        cvd = chi % 2
        for j in all_j:
            sub_main(i, j, cvd, chi)
            time.sleep(3)

if __name__ == "__main__":
    main()
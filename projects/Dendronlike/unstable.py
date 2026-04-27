import parent_pkg.my_function as kcao
from pathlib import Path
import logging
import time
#---------def-----------
def modify_file(file_path, i, j, chi, file_dict):
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        if i > j > 7*i//12:
            lines[56] = f" Anzahl={(i-j) // 16}*increment;"
            if i == 3072:
                lines[64] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[64] = f" space_length={file_dict.get(str(i))};"
            lines[68] = f" e1g_fa={i * 10 // 24}.0/4096.0-vf;"
            lines[70] = f" z2g_fa={i // 24}.0/4096.0;"
            lines[72] = f" d3g_fa={i // 24}.0/4096.0;"
            lines[74] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[76] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        elif j == 7*i//12 or j == i//2 or j == i//3:
            if i == 3072:
                lines[44] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[44] = f" space_length={file_dict.get(str(i))};"
            lines[46] = f" e1g_fa={i * 10 // 24}.0/4096.0;"
            lines[48] = f" z2g_fa={i // 24}.0/4096.0;"
            lines[50] = f" d3g_fa={i // 24}.0/4096.0;"
            lines[52] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[54] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        elif 7*i//12 > j > i//2:
            lines[56] = f" Anzahl={(7*i - 12*j) // 192}*increment;"
            if i == 3072:
                lines[64] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[64] = f" space_length={file_dict.get(str(i))};"
            lines[66] = f" e1g_fa={i * 10 // 24}.0/4096.0;"
            lines[68] = f" z2g_fc=vf;"
            lines[70] = f" z2g_fa={i // 24}.0/4096.0-vf;"
            lines[72] = f" d3g_fa={i // 24}.0/4096.0;"
            lines[74] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[76] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        elif i//2 > j > i//3:
            lines[56] = f" Anzahl={(i - 2 * j) // 32}*increment;"
            if i == 3072:
                lines[64] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[64] = f" space_length={file_dict.get(str(i))};"
            lines[66] = f" e1g_fa={i * 10 // 24}.0/4096.0;"
            lines[68] = f" z2g_fa={i // 24}.0/4096.0;"
            lines[70] = f" d3g_fc=vf;"
            lines[72] = f" d3g_fa={i // 24}.0/4096.0-vf;"
            lines[74] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[76] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        elif i//3 > j > 0:
            lines[56] = f" Anzahl={(i - 3 * j) // 48}*increment;"
            if i == 3072:
                lines[64] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[64] = f" space_length={file_dict.get(str(i))};"
            lines[66] = f" e1g_fa={i * 10 // 24}.0/4096.0;"
            lines[68] = f" z2g_fa={i // 24}.0/4096.0;"
            lines[70] = f" d3g_fa={i // 24}.0/4096.0;"
            lines[72] = f" v4g_fc=vf;"
            lines[74] = f" v4g_fa={i // 24}.0/4096.0-vf;"
            lines[76] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        elif j > i:
            lines[56] = f" Anzahl={(j - i) // 16}*increment;"
            if i == 3072:
                lines[64] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[64] = f" space_length={file_dict.get(str(i))};"
            lines[66] = f" e1g_fa={i * 10 // 24}.0/4096.0;"
            lines[68] = f" z2g_fa={i // 24}.0/4096.0;"
            lines[70] = f" d3g_fa={i // 24}.0/4096.0;"
            lines[72] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[74] = f" f5g_fb={(4096 - i) // 16}.0/4096.0-vf;"
            lines[76] = f" f5g_fc=vf;"
        else:
            raise Exception(f"Eorror in i = {i}, j = {j}")
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----i={i},j={j}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")
#-----------------logging------------
log_path = Path(__file__).with_suffix('.log')
kcao.setup_logger(log_path)
#-----------------------------------
def sub_main(i, j, cvd, chi):
    if i > j > 7*i//12:
        abc = "C1A1A2A4A8B16"
        abc_type = "05_Type_Fuenf/01_C1A1A2A4A8B16"
    elif j == 7*i//12:
        abc = "C1A2A4A8B16"
        abc_type = "05_Type_Fuenf/02_C1A2A4A8B16"
    elif 7*i//12 > j > i//2:
        abc = "C1C2A2A4A8B16"
        abc_type = "05_Type_Fuenf/03_C1C2A2A4A8B16"
    elif j == i//2:
        abc = "C1C2A4A8B16"
        abc_type = "05_Type_Fuenf/04_C1C2A4A8B16"
    elif i//2 > j > i//3:
        abc = "C1C2C4A4A8B16"
        abc_type = "05_Type_Fuenf/05_C1C2C4A4A8B16"
    elif j == i//3:
        abc = "C1C2C4A8B16"
        abc_type = "05_Type_Fuenf/06_C1C2C4A8B16"
    elif i//3 > j > 0:
        abc = "C1C2C4C8A8B16"
        abc_type = "05_Type_Fuenf/07_C1C2C4C8A8B16"
    elif j > i:
        abc = "A1A2A4A8B16C16"
        abc_type = "07_Type_Sieben/A1A2A4A8B16C16"
    else:
        raise ValueError(f"error in i = {i}, j = {j}")
    logging.info(f"i = {i}, j = {j}, abc = {abc}, cvd = {cvd}, chi = {chi}")
    #---------------------path-----------------
    dendronlike_path = Path(
        "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/")
    public_files_path = dendronlike_path / "public_files"
    space_length_txt = public_files_path / "space_length.txt"
    base_path = dendronlike_path / f"FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.{chi}.0/02_Generation_of_Starting_Unstable_States/number_of_basis_functions.eq.502"
    work_path = base_path / f"FaiA.eq.{j:04d}over4096_{abc}"
    fop_path = work_path / "Fabrication_of_Parameters_for_Spectral_SCFT_Calculation"
    fop_c_path = public_files_path / f"02/fop/{abc}/Fabrication_of_Parameters_for_Spectral_SCFT_Calculation.c"
    ssc_path = work_path / "Spectral_SCFT_Calculation"
    abc_program = dendronlike_path / f"Computer_Codes/01_Starting_Unstable_State/Spectral_Method/Nonhexagonal_Lattice/{abc_type}/{abc}"
    final_fluctuations_path = dendronlike_path / f"FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.{chi}.0/00_Preparation_of_Initial_Equilibrium_Mesophase/number_of_basis_functions.eq.502/BI_Spectral_SCFT_Calculations"
    #----------------Fabrication_of_Parameters_for_Spectral_SCFT_Calculation---------
    kcao.file_copy(fop_c_path, fop_path)
    fop_c = fop_path / "Fabrication_of_Parameters_for_Spectral_SCFT_Calculation.c"
    rp_dat = fop_path / "Real_Parameters.dat"
    if rp_dat.is_file():
        raise FileExistsError(f"file {rp_dat} already exists")
    file_dict = kcao.read_file(space_length_txt)
    modify_file(fop_c, i, j, chi, file_dict)
    cmd_fop = "gcc Fabrication_of_Parameters_for_Spectral_SCFT_Calculation.c -o kcao && ./kcao"
    kcao.command_run(cmd_fop, fop_path)
    kcao.wait_for_file(rp_dat, interval=5, max_wait=30)
    #--------------------Spectral_SCFT_Calculation----------------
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
    kcao.copy_list_files(public_files_path, ssc_path, base_function)
    kcao.copy_list_files(fop_path, ssc_path, parameters)
    kcao.copy_list_files(final_fluctuations_path, ssc_path, final_fluctuations)
    cmd_ssc = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./{abc} &"
    kcao.command_popen(cmd_ssc, ssc_path)
    #
    # return ssc_path

def main() -> None:
    i = 3072
    for chi in [165, 170]:
        for j in range(3248, 3296+1, 16):
            if j == i:
                continue
            cvd = j // 16 % 3
            sub_main(i, j, cvd, chi)
            time.sleep(3)
            # target_path = sub_main(i, j, cvd, chi)
            # tdf_dat = target_path / "Target_Density_Field_b.dat"
            # kcao.wait_for_file(tdf_dat, interval=10, max_wait=120)
            # files_to_delete = [
            #     "A1A2A4A8B16C16",
            #     "C1C2C4C8A8B16",
            #     "C1C2C4A8B16",
            #     "C1C2C4A4A8B16",
            #     "C1C2A4A8B16",
            #     "C1C2A2A4A8B16",
            #     "C1A2A4A8B16",
            #     "C1A1A2A4A8B16",
            #     "gamma_matrix.dat",
            #     "indices_of_i.dat",
            #     "indices_of_j.dat",
            #     "indices_of_k.dat"
            # ]
            # kcao.delete_specific_files(target_path, files_to_delete)

if __name__ == "__main__":
    main()
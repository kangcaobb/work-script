import parent_pkg.my_function as kcao
from pathlib import Path
import logging
import time
#-----------------logging------------
log_path = Path(__file__).with_suffix('.log')
kcao.setup_logger()
#-----------------def-----------------------
def modify_file(file_path, i, j, chi, file_dict):
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        if i > j > 7*i//12:
            lines[62] = f" Anzahl={(i - j) // 16}*increment;"
            lines[70] = f" chi_ab_dp={chi}.0;"
            if i == 3072:
                lines[72] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[72] = f" space_length={file_dict.get(str(i))};"
            lines[74] = f" e1g_fb=vf;"
            lines[76] = f" e1g_fa={i * 10 // 24}.0/4096.0-vf;"
            lines[78] = f" z2g_fa={i // 24}.0/4096.0;"
            lines[80] = f" d3g_fa={i // 24}.0/4096.0;"
            lines[82] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[84] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        elif j == 7*i//12:
            lines[50] = f" chi_ab_dp={chi}.0;"
            if i == 3072:
                lines[52] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[52] = f" space_length={file_dict.get(str(i))};"
            lines[54] = f" e1g_fb={i * 10 // 24}.0/4096.0;"
            lines[56] = f" z2g_fa={i // 24}.0/4096.0;"
            lines[58] = f" d3g_fa={i // 24}.0/4096.0;"
            lines[60] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[62] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        elif 7*i//12 > j > i//2:
            lines[62] = f" Anzahl={(7*i - 12*j) // 192}*increment;"
            lines[70] = f" chi_ab_dp={chi}.0;"
            if i == 3072:
                lines[72] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[72] = f" space_length={file_dict.get(str(i))};"
            lines[74] = f" e1g_fb={i * 10 // 24}.0/4096.0;"
            lines[76] = f" z2g_fb=vf;"
            lines[78] = f" z2g_fa={i // 24}.0/4096.0-vf;"
            lines[80] = f" d3g_fa={i // 24}.0/4096.0;"
            lines[82] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[84] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        elif j == i//2:
            lines[50] = f" chi_ab_dp={chi}.0;"
            if i == 3072:
                lines[52] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[52] = f" space_length={file_dict.get(str(i))};"
            lines[54] = f" e1g_fb={i * 10 // 24}.0/4096.0;"
            lines[56] = f" z2g_fb={i // 24}.0/4096.0;"
            lines[58] = f" d3g_fa={i // 24}.0/4096.0;"
            lines[60] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[62] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        elif i//2 > j > i//3:
            lines[62] = f" Anzahl={(i - 2 * j) // 32}*increment;"
            lines[70] = f" chi_ab_dp={chi}.0;"
            if i == 3072:
                lines[72] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[72] = f" space_length={file_dict.get(str(i))};"
            lines[74] = f" e1g_fb={i * 10 // 24}.0/4096.0;"
            lines[76] = f" z2g_fb={i // 24}.0/4096.0;"
            lines[78] = f" d3g_fb=vf;"
            lines[80] = f" d3g_fa={i // 24}.0/4096.0-vf;"
            lines[82] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[84] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        elif j == i//3:
            lines[50] = f" chi_ab_dp={chi}.0;"
            if i == 3072:
                lines[52] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[52] = f" space_length={file_dict.get(str(i))};"
            lines[54] = f" e1g_fb={i * 10 // 24}.0/4096.0;"
            lines[56] = f" z2g_fb={i // 24}.0/4096.0;"
            lines[58] = f" d3g_fb={i // 24}.0/4096.0;"
            lines[60] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[62] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        elif i//3 > j > 0:
            lines[62] = f" Anzahl={(i - 3 * j) // 48}*increment;"
            lines[70] = f" chi_ab_dp={chi}.0;"
            if i == 3072:
                lines[72] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[72] = f" space_length={file_dict.get(str(i))};"
            lines[74] = f" e1g_fb={i * 10 // 24}.0/4096.0;"
            lines[76] = f" z2g_fb={i // 24}.0/4096.0;"
            lines[78] = f" d3g_fb={i // 24}.0/4096.0;"
            lines[80] = f" v4g_fb=vf;"
            lines[82] = f" v4g_fa={i // 24}.0/4096.0-vf;"
            lines[84] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
        elif j > i:
            lines[62] = f" Anzahl={(j - i) // 16}*increment;"
            lines[70] = f" chi_ab_dp={chi}.0;"
            if i == 3072:
                lines[72] = f" space_length={file_dict.get(str(chi))};"
            else:
                lines[72] = f" space_length={file_dict.get(str(i))};"
            lines[74] = f" e1g_fa={i * 10 // 24}.0/4096.0;"
            lines[76] = f" z2g_fa={i // 24}.0/4096.0;"
            lines[78] = f" d3g_fa={i // 24}.0/4096.0;"
            lines[80] = f" v4g_fa={i // 24}.0/4096.0;"
            lines[82] = f" f5g_fb={(4096 - i) // 16}.0/4096.0-vf;"
            lines[84] = f" f5g_fa=vf;"
        else:
            raise Exception(f"Error in i = {i}, j = {j}")
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----i={i}, j={j}, chi={chi}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")

def sub_main(i, j, cvd, bi_program, chi):
    #-------------------------main_path-----------------------
    if i > j > 7*i//12:
        abc = "C1A1A2A4A8B16"
        bi_type = "05_Type_Fuenf/01_B1A1A2A4A8B16"
    elif j == 7*i//12:
        abc = "C1A2A4A8B16"
        bi_type = "05_Type_Fuenf/02_B1A2A4A8B16"
    elif 7*i//12 > j > i//2:
        abc = "C1C2A2A4A8B16"
        bi_type = "05_Type_Fuenf/03_B1B2A2A4A8B16"
    elif j == i//2:
        abc = "C1C2A4A8B16"
        bi_type = "05_Type_Fuenf/04_B1B2A4A8B16"
    elif i//2 > j > i//3:
        abc = "C1C2C4A4A8B16"
        bi_type = "05_Type_Fuenf/05_B1B2B4A4A8B16"
    elif j == i//3:
        abc = "C1C2C4A8B16"
        bi_type = "05_Type_Fuenf/06_B1B2B4A8B16"
    elif i//3 > j > 0:
        abc = "C1C2C4C8A8B16"
        bi_type = "05_Type_Fuenf/07_B1B2B4B8A8B16"
    elif j > i:
        abc = "A1A2A4A8B16C16"
        bi_type = "07_Type_Sieben/A1A2A4A8B16A16"
    else:
        raise ValueError(f"error in i = {i}, j = {j}")
    logging.info(f"i = {i}, j = {j}, abc = {abc}, cvd = {cvd}, chi = {chi}")
    base_path = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/")
    work_path = base_path / f"FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.{chi}.0/03_Reverse_SCFT_Calculations/number_of_basis_functions.eq.502/FaiA.eq.{j:04d}over4096_{abc}"
    common_path = base_path / "public_files"
    space_length_txt = common_path / "space_length.txt"
    fop_path = work_path / "Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations"
    fop_c_path = common_path / f"03/fop_rscft/{abc}/Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations.c"
    bi_path = work_path / "BI_Spectral_RSCFT_Calculations"
    bi_program_path = Path(
        f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/Computer_Codes/02_Reverse_SCFT_Calculation/Spectral_Method/Nonhexagonal_Lattice/{bi_type}/{bi_program}/{bi_program}")
    if bi_program == "Broyden_Iterations":
        fff_dat_path = Path(
                f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.{chi-1}.0/03_Reverse_SCFT_Calculations/number_of_basis_functions.eq.502/FaiA.eq.{j:04d}over4096_{abc}/BI_Spectral_RSCFT_Calculations")
        file_mapping = [
            ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
            ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat")
        ]
    elif bi_program == "Broyden_Iteraties":
        fff_dat_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.{chi}.0/03_Reverse_SCFT_Calculations/number_of_basis_functions.eq.502/FaiA.eq.{j-16:04d}over4096_{abc}/BI_Spectral_RSCFT_Calculations/")
        file_mapping = [
            ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
            ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat"),
            ("qt.dat", "initial_qt.dat"),
            ("r.dat", "initial_r.dat")
        ]
    else:
        raise Exception(f"Error: bi_program {bi_program} not found.")
    target_dat_path = base_path / f"FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.{chi}.0/02_Generation_of_Starting_Unstable_States/number_of_basis_functions.eq.502/FaiA.eq.{j:04d}over4096_{abc}/Spectral_SCFT_Calculation"
#---------------Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations-----------
    kcao.file_copy(fop_c_path, fop_path)
    fop_c = fop_path / fop_c_path.name
    file_dict = kcao.read_file(space_length_txt)
    modify_file(fop_c, i, j, chi, file_dict)
    cmd_fop = "gcc Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations.c -o kcao -lm && ./kcao"
    kcao.command_run(cmd_fop, fop_path)
    rp_dat = fop_path / "Real_Parameters.dat"
    kcao.wait_for_file(rp_dat, interval=5, max_wait=30)
    #-----------------------BI_Spectral_RSCFT_Calculations------------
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
    #
    return bi_path

def main():
    #------------
    i = 3072
    flag = False
    bi_program = "Broyden_Iteraties"#Broyden_Iteraties or Broyden_Iterations
    for chi in [165, 170]:
        for j in range(3248, 3296+1, 16):#7*i//12, i//2, i//3,range(2352+16, 3232+1, 16)
            if flag:
                break
            if j == 7 * i // 12 or j == i // 2 or j == i // 3 or j == i:
                continue
            cvd = j % 3
            target_path = sub_main(i, j, cvd, bi_program, chi)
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
                    logging.warning(f"psic_value {psic_value} > 1E-13!!!!!!")
                    flag = True
                    break
                    # rscft_log = Path("/home/kcao/桌面/rscft.log")
                    # with open(rscft_log, "a") as f:
                    #     f.write(f"i={i},j={j},chi={chi} {psic_value} > 1E-13!\n")

if __name__ == "__main__":
    main()
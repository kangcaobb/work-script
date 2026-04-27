import parent_pkg.my_function as kcao
from pathlib import Path
import time
import logging
#-------------------logging----------------
log_path = Path(__file__).with_suffix('.log')
kcao.setup_logger()
#-----------------------def---------------------
def modify_file(file_path, fa, space_length):
    file_path = Path(file_path)
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        lines[34] = f"fa=0.{fa}d0"
        lines[44] = f"space_length={space_length/100:.2f}d0"
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----fa=0.{fa}, space_length={space_length/100:.2f}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")
    except Exception as e:
        logging.error(f"Unexpected error: {e}", exc_info=True)
#---------------------------main()----------------
def sub_main(fa, space_length, cvd):
    #--------------------path----------------
    chi_path = Path("/home/kcao/6T_1/Microphase_Separation/Miktoarm_Starlike_AA5B5/chi_ab_dp.eq.60.0")
    work_path = chi_path / f"FaiA.eq.0.{fa}/Tau.eq.0.510/A15_A_Pm3n_Symmetry/number_of_basis_functions.eq.501"
    public_path = Path("/home/kcao/6T_1/Microphase_Separation/Miktoarm_Starlike_AA5B5/public_files")
    #----------------------Optimalisatie_of_A15_Pm3n_Symmetry-------------------
    groesse_path = work_path / f"GroessePm3n.eq.{space_length/100:.2f}Rg"
    fop_bi_path = groesse_path / "Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations"
    fop_bi_f90 = public_path / "Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations.f90"
    kcao.file_copy(fop_bi_f90, fop_bi_path)
    modify_file(fop_bi_path / fop_bi_f90.name, fa, space_length)
    cmd_fop_bi = "ifx -o kcao Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations.f90 && ./kcao"
    kcao.command_run(cmd_fop_bi, fop_bi_path)
    time.sleep(1)
    #------------------------BI_Spectral_SCFT_Calculations-----------------------------
    bi_scft_path = groesse_path / "BI_Spectral_SCFT_Calculations"
    broyden_iteraties = Path("/home/kcao/6T_1/Microphase_Separation/Miktoarm_Starlike_AA5B5/Computer_Codes/Spectral_Method/Nonhexagonal_Lattice/Broyden_Iteraties/Broyden_Iteraties")
    rename_files_path = work_path / f"Optimalisatie_of_A15_Pm3n_Symmetry/BI_Spectral_SCFT_Calculations"
    file_mapping = [
        ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
        ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat"),
        ("qt.dat", "initial_qt.dat"),
        ("r.dat", "initial_r.dat")
    ]
    para_files = ["Integer_Parameters.dat", "Real_Parameters.dat"]
    base_function = [
        "lambda.dat",
        "indices_of_i.dat",
        "indices_of_j.dat",
        "indices_of_k.dat",
        "gamma_matrix.dat"
    ]
    kcao.copy_list_files(fop_bi_path, bi_scft_path, para_files)
    kcao.copy_list_files(public_path, bi_scft_path, base_function)
    kcao.rename_copy(rename_files_path, bi_scft_path, file_mapping)
    kcao.file_copy(broyden_iteraties, bi_scft_path)
    cmd_bi = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./Broyden_Iteraties &"
    kcao.command_popen(cmd_bi, bi_scft_path)

def main():
    parameters_path = Path("/home/kcao/桌面/python_code/my_work/Miktoarm_Starlike_AA5B5/parameters.txt")
    file_dict = kcao.read_file(parameters_path)
    fa = int(file_dict.get("fa"))
    min = int(file_dict.get("min"))
    number = int(file_dict.get("number"))
    if number == 11:
        start = min - 5
        end = min + 6
    elif number == 13:
        start = min - 6
        end = min + 7
    elif number == 10:
        start = min - 4
        end = min + 6
    else:
        start = 545
        end = 552
    for space_length in range(start, end):
        cvd = space_length % 2
        cvd = 2 if cvd == 1 else cvd  #cvd += (cvd == 1)
        sub_main(fa, space_length, cvd)

if __name__ == "__main__":
    main()
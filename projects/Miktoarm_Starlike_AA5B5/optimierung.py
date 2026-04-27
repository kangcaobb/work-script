import parent_pkg.my_function as kcao
from pathlib import Path
import time
import logging
#-------------------logging----------------
kcao.setup_logger()
#-------------------------def---------------------------
def modify_file(file_path, fa, i):
    file_path = Path(file_path)
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        lines[34] = f"fa=0.{fa}d0"
        lines[44] = f"space_length={i}d0"
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----fa=0.{fa}, space_length={i}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")
    except Exception as e:
        logging.error(f"Unexpected error: {e}", exc_info=True)
#-------------------------path---------------------------------------

def main():
    # ----------------------------parameters---------------------------------
    parameters_path = Path("/home/kcao/桌面/python_code/my_work/Miktoarm_Starlike_AA5B5/parameters.txt")
    file_dict = kcao.read_file(parameters_path)
    fa = int(file_dict.get("fa"))
    min = int(file_dict.get("min"))
    cvd = 0
    #---------------------------main_path-----------------------------
    chi_path = Path("/home/kcao/6T_1/Microphase_Separation/Miktoarm_Starlike_AA5B5/chi_ab_dp.eq.60.0")
    base_path = chi_path / f"FaiA.eq.0.{fa}/Tau.eq.0.510/A15_A_Pm3n_Symmetry/number_of_basis_functions.eq.501"
    logging.info(f"base_path:\n{base_path}")
    Optimierung_path = base_path / f"Optimierung_of_A15_Pm3n_Symmetry"
    Optimization_path = base_path / f"Optimization_of_A15_Pm3n_Symmetry"
    public_path = Path("/home/kcao/6T_1/Microphase_Separation/Miktoarm_Starlike_AA5B5/public_files")
    # ---------------------------get opt size------------------
    i = None
    opt_size_file = Optimization_path / "Optimization_of_Space_Length/size_and_free_energy.dat"
    lines = Path(opt_size_file).read_text(encoding="utf-8").splitlines()
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("size="):
            i = float(line.split("=", 1)[1].strip())
            break
    # ----------------------Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations-------------------
    fop_bi_f90 = public_path / "Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations.f90"
    fop_bi_path = Optimierung_path / "Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations"
    kcao.file_copy(fop_bi_f90, fop_bi_path)
    modify_file(fop_bi_path / fop_bi_f90.name, fa, i)
    cmd_fop_bi = "ifx -o kcao Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations.f90 && ./kcao"
    kcao.command_run(cmd_fop_bi, fop_bi_path)
    time.sleep(1)
    # -----------------BI_Spectral_SCFT_Calculations--------------
    bi_scft_path = Optimierung_path / "BI_Spectral_SCFT_Calculations"
    broyden_iteraties = Path(
        "/home/kcao/6T_1/Microphase_Separation/Miktoarm_Starlike_AA5B5/Computer_Codes/Spectral_Method/Nonhexagonal_Lattice/Broyden_Iteraties/Broyden_Iteraties")
    rename_files_path = base_path / f"GroessePm3n.eq.{min/100:.2f}Rg/BI_Spectral_SCFT_Calculations"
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

if __name__ == "__main__":
    main()

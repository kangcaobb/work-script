import parent_pkg.my_function as kcao
from pathlib import Path
import time
import logging
#---------def-----------
def modify_file(file_path, i, file_dict):
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        lines[32] = f"space_length={file_dict.get(str(i))}d0"
        lines[34] = f"e1bt_fa={i}.d0/4096.d0"
        lines[36] = f"z2bt_fa={(2336 - i) // 5}.d0/4096.d0"
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----{i}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")
#------------logging-----------
log_path = Path(__file__).with_suffix('.log')
kcao.setup_logger()
#-------------------main-----------
def sub_main(i, cvd):
    #-----------path----------
    preparation_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{i}over2336_P_INIT/00_Preparation_of_Initial_Equilibrium_Mesophase")
    base_path = preparation_path / "number_of_basis_functions.eq.502"
    public_files_path = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/public_files/")
    #----------------Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations----------
    fop_path = base_path / "Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations"
    fop_bi_f90 = public_files_path / "Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations.f90"
    space_length_txt = public_files_path / "space_length.txt"
    kcao.file_copy(fop_bi_f90, fop_path)
    fop_bi_f90 = fop_path / "Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations.f90"
    file_dict = kcao.read_file(space_length_txt)
    modify_file(fop_bi_f90, i, file_dict)
    cmd_fop = "ifx Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations.f90 -o kcao && ./kcao"
    kcao.command_run(cmd_fop, fop_path)
    time.sleep(3)
    #-----------------BI_Spectral_SCFT_Calculations-------
    bi_path = base_path / "BI_Spectral_SCFT_Calculations"
    pi_path = base_path / "PI_Spectral_SCFT_Calculations"
    broyden = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/Computer_Codes/00_Initial_Equilibrium_Mesophase/Spectral_Method/Nonhexagonal_Lattice/Broyden_Iterations//Broyden_Iterations")
    parameters = ["Integer_Parameters.dat", "Real_Parameters.dat"]
    anfangs = [
        ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
        ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat")
    ]
    base_function = [
        "lambda.dat",
        "indices_of_i.dat",
        "indices_of_j.dat",
        "indices_of_k.dat",
        "gamma_matrix.dat"
    ]
    kcao.file_copy(broyden, bi_path)
    kcao.copy_list_files(public_files_path, bi_path, base_function)
    kcao.copy_list_files(fop_path, bi_path, parameters)
    kcao.rename_copy(pi_path, bi_path, anfangs)
    cmd_bi = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./Broyden_Iterations &"
    kcao.command_popen(cmd_bi, bi_path)

def main():
    for i in range(2832, 3024 + 1, 5):
        cvd = i % 3
        sub_main(i, cvd)
        time.sleep(3)

if __name__ == "__main__":
    main()
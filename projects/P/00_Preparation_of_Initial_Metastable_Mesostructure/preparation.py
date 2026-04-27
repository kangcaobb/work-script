import parent_pkg.my_function as kcao
from pathlib import Path
import time
import logging
#---------def-----------
def modify_file(file_path, i, file_dict):
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        lines[39] = f" space_length={file_dict.get(str(i))};"
        lines[41] = f" fa={i}.0/128.0;" #修改xxfile中的某一行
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
    #-----------parameters-------
    # i = 65 #fa
    # cvd = 7
    #-----------path----------
    base_path = Path(f"/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0_P/FaiA.eq.0{i}over128_P_INIT/00_Preparation_of_Initial_Metastable_Mesostructure/number_of_basis_functions.eq.502")
    space_length_txt = Path(
        "/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0_P/space_length.txt")
    #-------Decomposition_of_Quantities------
    doq_path = base_path / "Decomposition_of_Quantities"
    cmd_doq = "ifort -o kcao Decomposition_of_Quantities.f90 && nohup ./kcao&"
    kcao.execute_command(cmd_doq, doq_path)
    time.sleep(30)
    #-------------Fabrication_of_Initial_Guesses---------
    foig_path = base_path / "Fabrication_of_Initial_Guesses"
    final_files = ["final_density_field_a.dat",
                  "final_density_field_b.dat",
                  "final_fluctuating_field_a.dat",
                  "final_fluctuating_field_b.dat"]
    kcao.copy_list_files(doq_path, foig_path, final_files)
    cmd_foig = "ifort -o kcao 229_Im3m_Symmetry_R2F.f90 && nohup ./kcao&"
    kcao.execute_command(cmd_foig, foig_path)
    check_file = foig_path / "Anfangs_Fluctuating_Field_b.dat"
    kcao.wait_for_file(check_file, interval=5)
    time.sleep(5)
    #----------------Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations----------
    fop_path = base_path / "Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations"
    fop_c = Path("/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0_P/FaiA.eq.065over128_P_INIT/00_Preparation_of_Initial_Metastable_Mesostructure/number_of_basis_functions.eq.502/Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations/Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations.c")
    kcao.file_copy(fop_c, fop_path)
    file_dict = kcao.read_file(space_length_txt)
    fop_c_path = fop_path / "Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations.c"
    modify_file(fop_c_path, i, file_dict)
    cmd_fop = "gcc -lm -o kcao Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations.c && ./kcao"
    kcao.execute_command(cmd_fop, fop_path)
    time.sleep(3)
    #-----------------BI_Spectral_SCFT_Calculations-------
    bi_path = base_path / "BI_Spectral_SCFT_Calculations"
    base_function_path = Path("/public3/kcao/My_files/commonly_used_data")
    broyden = Path("/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/Computer_Codes/00_Initial_Equilibrium_Mesophase/Spectral_Method/Nonhexagonal_Lattice/Broyden_Iterations/Broyden_Iterations")
    parameters = ["Integer_Parameters.dat", "Real_Parameters.dat"]
    anfangs = ["Anfangs_Fluctuating_Field_a.dat",
               "Anfangs_Fluctuating_Field_b.dat"]
    base_function = [
        "lambda.dat",
        "indices_of_i.dat",
        "indices_of_j.dat",
        "indices_of_k.dat",
        "gamma_matrix.dat"
    ]
    kcao.file_copy(broyden, bi_path)
    kcao.copy_list_files(base_function_path, bi_path, base_function)
    kcao.copy_list_files(fop_path, bi_path, parameters)
    kcao.copy_list_files(foig_path, bi_path, anfangs)
    cmd_bi = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./Broyden_Iterations &"
    kcao.execute_command(cmd_bi, bi_path)

def main():
    cvd = 7
    for i in range(73, 75):
        #cvd = i % 7
        sub_main(i, cvd)

if __name__ == "__main__":
    main()



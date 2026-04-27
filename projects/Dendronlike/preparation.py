import parent_pkg.my_function as kcao
from pathlib import Path
import time
import logging
#---------def-----------
def modify_file(file_path, i):
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        if i == 2880:
            lines[52] = f" space_length=3.55102733266831;"
            lines[54] = f" e1g_fa=1200.0/4096.0;"
            lines[56] = f" z2g_fa=120.0/4096.0;"
            lines[58] = f" d3g_fa=120.0/4096.0;"
            lines[60] = f" v4g_fa=120.0/4096.0;"
            lines[62] = f" f5g_fb=76.0/4096.0;"
        elif i == 2976:
            lines[52] = f" space_length=3.64595209167352;"
            lines[54] = f" e1g_fa=1240.0/4096.0;"
            lines[56] = f" z2g_fa=124.0/4096.0;"
            lines[58] = f" d3g_fa=124.0/4096.0;"
            lines[60] = f" v4g_fa=124.0/4096.0;"
            lines[62] = f" f5g_fb=70.0/4096.0;"
        elif i == 3072:
            lines[52] = f" space_length=3.75552366017632;"
            lines[54] = f" e1g_fa=1280.0/4096.0;"
            lines[56] = f" z2g_fa=128.0/4096.0;"
            lines[58] = f" d3g_fa=128.0/4096.0;"
            lines[60] = f" v4g_fa=128.0/4096.0;"
            lines[62] = f" f5g_fb=64.0/4096.0;"
        else:
            raise Exception(f"Eorror in line i = {i}")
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
    # i = 2880 #2880,2976,3072
    # cvd = 5
    #-----------path----------
    base_path = Path(f"/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.160.0/00_Preparation_of_Initial_Equilibrium_Mesophase/number_of_basis_functions.eq.502")
    #---------------------Fabrication_of_Initial_Guesses--------------------
    foig_path = base_path / "Fabrication_of_Initial_Guesses"
    #----------------Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations----------
    fop_path = base_path / "Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations"
    fop_c = Path("/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/Computer_Codes/Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations.c")
    # kcao.file_copy(fop_c, fop_path)
    # fop_c_path = fop_path / "Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations.c"
    # modify_file(fop_c_path, i)
    # cmd_fop = "gcc -lm -o kcao Fabrication_of_Parameters_for_BI_Spectral_SCFT_Calculations.c && ./kcao"
    # kcao.execute_command(cmd_fop, fop_path)
    # time.sleep(3)
    #-----------------BI_Spectral_SCFT_Calculations-------
    bi_path = base_path / "BI_Spectral_SCFT_Calculations"
    pi_path = base_path / "PI_Spectral_SCFT_Calculations"
    base_function_path = Path("/public3/kcao/My_files/commonly_used_data")
    broyden = Path("/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/Computer_Codes/00_Initial_Equilibrium_Mesophase/Spectral_Method/Nonhexagonal_Lattice/Broyden_Iterations/Broyden_Iterations")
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
    # kcao.copy_list_files(base_function_path, bi_path, base_function)
    # kcao.copy_list_files(fop_path, bi_path, parameters)
    kcao.rename_copy(pi_path, bi_path, anfangs)
    cmd_bi = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./Broyden_Iterations &"
    kcao.execute_command(cmd_bi, bi_path)

def main():
    cvd = 5
    i = 3072 #2880,2976,3072
    sub_main(i, cvd)

if __name__ == "__main__":
    main()
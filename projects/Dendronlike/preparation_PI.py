import parent_pkg.my_function as kcao
from pathlib import Path
import time
import logging
#---------def-----------
def modify_file(file_path, i, chi, file_dict):
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        lines[66] = f" chi_ab_dp={chi}.0;"
        if i == 2832:
            lines[68] = f" space_length=3.50710636712898;"
        elif i == 2928:
            lines[68] = f" space_length=3.59706334696954;"
        elif i == 3024:
            lines[68] = f" space_length=3.69856237434079;"
        elif i == 3072:
            lines[68] = f" space_length={file_dict.get(str(chi))};"
        else:
            raise ValueError(f"error in i = {i}")
        lines[70] = f" e1g_fa={i * 10 // 24}.0/4096.0;"
        lines[72] = f" z2g_fa={i // 24}.0/4096.0;"
        lines[74] = f" d3g_fa={i // 24}.0/4096.0;"
        lines[76] = f" v4g_fa={i // 24}.0/4096.0;"
        lines[78] = f" f5g_fb={(4096 - i) // 16}.0/4096.0;"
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
def sub_main(i, chi, cvd):
    #-------------------path---------------
    dendronlike_path = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/")
    opt_path = dendronlike_path / f"Optimization/FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.{chi}.0/00_Preparation_of_Initial_Equilibrium_Mesophase/Ns.eq.4096_RK2_Method/Optimierung_D6F_P_Im3m_Symmetry"
    base_path = dendronlike_path / f"FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.{chi}.0/00_Preparation_of_Initial_Equilibrium_Mesophase/number_of_basis_functions.eq.502"
    public_files_path = dendronlike_path / "public_files"
    r2f_f90_exe = public_files_path / "229_Im3m_Symmetry_R2F/229_Im3m_Symmetry_R2F"
    space_length_txt = public_files_path / "space_length_3072.txt"
    foig_path = base_path / "Fabrication_of_Initial_Guesses"
    fop_path = base_path / "Fabrication_of_Parameters_for_PI_Spectral_SCFT_Calculations"
    fop_pi_c = public_files_path / "00/Fabrication_of_Parameters_for_PI_Spectral_SCFT_Calculations.c"
    pi_path = base_path / "PI_Spectral_SCFT_Calculations"
    picard = dendronlike_path / "Computer_Codes/00_Initial_Equilibrium_Mesophase/Spectral_Method/Nonhexagonal_Lattice/Picard_Iterations/Picard_Iterations"
    #---------------------Fabrication_of_Initial_Guesses--------------------
    final_files = ["final_density_field_a.dat",
                   "final_density_field_b.dat",
                   "final_fluctuating_field_a.dat",
                   "final_fluctuating_field_b.dat"]
    kcao.file_copy(r2f_f90_exe, foig_path)
    kcao.copy_list_files(opt_path, foig_path, final_files)
    cmd_foig = "nohup ./229_Im3m_Symmetry_R2F &"
    kcao.command_run(cmd_foig, foig_path)
    check_file = foig_path / "Anfangs_Fluctuating_Field_b.dat"
    kcao.wait_for_file(check_file, interval=5)
    time.sleep(3)
    #----------------Fabrication_of_Parameters_for_PI_Spectral_SCFT_Calculations----------
    kcao.file_copy(fop_pi_c, fop_path)
    fop_pi_c = fop_path / "Fabrication_of_Parameters_for_PI_Spectral_SCFT_Calculations.c"
    file_dict = kcao.read_file(space_length_txt)
    modify_file(fop_pi_c, i, chi, file_dict)
    cmd_fop = "gcc Fabrication_of_Parameters_for_PI_Spectral_SCFT_Calculations.c -o kcao && ./kcao"
    kcao.command_run(cmd_fop, fop_path)
    time.sleep(3)
    #-----------------PI_Spectral_SCFT_Calculations-------
    parameters = ["Integer_Parameters.dat", "Real_Parameters.dat"]
    anfangs = [
        "Anfangs_Density_Field_a.dat",
        "Anfangs_Density_Field_b.dat",
        "Anfangs_Fluctuating_Field_a.dat",
        "Anfangs_Fluctuating_Field_b.dat"
    ]
    base_function = [
        "lambda.dat",
        "indices_of_i.dat",
        "indices_of_j.dat",
        "indices_of_k.dat",
        "gamma_matrix.dat"
    ]
    kcao.file_copy(picard, pi_path)
    kcao.copy_list_files(public_files_path, pi_path, base_function)
    kcao.copy_list_files(fop_path, pi_path, parameters)
    kcao.copy_list_files(foig_path, pi_path, anfangs)
    cmd_bi = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./Picard_Iterations &"
    kcao.command_popen(cmd_bi, pi_path)

def main():
    i = 3072
    for chi in range(162, 171):
        cvd = chi % 3
        sub_main(i, chi, cvd)
        time.sleep(30*60)

if __name__ == "__main__":
    main()
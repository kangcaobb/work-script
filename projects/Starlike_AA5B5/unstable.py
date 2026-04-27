import parent_pkg.my_function as kcao
from pathlib import Path
import logging
#---------def-----------
def modify_file(file_path, i, j, abc, file_dict):
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        if abc == "CAAmBm":
            lines[58] = f" Anzahl={(i - j) // 15}*increment;"
            lines[66] = f" space_length={file_dict.get(str(i))};"
            lines[70] = f" z2bt_fa={i}.0/4096.0-vf;"
            lines[72] = f" d3bt_fa={(2336 - i) // 5}.0/4096.0;"
        elif abc == "CCmAmBm":
            lines[58] = f" Anzahl={(2336-i-j) // 15}*increment;"
            lines[66] = f" space_length={file_dict.get(str(i))};"
            lines[68] = f" e1bt_fa={i}.0/4096.0;"
            lines[72] = f" d3bt_fa={(2336 - i) // 5}.0/4096.0-vf;"
        else:
            raise Exception(f"Eorror in abc = {abc}")
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----i={i}, abc = {abc}, j={j}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")
#-----------------logging------------
log_path = Path(__file__).with_suffix('.log')
kcao.setup_logger()
#-----------------------------------
def sub_main(i, j, cvd, abc):
    if abc == "CAAmBm":
        type = "01_CAAmBm"
    elif abc == "CCmAmBm":
        type = "03_CCmAmBm"
    else:
        raise Exception(f"Unknown abc {abc}")
    logging.info(f"i = {i}, abc = {abc}, j = {j}, cvd = {cvd}")
    #------------path----------
    public_files_path = Path("/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/public_files/")
    space_length_txt = public_files_path / "space_length.txt"
    work_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{i}over2336_P_INIT/02_Generation_of_Starting_Unstable_States/number_of_basis_functions.eq.502/02_Type_Zwei/FaiA.eq.{j:04d}over4096_{abc}/")
    #----------------Fabrication_of_Parameters_for_Spectral_SCFT_Calculation---------
    fop_path = work_path / "Fabrication_of_Parameters_for_Spectral_SCFT_Calculation"
    fop_c_path = public_files_path / f"02/fop/{abc}/Fabrication_of_Parameters_for_Spectral_SCFT_Calculation.c"
    kcao.file_copy(fop_c_path, fop_path)
    fop_c = fop_path / "Fabrication_of_Parameters_for_Spectral_SCFT_Calculation.c"
    file_dict = kcao.read_file(space_length_txt)
    modify_file(fop_c, i, j, abc, file_dict)
    cmd_fop = "gcc Fabrication_of_Parameters_for_Spectral_SCFT_Calculation.c -o kcao && ./kcao"
    kcao.command_run(cmd_fop, fop_path)
    rp_dat = fop_path / "Real_Parameters.dat"
    kcao.wait_for_file(rp_dat, interval=5, max_wait=30)
    #--------------------Spectral_SCFT_Calculation----------------
    ssc_path = work_path / "Spectral_SCFT_Calculation"
    abc_program = Path(
        f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/Computer_Codes/01_Starting_Unstable_State/Spectral_Method/Nonhexagonal_Lattice/02_Type_Zwei/{type}/{abc}")
    final_fluctuations_path = f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{i}over2336_P_INIT/00_Preparation_of_Initial_Equilibrium_Mesophase/number_of_basis_functions.eq.502/BI_Spectral_SCFT_Calculations"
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

def main() -> None:
    abc = "CCmAmBm"
    for i in range(1166, 1166+1, 5):
        for j in range(1140, 400, -15):
            cvd = 0
            sub_main(i, j, cvd, abc)
            target_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{i}over2336_P_INIT/02_Generation_of_Starting_Unstable_States/number_of_basis_functions.eq.502/02_Type_Zwei/FaiA.eq.{j:04d}over4096_{abc}/Spectral_SCFT_Calculation/")
            tdf_dat = target_path / "Target_Density_Field_b.dat"
            kcao.wait_for_file(tdf_dat, interval=10, max_wait=120)
            files_to_delete = [
                "CAAmBm",
                "CCmAmBm",
                "gamma_matrix.dat",
                "indices_of_i.dat",
                "indices_of_j.dat",
                "indices_of_k.dat"
            ]
            kcao.delete_specific_files(target_path, files_to_delete)

if __name__ == "__main__":
    main()
import parent_pkg.my_function as kcao
from pathlib import Path
import logging
#-----------------logging------------
log_path = Path(__file__).with_suffix('.log')
kcao.setup_logger()
#-----------------def-----------------------
def modify_file(file_path, i, j, abc, file_dict):
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        if abc == "BAAmBm":
            lines[40] = f"Anzahl={(i-j) // 15}*increment"
            lines[46] = f"space_length={file_dict.get(str(i))}d0"
            lines[50] = f"z2bt_fa={i}.d0/4096.d0-vf"
            lines[52] = f"d3bt_fa={(2336 - i) // 5}.d0/4096.d0"
        elif abc == "BAmBm":
            lines[32] = f"space_length={file_dict.get(str(i))}d0"
            lines[34] = f"e1bt_fb={i}.d0/4096.d0"
            lines[36] = f"z2bt_fa={(2336 - i) // 5}.d0/4096.d0"
        elif abc == "BBmAmBm":
            lines[40] = f"Anzahl={(2336-i-j) // 15}*increment"
            lines[46] = f"space_length={file_dict.get(str(i))}d0"
            lines[48] = f"e1bt_fb={i}.d0/4096.d0"
            lines[52] = f"d3bt_fa={(2336 - i) // 5}.d0/4096.d0-vf"
        else:
            raise Exception(f"Error in abc = {abc}")
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name}-----abc = {abc}, i={i}, j={j}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")

def sub_main(i, j, cvd, abc, bi_program) -> None:
    if abc == "BAAmBm":
        fa = 2336 - i + j
        abc_2 = "CAAmBm"
        bi_type = "01_BAAmBm"
    elif abc == "BAmBm":
        fa = 2336 - i + j
        abc_2 = "CAmBm"
        bi_type = "02_BAmBm"
    elif abc == "BBmAmBm":
        fa = j
        abc_2 = "CCmAmBm"
        bi_type = "03_BBmAmBm"
    else:
        raise Exception(f"Unknown abc {abc}")
    logging.info(f"abc = {abc}, i = {i}, j = {j:04d},cvd = {cvd}, fa = {fa}")
    #-------------------------main_path-----------------------
    public_files_path = Path(
        "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/public_files/")
    space_length_txt = public_files_path / "space_length.txt"
    work_path = Path(
        f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{i}over2336_P_INIT/03_Reverse_SCFT_Calculations/number_of_basis_functions.eq.502/02_Type_Zwei/FaiA.eq.{fa:04d}over4096_{abc_2}/")
#---------------Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations-----------
    fop_path = work_path / "Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations"
    fop_c_path = public_files_path / f"03/{abc}/Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations.f90"
    kcao.file_copy(fop_c_path, fop_path)
    file_dict = kcao.read_file(space_length_txt)
    fop_c = fop_path / "Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations.f90"
    modify_file(fop_c, i, j, abc, file_dict)
    cmd_fop = "ifx Fabrication_of_Parameters_for_BI_Spectral_RSCFT_Calculations.f90 -o kcao && ./kcao"
    kcao.command_run(cmd_fop, fop_path)
    rp_dat = fop_path / "Real_Parameters.dat"
    kcao.wait_for_file(rp_dat, interval=5, max_wait=30)
    #-----------------------BI_Spectral_RSCFT_Calculations------------
    bi_path = work_path / "BI_Spectral_RSCFT_Calculations"
    bi_program_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/Computer_Codes/02_Reverse_SCFT_Calculation/Spectral_Method/Nonhexagonal_Lattice/02_Type_Zwei/{bi_type}/{bi_program}/{bi_program}")
    if bi_program == "Broyden_Iterations":
        if (j == i - 15):
            fff_dat_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{i}over2336_P_INIT/00_Preparation_of_Initial_Equilibrium_Mesophase/number_of_basis_functions.eq.502/BI_Spectral_SCFT_Calculations/")
        elif j == 0:
            fff_dat_path = Path(
                f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{i}over2336_P_INIT/03_Reverse_SCFT_Calculations/number_of_basis_functions.eq.502/02_Type_Zwei/FaiA.eq.1181over4096_CAAmBm/BI_Spectral_RSCFT_Calculations/")
        elif j == 2336-i-15:
            fff_dat_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{i}over2336_P_INIT/03_Reverse_SCFT_Calculations/number_of_basis_functions.eq.502/02_Type_Zwei/FaiA.eq.{2336-i}over4096_CAmBm/BI_Spectral_RSCFT_Calculations/")
        else:
            fff_dat_path = Path(
                f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{i}over2336_P_INIT/03_Reverse_SCFT_Calculations/number_of_basis_functions.eq.502/02_Type_Zwei/FaiA.eq.{fa+15:04d}over4096_{abc_2}/BI_Spectral_RSCFT_Calculations")
        file_mapping = [
            ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
            ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat")
        ]
    elif bi_program == "Broyden_Iteraties":
        fff_dat_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{i}over2336_P_INIT/03_Reverse_SCFT_Calculations/number_of_basis_functions.eq.502/02_Type_Zwei/FaiA.eq.{fa+15:04d}over4096_{abc_2}/BI_Spectral_RSCFT_Calculations")
        file_mapping = [
            ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
            ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat"),
            ("qt.dat", "initial_qt.dat"),
            ("r.dat", "initial_r.dat")
        ]
    else:
        raise Exception(f"Error: bi_program {bi_program} not found.")
    target_dat_path = Path(
        f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{i}over2336_P_INIT/02_Generation_of_Starting_Unstable_States/number_of_basis_functions.eq.502/02_Type_Zwei/FaiA.eq.{fa:04d}over4096_{abc_2}/Spectral_SCFT_Calculation/")
    base_function = [
        "lambda.dat",
        "indices_of_i.dat",
        "indices_of_j.dat",
        "indices_of_k.dat",
        "gamma_matrix.dat"
    ]
    parameters = ["Integer_Parameters.dat", "Real_Parameters.dat"]
    target_dat = ["Target_Density_Field_a.dat","Target_Density_Field_b.dat"]
    kcao.copy_list_files(public_files_path, bi_path, base_function)
    kcao.copy_list_files(fop_path, bi_path, parameters)
    kcao.copy_list_files(target_dat_path, bi_path, target_dat)
    kcao.rename_copy(fff_dat_path, bi_path, file_mapping)
    kcao.file_copy(bi_program_path, bi_path)
    cmd_bi = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./{bi_program} &"
    kcao.command_popen(cmd_bi, bi_path)

def main():
    #------------
    abc = "BBmAmBm"
    bi_program = "Broyden_Iteraties"#Broyden_Iteraties or Broyden_Iterations
    cvd = 2
    flag = False
    for i in range(1166, 1167, 5):
        for j in range(975, 400, -15):
            fa = j
            if flag:
                break
            sub_main(i, j, cvd, abc, bi_program)
            target_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{i}over2336_P_INIT/03_Reverse_SCFT_Calculations/number_of_basis_functions.eq.502/02_Type_Zwei/FaiA.eq.{fa:04d}over4096_CCmAmBm/BI_Spectral_RSCFT_Calculations/")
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
                    logging.warning(f"psic_value {psic_value} exceeds 1E-13!!!!!!")
                    flag = True
                    break

if __name__ == "__main__":
    main()
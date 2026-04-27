import logging
import time
from pathlib import Path
import parent_pkg.my_function as kcao
#
kcao.setup_logger()
#
def main():
    i = 3072
    all_j = [2576, 2560]
    for chi in range(161, 165):
        for j in all_j:
            if j == 2576:
                cvd = 2
            elif j == 2560 and chi == 161:
                cvd = 3
            elif j == 2560 and (chi == 162 or chi ==163):
                cvd = 4
            else:
                cvd = 7
            if i > j > 7 * i // 12:
                abc = "C1A1A2A4A8B16"
                pi_type = "05_Type_Fuenf/01_B1A1A2A4A8B16"
            elif j == 7 * i // 12:
                abc = "C1A2A4A8B16"
                pi_type = "05_Type_Fuenf/02_B1A2A4A8B16"
            elif 7 * i // 12 > j > i // 2:
                abc = "C1C2A2A4A8B16"
                pi_type = "05_Type_Fuenf/03_B1B2A2A4A8B16"
            elif j == i // 2:
                abc = "C1C2A4A8B16"
                pi_type = "05_Type_Fuenf/04_B1B2A4A8B16"
            elif i // 2 > j > i // 3:
                abc = "C1C2C4A4A8B16"
                pi_type = "05_Type_Fuenf/05_B1B2B4A4A8B16"
            elif j == i // 3:
                abc = "C1C2C4A8B16"
                pi_type = "05_Type_Fuenf/06_B1B2B4A8B16"
            elif i // 3 > j > 0:
                abc = "C1C2C4C8A8B16"
                pi_type = "05_Type_Fuenf/07_B1B2B4B8A8B16"
            elif j > i:
                abc = "A1A2A4A8B16C16"
                pi_type = "07_Type_Sieben/A1A2A4A8B16A16"
            else:
                raise ValueError(f"error in i = {i}, j = {j}")
            logging.info(f"i={i}, chi={chi}, j={j}, cvd={cvd}, abc={abc}")
            work_path = Path(f"/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/prediction/FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.{chi}.0/FaiA.eq.{j:04d}over4096_{abc}/PI_Spectral_SCFT_Calculations")
            picard = Path(f"/public3/kcao/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/Computer_Codes/03_Final_Metastable_Mesostructure/Spectral_Method/Nonhexagonal_Lattice/{pi_type}/Picard_Iterations/Picard_Iterations")
            base_function = [
                "lambda.dat",
                "indices_of_i.dat",
                "indices_of_j.dat",
                "indices_of_k.dat",
                "gamma_matrix.dat"
            ]
            base_function_path = Path("/public3/kcao/My_files/commonly_used_data")
            kcao.copy_list_files(base_function_path, work_path, base_function)
            kcao.file_copy(picard, work_path)
            cmd_pi = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./Picard_Iterations &"
            kcao.command_popen(cmd_pi, work_path)
            time.sleep(3)

if __name__ == "__main__":
    main()
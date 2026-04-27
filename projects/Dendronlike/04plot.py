import os
import time
import subprocess
import shutil

def create_folder(target_ptah):
    if not os.path.exists(target_ptah):
        os.makedirs(target_ptah)

files_to_copy = [
    "final_density_field_a.dat",
    "final_density_field_b.dat",
    "final_fluctuating_field_a.dat",
    "final_fluctuating_field_b.dat"
    ]
def copy_files(source_dir, target_dir):
    for file in files_to_copy:
        source_file = os.path.join(source_dir, file)
        target_file = os.path.join(target_dir, file)
        shutil.copy2(source_file, target_file)
        # print(f"Copied {file}")

def file_copy(source_file, target_dir):
    shutil.copy2(source_file, os.path.join(target_dir, os.path.basename(source_file)))
    # print(f"copied {os.path.basename(source_file)}")

def execute_command(command, path):
    subprocess.run(command, shell=True, cwd=path, check=True)
    # print("Execute command!")
#
commonly_data = "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/public_files/"
f90 = os.path.join(commonly_data, "229_Im3m_Symmetry_F2R/229_Im3m_Symmetry_F2R")

def main():
    i = 3072
    for chi in range(161, 162):
        all_j = []
        if chi == 166:
            all_j.extend([1488,1440])
        elif chi == 167:
            all_j.extend([1488,1440])
        elif chi == 168:
            all_j.extend([1488,2528,3168])
        elif chi == 169:
            all_j.extend([1488])
        for j in all_j:
            if j == i:
                continue
            if i > j > 7 * i // 12:
                abc = "C1A1A2A4A8B16"
            elif j == 7 * i // 12:
                abc = "C1A2A4A8B16"
            elif 7 * i // 12 > j > i // 2:
                abc = "C1C2A2A4A8B16"
            elif j == i // 2:
                abc = "C1C2A4A8B16"
            elif i // 2 > j > i // 3:
                abc = "C1C2C4A4A8B16"
            elif j == i // 3:
                abc = "C1C2C4A8B16"
            elif i // 3 > j > 0:
                abc = "C1C2C4C8A8B16"
            elif j > i:
                abc = "A1A2A4A8B16C16"
            else:
                raise ValueError(f"error in i = {i}, j = {j}")
            number_path = f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/DendronlikeA1A2A4A8B16/FaiA.eq.{i}over4096_P_INIT/chi_ab_dp.eq.{chi}.0/04_Prediction_of_SCFT_Calculations/number_of_basis_functions.eq.502"
            # number_path = f"/home/kcao/桌面/1/chi_ab_dp.eq.{chi}.0"
            plot_path = os.path.join(number_path, f"FaiA.eq.{j:04d}over4096_{abc}/Plot")
            pssc_path = os.path.join(number_path, f"FaiA.eq.{j:04d}over4096_{abc}/PI_Spectral_SCFT_Calculations")
            #
            if not os.path.exists(os.path.join(pssc_path, "final_density_field_a.dat")):
                # print(f"not complite------i={i}, j={j:04d}")
                continue
            create_folder(plot_path)
            copy_files(pssc_path, plot_path)
            file_copy(f90, plot_path)
            #
            command = "nohup ./229_Im3m_Symmetry_F2R &"
            execute_command(command, plot_path)
            print(f"done----i={i}, j={j:04d}, chi={chi}")
            time.sleep(30)
    print("all done")

if __name__ == "__main__":
    main()
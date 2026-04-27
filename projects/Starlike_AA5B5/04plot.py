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
    i = 1166
    abc = "CCmAmBm"
    start = 1095
    end = 1095 - 1
    for fa in range(start, end, -15):
        j = fa
        type_path = f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{i}over2336_P_INIT/04_Prediction_of_SCFT_Calculations/number_of_basis_functions.eq.502/02_Type_Zwei/"
        plot_path = os.path.join(type_path, f"FaiA.eq.{fa:04d}over4096_{abc}/Plot")
        create_folder(plot_path)
        pssc_path = os.path.join(type_path, f"FaiA.eq.{fa:04d}over4096_{abc}/PI_Spectral_SCFT_Calculations")
        #
        if not os.path.exists(os.path.join(pssc_path, "final_density_field_a.dat")):
            print(f"not complite------i={i}, j={j:04d}, fa={fa:04d}")
            continue
        copy_files(pssc_path, plot_path)
        file_copy(f90, plot_path)
        #
        command = "nohup ./229_Im3m_Symmetry_F2R &"
        execute_command(command, plot_path)
        print(f"done----i={i}, j={j:04d}, fa={fa:04d}")
        time.sleep(15)
    print("all done")

if __name__ == "__main__":
    main()
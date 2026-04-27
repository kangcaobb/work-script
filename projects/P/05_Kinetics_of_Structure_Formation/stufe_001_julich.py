import os
import time
import subprocess
import shutil

def copy_files(source_dir, target_dir, files_to_copy):
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    for file in files_to_copy:
        source_file = os.path.join(source_dir, file)
        target_file = os.path.join(target_dir, file)
        shutil.copy2(source_file, target_file)
        print(f"Copied {file}")

file_mapping = [
    ("final_chemical_potential_a_1000.dat", "Anfangs_Chemical_Potential_a.dat"),
    ("final_chemical_potential_b_1000.dat", "Anfangs_Chemical_Potential_b.dat"),
    ("final_fluctuating_field_a_1000.dat", "Anfangs_Fluctuating_Field_a.dat"),
    ("final_fluctuating_field_b_1000.dat", "Anfangs_Fluctuating_Field_b.dat"),
    ("final_density_field_a_1000.dat", "Anfangs_Density_Field_a.dat"),
    ("final_density_field_b_1000.dat", "Anfangs_Density_Field_b.dat"),
    ("final_Lagrange_multiplier_1000.dat", "Anfangs_Lagrange_Multiplier.dat")
]
def rename_copy(reference_dir, target_dir):
    for file, new_name in file_mapping:
        source_file_path = os.path.join(reference_dir, file)
        target_file_path = os.path.join(target_dir, new_name)
        shutil.copy2(source_file_path, target_file_path)
        print(f"Rename copied -----{new_name}")

def file_copy(source_file, target_dir):
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    shutil.copy2(source_file, os.path.join(target_dir, os.path.basename(source_file)))
    print(f"copied {os.path.basename(source_file)}")

def execute_command(command, path):
    subprocess.run(command, shell=True, cwd=path, check=True)
    print(f"Executed---- {command}!")

def data_from_path():
    current_file_path = os.path.abspath(__file__)
    pwd = os.path.dirname(current_file_path)
    pwd_parts = pwd.split(os.sep)
    # i
    i_part = next((part for part in pwd_parts if "over128_P_INIT" in part), None)
    str_i = i_part.split(".eq.")[1][1:3]
    i = int(str_i)
    #j
    j_part = next((part for part in pwd_parts if "over128_ACB" in part), None)
    str_j = j_part.split(".eq.")[1][1:3]
    j = int(str_j)
    #x
    entries = os.listdir('.')
    numbers = []
    for entry in entries:
        if entry.startswith("Stufe_"):
            number = int(entry.split("_")[1])
            numbers.append(number)
    max_number = max(numbers)
    x = max_number

    return i, j, x
#
AB_NC_DSCFT_RK2_256 = "/p/scratch/memm/sun13/kcao/Computer_Codes/Work_01/04_Kinetics_of_Structure_Formation/Pseudo_Spectral_Method/RK2_256/AB_NC_DSCFT_RK2_256"
kcao_sh = "/p/scratch/memm/sun13/kcao/Myfiles/kcao.sh"
#
def main():
    i, j, x = data_from_path()
    print(f"i={i},j={j},x=Stufe_{x:03d}")
    target_path = f"/p/scratch/memm/sun13/kcao/FaiA.eq.0{i}over128_P_INIT/05_Kinetics_of_Structure_Formation/Ns.eq.128_RK2_Method/FaiA.eq.0{j}over128_ACB/Stufe_{x:03d}"
    #
    file_copy(AB_NC_DSCFT_RK2_256, target_path)
    file_copy(kcao_sh, target_path)
    #
    cmd_sh = "sbatch kcao.sh"
    execute_command(cmd_sh, target_path)

if __name__ == "__main__":
    main()
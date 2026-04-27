import os
import time
import subprocess
import shutil

def file_copy(source_file, target_dir):
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    shutil.copy2(source_file, os.path.join(target_dir, os.path.basename(source_file)))
    print(f"copied {os.path.basename(source_file)}")

def read_file(file_path):
    file_dict = {}
    with open(file_path, "r") as file:
        for line in file:
            line = line.strip()
            #跳过空行和注释行
            if not line or line.startswith("#"):
                    continue
            parts = line.split("\t")
            name = parts[0].strip()
            content = parts[1].strip()
            file_dict[int(name)] = content
    return file_dict

def modify_file(file_path, i, j, file_dict):
    try:
        with open(file_path, "r") as file:
            lines = file.readlines()
        lines[84] = f" chain_length_a={j};\n"
        lines[96] = f" zeta=0.0002;\n"
        lines[102] = f" space_length_x={file_dict.get(i)};\n" #修改xxfile中的某一行
        with open(file_path, "w") as file:
            file.writelines(lines)
        print(f"Modified {os.path.basename(file_path)}-----i={i},j={j}")
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
    except IndexError:
        print(f"Error: File {file_path} does not have enough lines.")

def execute_command(command, path):
    subprocess.run(command, shell=True, cwd=path, check=True)
    print(f"Executed---- {command}!")

def copy_files(source_dir, target_dir, files_to_copy):
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    for file in files_to_copy:
        source_file = os.path.join(source_dir, file)
        target_file = os.path.join(target_dir, file)
        shutil.copy2(source_file, target_file)
        print(f"Copied {file}")

file_mapping = [
    ("final_chemical_potential_a.dat", "Anfangs_Chemical_Potential_a.dat"),
    ("final_chemical_potential_b.dat", "Anfangs_Chemical_Potential_b.dat"),
    ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
    ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat"),
    ("final_density_field_a.dat", "Anfangs_Density_Field_a.dat"),
    ("final_density_field_b.dat", "Anfangs_Density_Field_b.dat"),
    ("final_Lagrange_multiplier.dat", "Anfangs_Lagrange_Multiplier.dat")
]
def rename_copy(reference_dir, target_dir):
    for file, new_name in file_mapping:
        source_file_path = os.path.join(reference_dir, file)
        target_file_path = os.path.join(target_dir, new_name)
        shutil.copy2(source_file_path, target_file_path)
        print(f"Rename copied -----{new_name}")

#
fop_c = "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0/FaiA.eq.064over128_P_INIT/05_Kinetics_of_Structure_Formation/Ns.eq.128_RK2_Method/FaiA.eq.034over128_ACB/Fabrication_of_Parameters_for_RK2_NC_DSCFT_Calculations/Fabrication_of_Parameters_for_RK2_NC_DSCFT_Calculations.c"
space_length_txt = "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/myfiles/space_length.txt"
file_dict = read_file(space_length_txt)
AB_NC_DSCFT_RK2_256 = "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/Computer_Codes/04_Kinetics_of_Structure_Formation/Pseudo_Spectral_Method/RK2_256/AB_NC_DSCFT_RK2_256"

def main():
    for i in range(62, 64):
        for j in [32]:
            target_path = f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0/FaiA.eq.0{i}over128_P_INIT/05_Kinetics_of_Structure_Formation/Ns.eq.128_RK2_Method/FaiA.eq.0{j}over128_ACB"
            #Fabrication_of_Parameters_for_RK2_NC_DSCFT_Calculations
            fop_target_path = os.path.join(target_path, "Fabrication_of_Parameters_for_RK2_NC_DSCFT_Calculations")
            file_copy(fop_c, fop_target_path)
                #modify
            fop_target_file = os.path.join(fop_target_path, "Fabrication_of_Parameters_for_RK2_NC_DSCFT_Calculations.c")
            modify_file(fop_target_file, i, j, file_dict)
                #cmd
            cmd_fop = "gcc -lm -o kcao Fabrication_of_Parameters_for_RK2_NC_DSCFT_Calculations.c && ./kcao"
            execute_command(cmd_fop, fop_target_path)
            time.sleep(3)
            #Stufe
            stufe_path = os.path.join(target_path, "Stufe_001")
            parameters_files = ["Integer_Parameters.dat", "Real_Parameters.dat"]
            copy_files(fop_target_path, stufe_path, parameters_files)
            source_03_path = f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0/FaiA.eq.0{i}over128_P_INIT/03_Reverse_SCFT_Calculations/Ns.eq.128_RK2_Method/FaiA.eq.0{j}over128_ACB/CFA_RK2_RSCFT_Calculations"
            rename_copy(source_03_path, stufe_path)
                #AB_NC_DSCFT_RK2_256
    #        file_copy(AB_NC_DSCFT_RK2_256, stufe_path)
    #        time.sleep(3)
            cvd = 1
            cmd_cuda = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./AB_NC_DSCFT_RK2_256&"
        #    execute_command(cmd_cuda, stufe_path)
            time.sleep(3)

if __name__ == "__main__":
    main()

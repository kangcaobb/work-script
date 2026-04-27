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

def file_copy(source_file, target_dir):
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    shutil.copy2(source_file, os.path.join(target_dir, os.path.basename(source_file)))
    print(f"copied {os.path.basename(source_file)}")

def execute_command(command, path):
    subprocess.run(command, shell=True, cwd=path, check=True)
    print(f"Executed---- {command}!")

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
        lines[78] = f" chain_length_a={j};\n"
        lines[92] = f" space_length_x={file_dict.get(i)};\n" #修改xxfile中的某一行
        with open(file_path, "w") as file:
            file.writelines(lines)
        print(f"Modified {os.path.basename(file_path)}-----i={i},j={j}")
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
    except IndexError:
        print(f"Error: File {file_path} does not have enough lines.")

#
f2r_f90 = "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/myfiles/229_Im3m_Symmetry_F2R.f90"
foppf_f90 = "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/myfiles/Fabrication_of_Pressure_Potential_Field.f90"
foepf_f90= "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/myfiles/Fabrication_of_Exchange_Potential_Field.f90"
fop_c = "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/myfiles/Fabrication_of_Parameters_for_CFA_RK2_RSCFT_Calculations.c"
space_length_txt = "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/myfiles/space_length.txt"
file_dict = read_file(space_length_txt)


def main():
    i = 46
    j = 33
    cvd = 0
    print(f"i={i},j={j}, cvd={cvd}")
    time.sleep(5)
    source_02_path = f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/myfiles/FaiA.eq.0{i}over128_P_INIT/02_Generation_of_Starting_Unstable_States\
/FaiA.eq.0{j}over128_ACB"
    target_03_path = f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB\
/chi_ab_dp.eq.23.0/FaiA.eq.0{i}over128_P_INIT/03_Reverse_SCFT_Calculations/Ns.eq.128_RK2_Method/FaiA.eq.0{j}over128_ACB/CFA_RK2_RSCFT_Calculations"
    #Target_Density_Field
    Target_Density_files = ["Target_Density_Field_a.dat", "Target_Density_Field_b.dat"]
    copy_files(source_02_path, target_03_path, Target_Density_files)
    #Fabrication_of_Fluctuating_Fields
    foff_path = os.path.join(target_03_path, "Fabrication_of_Fluctuating_Fields")
    file_copy(f2r_f90, foff_path)
        #final_density_field_a.dat、final_density_field_b.dat、final_fluctuating_field_a.dat、final_fluctuating_field_b.dat
    final_files = ["final_density_field_a.dat", "final_density_field_b.dat", "final_fluctuating_field_a.dat", "final_fluctuating_field_b.dat"]
    final_files_path = f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/myfiles/FaiA.eq.0{i}over128_P_INIT/03_Reverse_SCFT_Calculations/FaiA.eq.0{j}over128_ACB"
    copy_files(final_files_path, foff_path, final_files)
        #cmd
    cmd_foff = "ifx -o kcao 229_Im3m_Symmetry_F2R.f90 && nohup ./kcao&"
    execute_command(cmd_foff, foff_path)
    time.sleep(3)
    #
    while True:
        files_exist = True
        file_path = os.path.join(foff_path, "Anfangs_Fluctuating_Field_a.dat")
        if not os.path.exists(file_path):
            files_exist = False
        if files_exist:
            print(f"Anfangs_Fluctuating_Field_a.dat-----i={i},j={j}")
            break
        print("wating 30s")
        time.sleep(30)
        #copy Anfangs_Fluctuating_Field_a.dat和Anfangs_Fluctuating_Field_b.dat
    time.sleep(3)
    Anfangs_files = ["Anfangs_Fluctuating_Field_a.dat","Anfangs_Fluctuating_Field_b.dat"]
    foppf_path = os.path.join(target_03_path, "Fabrication_of_Pressure_Potential_Field")
    foepf_path = os.path.join(target_03_path, "Fabrication_of_Exchange_Potential_Field")
    copy_files(foff_path, foppf_path, Anfangs_files)
    copy_files(foff_path, foepf_path, Anfangs_files)
    time.sleep(3)

    #foppf_path
    file_copy(foppf_f90, foppf_path)
    cmd_foppf = "ifx -o kcao Fabrication_of_Pressure_Potential_Field.f90 && ./kcao"
    execute_command(cmd_foppf, foppf_path)
    
    #
    while True:
        files_exist = True
        file_path = os.path.join(foppf_path, "Anfangs_Pressure_Potential_Field.dat")
        if not os.path.exists(file_path):
            files_exist = False
        if files_exist:
            print(f"Anfangs_Pressure_Potential_Field.dat-----i={i},j={j}")
            break
        print("wating 10s")
        time.sleep(10)
    #Fabrication_of_Exchange_Potential_Field
    file_copy(foepf_f90, foepf_path)
    cmd_foepf = "ifx -o kcao Fabrication_of_Exchange_Potential_Field.f90 && ./kcao"
    execute_command(cmd_foepf, foepf_path)
    time.sleep(3)
    while True:
        files_exist = True
        file_path = os.path.join(foepf_path, "Anfangs_Exchange_Potential_Field.dat")
        if not os.path.exists(file_path):
            files_exist = False
        if files_exist:
            print(f"Anfangs_Exchange_Potential_Field.dat-----i={i},j={j}")
            break
        print("wating 10s")
        time.sleep(10)
        #copy Anfangs_Pressure_Potential_Field.dat
    Anfangs_ppf_file = os.path.join(foppf_path, "Anfangs_Pressure_Potential_Field.dat") 
    file_copy(Anfangs_ppf_file, target_03_path)
        #copy Anfangs_Exchange_Potential_Field.dat
    Anfangs_epf_file = os.path.join(foepf_path, "Anfangs_Exchange_Potential_Field.dat")
    file_copy(Anfangs_epf_file, target_03_path)

    #Fabrication_of_Parameters_for_CFA_RK2_RSCFT_Calculations
    fop_path = f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB\
/chi_ab_dp.eq.23.0/FaiA.eq.0{i}over128_P_INIT/03_Reverse_SCFT_Calculations/Ns.eq.128_RK2_Method/FaiA.eq.0{j}over128_ACB/Fabrication_of_Parameters_for_CFA_RK2_RSCFT_Calculations"
    file_copy(fop_c, fop_path)
    fop_c_file = os.path.join(fop_path, "Fabrication_of_Parameters_for_CFA_RK2_RSCFT_Calculations.c")
    modify_file(fop_c_file, i, j, file_dict)
        #cmd
    cmd_fop = "gcc -lm -o kcao Fabrication_of_Parameters_for_CFA_RK2_RSCFT_Calculations.c && ./kcao"
    execute_command(cmd_fop, fop_path)
    time.sleep(3)
    #
    while True:
        files_exist = True
        file_path = os.path.join(fop_path, "Integer_Parameters.dat")
        if not os.path.exists(file_path):
            files_exist = False
        if files_exist:
            print(f"Integer_Parameters.dat-----i={i},j={j}")
            break
        print("wating 10s")
        time.sleep(10)
        #copy Integer_Parameters.dat和Real_Parameters.dat
    parameters_files = ["Integer_Parameters.dat", "Real_Parameters.dat"]
    copy_files(fop_path, target_03_path, parameters_files)
    
    #target_03_path
    AB_RSCFT_CFA_RK2_256 = "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/Computer_Codes/02_Reverse_SCFT_Calculation/Pseudo_Spectral_Method/RK2_256/AB_RSCFT_CFA_RK2_256"
    file_copy(AB_RSCFT_CFA_RK2_256, target_03_path)
        #cmd
    cmd_target = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./AB_RSCFT_CFA_RK2_256&"
    execute_command(cmd_target, target_03_path)
    time.sleep(3)


if __name__ == "__main__":
    main()


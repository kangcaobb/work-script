import os
import shutil
import time
import subprocess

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
            parts = line.split("=")
            name = parts[0].strip()
            content = parts[1].strip()
            file_dict[name] = content
    return file_dict

def execute_command(command, path):
    subprocess.run(command, shell=True, cwd=path, check=True)
    #print(f"Executed---- {command}!")
    
#
current_file_path = os.path.abspath(__file__)
base_path = os.path.dirname(current_file_path)
#
parameter_file = os.path.join(base_path, "parameter.txt")
file_dict = read_file(parameter_file)
optimization = file_dict.get("optimization")
#
optimization_path = os.path.join(base_path, optimization)
Oosl_path = os.path.join(optimization_path, "Optimization_of_Space_Length")
fogufe_path = os.path.join(optimization_path, "Fabrication_of_Groesse_und_Freie_Energie")
fogufe_c_file = "/public/home/gws_ljan_39/Myfiles_kcao/H_Shaped_AC_B_CA/Fabrication_of_Groesse_und_Freie_Energie.c"
fogufe_py_file = "/public/home/gws_ljan_39/Myfiles_kcao/H_Shaped_AC_B_CA/Fabrication_of_Groesse_und_Freie_Energie.py"
Oosl_c_file = "/public/home/gws_ljan_39/Myfiles_kcao/H_Shaped_AC_B_CA/Optimization_of_Space_Length.c"
Oosl_py_file = "/public/home/gws_ljan_39/Myfiles_kcao/H_Shaped_AC_B_CA/Oosl.py"

def main():
    #
##    file_copy(fogufe_c_file,fogufe_path)
    file_copy(fogufe_py_file,fogufe_path)
    file_copy(Oosl_c_file,Oosl_path)
    file_copy(Oosl_py_file,Oosl_path)
    print("Copy Done!")
    #
    command1 = "python3 Fabrication_of_Groesse_und_Freie_Energie.py"
    execute_command(command1, fogufe_path)
    time.sleep(2)
    #
    command2 = "python3 Oosl.py"
    execute_command(command2, Oosl_path)
    time.sleep(2)
    # #
    # command3 = "python3 optimierung.py"
    # execute_command(command3, base_path)
    # time.sleep(3)
    # #
    # command4 = "python3 del_size.py"
    # execute_command(command4, base_path)
    print("All Done!!!!!!!!")

if __name__ == "__main__":
    main()

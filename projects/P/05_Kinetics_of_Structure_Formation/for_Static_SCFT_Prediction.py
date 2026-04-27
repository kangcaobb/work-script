import os
import time
import subprocess
import shutil
import tarfile
import re
#
def find_max_numbered_tar_gz(directory):
    max_number = -1
    max_file = None
    # 遍历目录中的所有文件
    for filename in os.listdir(directory):
        # 使用正则表达式匹配文件名
        match = re.match(r'tar_Stufe_(\d+)\.tar\.gz', filename)
        if match:
            number = int(match.group(1))
            if number > max_number:
                max_number = number
                max_file = filename
    return max_file

def extract_tar_gz(file_path, extract_to):
    with tarfile.open(file_path, 'r:gz') as tar:
        tar.extractall(path=extract_to)

def file_copy(source_file, target_dir):
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    shutil.copy2(source_file, os.path.join(target_dir, os.path.basename(source_file)))
    print(f"copied {os.path.basename(source_file)}")

def read_file(file_path):
    file_dict = {}
    try:
        with open(file_path, "r") as file:
            for line in file:
                parts = line.strip().split("\t")   #strip() 是 Python 字符串对象的一个方法，其作用是移除字符串首尾的指定字符，默认移除的是空白字符（像空格、制表符、换行符等）。
                j = int(parts[0])
                file_dict[j] = parts[1]            #split() 同样是 Python 字符串对象的方法，其功能是依据指定的分隔符把字符串分割成多个子字符串，并且将这些子字符串存于列表中。
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
    return file_dict

def modify_file(file_path, i, j, file_dict):
    try:
        with open(file_path, "r") as file:
            lines = file.readlines()
        lines[82] = f" chain_length_a={j};\n"
        lines[100] = f" space_length_x={file_dict.get(i)};\n" #修改xxfile中的某一行
        with open(file_path, "w") as file:
            file.writelines(lines)
        print(f"Modified {os.path.basename(file_path)}-----{i}")
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
    except IndexError:
        print(f"Error: File {file_path} does not have enough lines.")

def copy_files(source_dir, target_dir, files_to_copy):
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    for file in files_to_copy:
        source_file = os.path.join(source_dir, file)
        target_file = os.path.join(target_dir, file)
        shutil.copy2(source_file, target_file)
        print(f"Copied {file}")

file_mapping = [
    ("final_fluctuating_field_a_1000.dat", "Anfangs_Fluctuating_Field_a.dat"),
    ("final_fluctuating_field_b_1000.dat", "Anfangs_Fluctuating_Field_b.dat"),
    ("final_density_field_a_1000.dat", "Anfangs_Density_Field_a.dat"),
    ("final_density_field_b_1000.dat", "Anfangs_Density_Field_b.dat")
]
def rename_copy(reference_dir, target_dir):
    for file, new_name in file_mapping:
        source_file_path = os.path.join(reference_dir, file)
        target_file_path = os.path.join(target_dir, new_name)
        shutil.copy2(source_file_path, target_file_path)
        print(f"Rename copied -----{new_name}")

def data_from_path(pwd):
    #x
    entries = os.listdir(pwd)
    numbers = []
    for entry in entries:
        if entry.startswith("Stufe_"):
            number = int(entry.split("_")[1])
            numbers.append(number)
    max_number = max(numbers)
    x = max_number

    return x

def execute_command(command, path):
    subprocess.run(command, shell=True, cwd=path, check=True)
    print(f"Executed---- {command}!")

#
fop_file = "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0/FaiA.eq.064over128_P_INIT/05_Kinetics_of_Structure_Formation/Ns.eq.128_RK2_Method/FaiA.eq.024over128_ACB/Static_SCFT_Prediction/Fabrication_of_Parameters_for_RK2_SCFT_Calculations/Fabrication_of_Parameters_for_RK2_SCFT_Calculations.c"
space_length = "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/myfiles/space_length.txt"
file_dict = read_file(space_length)
AB_SCFT_RK2_256 = "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0/FaiA.eq.064over128_P_INIT/05_Kinetics_of_Structure_Formation/Ns.eq.128_RK2_Method/FaiA.eq.024over128_ACB/Static_SCFT_Prediction/RK2_SCFT_Calculations/AB_SCFT_RK2_256"

def main():
    i = 39
    j = 33
    cvd = 0
    print(f"i = {i}, j = {j}, cvd = {cvd}")
    pwd = f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0/FaiA.eq.0{i}over128_P_INIT/05_Kinetics_of_Structure_Formation/Ns.eq.128_RK2_Method/FaiA.eq.0{j}over128_ACB"
    #解压
    max_file = os.path.join(pwd, find_max_numbered_tar_gz(pwd))
    if max_file:
        print(f"max_file: {os.path.basename(max_file)}")
        extract_tar_gz(max_file, pwd)
        print(f"已解压 {os.path.basename(max_file)} 到当前目录")
    else:
        print("未找到匹配的文件")
    #预测
    x = data_from_path(pwd)
    print(f"Stufe_{x:03d}")
    source_path = os.path.join(pwd, f"Stufe_{x:03d}")
    target_path = os.path.join(pwd, "Static_SCFT_Prediction")
    #fop
    fop_path = os.path.join(target_path, "Fabrication_of_Parameters_for_RK2_SCFT_Calculations")
    file_copy(fop_file, fop_path)
    file_path = os.path.join(fop_path, "Fabrication_of_Parameters_for_RK2_SCFT_Calculations.c")
    modify_file(file_path, i, j, file_dict)
        #cmd
    cmd_fop = "gcc -lm -o kcao Fabrication_of_Parameters_for_RK2_SCFT_Calculations.c && ./kcao"
    execute_command(cmd_fop, fop_path)
    #
    rk2_path = os.path.join(target_path, "RK2_SCFT_Calculations")
    file_copy(AB_SCFT_RK2_256, rk2_path)
        #parameters
    parameters_files = ["Integer_Parameters.dat", "Real_Parameters.dat"]
    copy_files(fop_path, rk2_path, parameters_files)
        #final_files
    rename_copy(source_path, rk2_path)
    #cmd
    cmd_sh = f"CUDA_VISIBLE_DEVICES={cvd} nohup ./AB_SCFT_RK2_256&"
    execute_command(cmd_sh, rk2_path)
    time.sleep(3)
    #remove
    tar_file = os.path.join(pwd, f"tar_Stufe_{x:03d}.tar.gz")
    os.remove(tar_file)
    print(f"os.remove tar_Stufe_{x:03d}.tar.gz")
if __name__ == "__main__":
    main()
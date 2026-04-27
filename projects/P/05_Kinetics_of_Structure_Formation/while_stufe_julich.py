import os
import time
import subprocess
import shutil
import tarfile

def compress_to_tar_gz(source_path, output_filename=None):
    """
    将指定的文件或目录压缩为 .tar.gz 格式
    
    参数:
    source_path (str): 要压缩的源文件或目录的路径
    output_filename (str, 可选): 输出的压缩文件名，默认为源路径的 basename 加上 .tar.gz 扩展名
    
    返回:
    str: 压缩后的文件路径
    """
    # 检查源路径是否存在
    if not os.path.exists(source_path):
        raise FileNotFoundError(f"The source path does not exist: {source_path}")
    
    # 确定输出文件名
    if output_filename is None:
        base_name = os.path.basename(os.path.normpath(source_path))
        output_filename = f"{base_name}.tar.gz"
    
    # 创建压缩文件
    with tarfile.open(output_filename, "w:gz") as tar:
        # 向压缩文件中添加源路径
        base_name = os.path.basename(source_path)
        tar.add(source_path, arcname=base_name)
    
    return output_filename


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
    x = max_number + 1

    return i, j, x
#
AB_NC_DSCFT_RK2_256 = "/p/scratch/memm/sun13/kcao/Computer_Codes/Work_01/04_Kinetics_of_Structure_Formation/Pseudo_Spectral_Method/RK2_256/AB_NC_DSCFT_RK2_256"
current_file_path = os.path.abspath(__file__)
pwd = os.path.dirname(current_file_path)
#
def main():
    i, j, x = data_from_path()
    stop = 0
    end = 15
    while stop < end:
        print(f"{stop+1}/{end}")
        print(f"i={i},j={j},x=Stufe_{x:03d}")
        source_path = f"/p/scratch/memm/sun13/kcao/FaiA.eq.0{i}over128_P_INIT/05_Kinetics_of_Structure_Formation/Ns.eq.128_RK2_Method/FaiA.eq.0{j}over128_ACB/Stufe_{x-1:03d}"
        target_path = f"/p/scratch/memm/sun13/kcao/FaiA.eq.0{i}over128_P_INIT/05_Kinetics_of_Structure_Formation/Ns.eq.128_RK2_Method/FaiA.eq.0{j}over128_ACB/Stufe_{x:03d}"
        #
        kcao_sh = os.path.join(source_path, "kcao.sh")
        file_copy(kcao_sh, target_path)
        file_copy(AB_NC_DSCFT_RK2_256, target_path)
        parameters_files = ["Integer_Parameters.dat", "Real_Parameters.dat"]
        copy_files(source_path, target_path, parameters_files)
        rename_copy(source_path, target_path)
        time.sleep(3)
        #
        cmd_sh = "sbatch kcao.sh"
        execute_command(cmd_sh, target_path)
        time.sleep(3)
        #tar
        AB_file = os.path.join(source_path, "AB_NC_DSCFT_RK2_256")
        os.remove(AB_file)
        print(f"removed AB_NC_DSCFT_RK2_256 in Stufe_{x-1:03d}")
            #
        print("Compressing, please wait.....")
        dir_path = source_path
        compressed_dir = compress_to_tar_gz(dir_path, f"tar_Stufe_{x-1:03d}.tar.gz")
        print(f"The directory has been compressed into: {compressed_dir}")
        time.sleep(3)
            #
        print("Deleting the folder, please wait.....")
        shutil.rmtree(source_path)
        time.sleep(3)
        w = 0
        while True:
            file_exist = True
            file_path = os.path.join(target_path, "translational_entropy_j_1000.dat")
            fc_zwei = os.path.join(target_path, "fc_zwei_1000.dat")
            if not os.path.exists(file_path) or not os.path.exists(fc_zwei):
                file_exist = False
            if file_exist:
                print(f"The calculation is completed!---------i={i},j={j}, x=Stufe_{x:03d},time={w} mins")
                break
            w = w + 1
            time.sleep(60)
        time.sleep(60)
        #check
        final_plot =os.path.join(target_path, "final_density_fields_plot_1000.dat")
        record_path = os.path.join(pwd, "record")
        if not os.path.exists(record_path):
            os.makedirs(record_path)
        record_final = os.path.join(record_path, f"{i}-{j}-{x}.dat")
        record_fc_zwei = os.path.join(record_path, "fc_zwei.dat")
        shutil.copy2(final_plot, record_final)
        try:
            with open(fc_zwei, "r") as fc_read:
                fc_list = fc_read.read().splitlines()  # 使用splitlines()避免行末换行符问题
            if fc_list:
                last_line = fc_list[-1].rstrip()  # 移除行末空白字符
                text = f"{i}-{j}-{x}    {last_line}"
                with open(record_fc_zwei, "a") as fc_write:
                    fc_write.write(text + "\n")
                parts = last_line.split()
                if not parts:  # 处理空行情况
                    raise ValueError("解析错误：最后一行为空")
                check_value = int(parts[0])
                print(f"check_value = {check_value}")
                if check_value <= 3:
                    print(f"check_value <= 3, 跳出循环!")
                    break 
            else:
                text = f"{i}-{j}-{x}    default_value"
                print(f"警告：文件 {fc_zwei} 为空，i={i}, j={j}, x={x}")
                with open(record_fc_zwei, "a") as fc_write:
                    fc_write.write(text + "\n")  # 写入默认值
        except FileNotFoundError:
            print(f"错误：文件 {fc_zwei} 不存在")
        except IndexError:
            print(f"错误：文件 {fc_zwei} 的最后一行格式不符合预期")
        except ValueError as e:
            print(f"错误：无法解析数值 - {e}")
        except Exception as e:
            print(f"意外错误：{e}")
        stop += 1
        x += 1
        time.sleep(3)
    print(f"ALL DONE!!!!")

if __name__ == "__main__":
    main()
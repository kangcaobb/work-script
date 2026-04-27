import os
import time
import shutil
import tarfile
#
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

def data_from_path():
    #x
    entries = os.listdir('.')
    numbers = []
    for entry in entries:
        if entry.startswith("Stufe_"):
            number = int(entry.split("_")[1])
            numbers.append(number)
    max_number = max(numbers)
    x = max_number

    return x

#
current_file_path = os.path.abspath(__file__)
pwd = os.path.dirname(current_file_path)

def main():
    x = data_from_path()
    print(f"Stufe_{x:03d}")
    target_path = os.path.join(pwd, f"Stufe_{x:03d}")
    AB_file = os.path.join(target_path, "AB_NC_DSCFT_RK2_256")
    #
    if os.path.exists(AB_file):
        os.remove(AB_file)
        print(f"removed AB_NC_DSCFT_RK2_256 in Stufe_{x:03d}")
    #
    print("Compressing, please wait.....")
    dir_path = target_path
    compressed_dir = compress_to_tar_gz(dir_path, f"tar_Stufe_{x:03d}.tar.gz")
    print(f"The directory has been compressed into: {compressed_dir}")
    time.sleep(3)
    #
    print("Deleting the folder, please wait.....")
    shutil.rmtree(target_path)
    time.sleep(3)
    print(f"ALL DONE!!!")

if __name__ == "__main__":
    main()
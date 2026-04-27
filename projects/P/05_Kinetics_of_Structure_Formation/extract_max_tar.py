import os
import tarfile
import re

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

def main():
    directory = '.'  # 当前目录
    max_file = find_max_numbered_tar_gz(directory)
    if max_file:
        print(f"找到数字最大的文件: {max_file}")
        extract_tar_gz(max_file, directory)
        print(f"已解压 {max_file} 到当前目录")
    else:
        print("未找到匹配的文件")

if __name__ == '__main__':
    main()
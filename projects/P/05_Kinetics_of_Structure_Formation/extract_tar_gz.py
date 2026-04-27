import os
import tarfile

def extract_tar_gz(file_path):
    if not os.path.exists(file_path):
        print(f"Error: File {file_path} does not exist.")
        return
    # 获取解压目录，与文件同名，去掉.tar.gz后缀
    #extract_dir = file_path[:-7]  # 去掉.tar.gz后缀作为目录名
    extract_dir = os.path.dirname(file_path)
    try:
        with tarfile.open(file_path, "r:gz") as tar:
            tar.extractall(path=extract_dir)
            print(f"Successfully extracted {file_path} to {extract_dir}.")
    except Exception as e:
        print(f"Failed to extract {file_path}. Error: {e}")

def batch_extract_tar_gz():
    files = os.listdir(".")
    for file in files:
        if file.endswith(".tar.gz"):
            print(f"Processing file: {file}")
            extract_tar_gz(file)

if __name__ == "__main__":
    print("Starting batch extraction of .tar.gz files...")
    batch_extract_tar_gz()
    print("Batch extraction completed.")

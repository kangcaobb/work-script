import os
import shutil
import subprocess

def file_copy(source_file, target_dir):
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    shutil.copy2(source_file, os.path.join(target_dir, os.path.basename(source_file)))
    print(f"copied {os.path.basename(source_file)}")

def execute_command(command, path):
    subprocess.run(command, shell=True, cwd=path, check=True)
    print(f"Executed---- {command}!")

def move_files(source_folder, destination_folder):
    try:
        for root, dirs, files in os.walk(source_folder):
            for file in files:
                source_file_path = os.path.join(root, file)
                relative_path = os.path.relpath(source_file_path, source_folder)
                destination_file_path = os.path.join(destination_folder, relative_path)
                shutil.move(source_file_path, destination_file_path)
                print(f"successfully moved--{file}")
    except Exception as e:
        print(f"error: {e}")
#
extract_tar_gz = "/home/kcao/caokang/参考代码/05_Kinetics_of_Structure_Formation/extract_tar_gz.py"
#
def main():
    for i in range(34,64):
        print(f"i={i}")
        target_path = f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0/FaiA.eq.0{i}over128_P_INIT/05_Kinetics_of_Structure_Formation/Ns.eq.128_RK2_Method"
        #move Fai
        source_folder = f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Fai/FaiA.eq.0{i}over128_P_INIT"
        move_files(source_folder, target_path)
        os.removedirs(source_folder)
        print(f"successfully removedirs({source_folder})")
        #
        file_copy(extract_tar_gz, target_path)
        #
        cmd_tar = "python3 extract_tar_gz.py"
        execute_command(cmd_tar, target_path)
        #      
        files = os.listdir(target_path)
        for file in files:
            if file.endswith(".tar.gz"):
                print(f"remove file: {file}")
                os.remove(os.path.join(target_path, file))

if __name__ == "__main__":
    main()


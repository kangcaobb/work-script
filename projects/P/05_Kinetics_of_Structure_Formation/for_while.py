import os
import time
import subprocess
import shutil
#
def file_copy(source_file, target_dir):
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    shutil.copy2(source_file, os.path.join(target_dir, os.path.basename(source_file)))
    print(f"copied {os.path.basename(source_file)}")

def execute_command(command, path):
    subprocess.run(command, shell=True, cwd=path, check=True)
    print(f"Executed---- {command}!")
#
while_py = "/p/scratch/memm/sun13/kcao/Myfiles/while_stufe_julich.py"
#
def main():
    for i in range(58, 60):
        for j in [24,25,26,27]:
            target_path = f"/p/scratch/memm/sun13/kcao/FaiA.eq.0{i}over128_P_INIT/05_Kinetics_of_Structure_Formation/Ns.eq.128_RK2_Method/FaiA.eq.0{j}over128_ACB"
            #copy
            file_copy(while_py, target_path)
            time.sleep(3)
            #cmd
            cmd_while = "nohup python3 -u while_stufe_julich.py >> py_process.log 2>&1 &"
            execute_command(cmd_while, target_path)
            #
            print(f"exe_cmd_{i}-{j}")
            time.sleep(5)


if __name__=="__main__":
    main()
"""
存放常用的、自己写的函数
"""
from pathlib import Path
import time
import subprocess
import shutil
import logging

# 配置日志
def setup_logger(
    log_file = None,
    level: int = logging.INFO,
    mode = "a"
) -> None:
    """
    按需配置 root logger。
    如果 log_file 为 None，只输出到控制台。
    """
    # 避免重复配置
    if logging.root.handlers:
        return
    fmt = "%(asctime)s - %(levelname)s - %(message)s"
    handlers = [logging.StreamHandler()]
    if log_file:
        handlers.append(logging.FileHandler(log_file, mode=mode))
    logging.basicConfig(level=level, format=fmt, handlers=handlers)
# log_path = Path(__file__).with_suffix('.log')
# kcao.setup_logger(log_path)
#===================new function=============================
def get_best_available_gpu(candidate_gpus, memory_threshold=1000, util_threshold=30, wait_interval=60):
    """
    不断轮询指定的候选显卡，直到找到一张空闲的卡为止。
    
    参数:
    - candidate_gpus: list, 允许使用的显卡索引列表，按优先级排序。例如 [2, 3]
    - memory_threshold: int, 显存占用阈值(MB)。低于此值认为显存空闲。
    - util_threshold: int, GPU计算利用率阈值(%)。低于此值认为核心空闲。
    - wait_interval: int, 每次检查失败后的等待时间(秒)。
    
    返回:
    - int: 选中的空闲显卡索引。
    """
    logging.info(f"开始请求 GPU 资源，候选列表: {candidate_gpus}")
    
    while True:
        try:
            # 调用系统命令获取实时状态
            result = subprocess.run(
                ['nvidia-smi', '--query-gpu=index,memory.used,utilization.gpu', '--format=csv,noheader,nounits'],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                timeout=10
            )
            
            if result.returncode != 0:
                logging.error(f"nvidia-smi 执行失败: {result.stderr}。等待 {wait_interval} 秒后重试...")
                time.sleep(wait_interval)
                continue
                
            gpu_status = {}
            for line in result.stdout.strip().split('\n'):
                parts = line.split(', ')
                if len(parts) == 3:
                    idx = int(parts[0])
                    mem_used = int(parts[1])
                    util = int(parts[2])
                    gpu_status[idx] = {'mem': mem_used, 'util': util}

            # 严格按优先级检查你的候选卡
            for gpu_id in candidate_gpus:
                if gpu_id in gpu_status:
                    status = gpu_status[gpu_id]
                    if status['mem'] < memory_threshold and status['util'] < util_threshold:
                        # 找到空闲卡，直接返回
                        msg = f"✅ 成功锁定 GPU {gpu_id} (当前显存: {status['mem']}MB, 利用率: {status['util']}%)"
                        logging.info(msg)
                        print(f"\n{msg}")
                        return gpu_id
                    else:
                        # ===== 新增下面这两行调试信息 =====
                        reject_msg = f"⚠️ GPU {gpu_id} 被跳过 -> 显存: {status['mem']}MB, 利用率: {status['util']}%"
                        logging.info(reject_msg)
                        print(reject_msg)
                else:
                    # ===== 新增找不到卡时的提示 =====
                    missing_msg = f"❓ nvidia-smi 没有返回 GPU {gpu_id} 的信息！"
                    logging.warning(missing_msg)
                    print(missing_msg)
                        
            # 如果走到这一步，说明候选列表里的卡全在忙
            logging.info(f"候选显卡 {candidate_gpus} 均满载运行中，等待 {wait_interval} 秒后再次检查...")
            time.sleep(wait_interval)
            
        except FileNotFoundError:
            err_msg = "致命错误：系统中未找到 nvidia-smi 命令。"
            logging.error(err_msg)
            raise SystemExit(err_msg)
        except Exception as e:
            logging.error(f"检查 GPU 状态时发生异常: {e}。等待 {wait_interval} 秒后重试...")
            time.sleep(wait_interval)
#===================function=============================
#1) -------------------------from pathlib import Path----------------------------------
def delete_specific_files(folder_path: Path, file_names) -> None:
    """
    删除指定目录及其所有子目录中与 file_names 列表完全匹配的文件。
    参数:
        folder_path: 目标目录路径
        file_names: 需要删除的文件名列表
    """
    folder_path = Path(folder_path).resolve()
    if not folder_path.is_dir():
        logging.warning(f"目录不存在：{folder_path}")
        return
    deleted_cnt = 0
    for item in folder_path.rglob("*"):
        if item.is_file() and item.name in file_names:
            try:
                item.unlink()
                deleted_cnt += 1
                logging.info(f"Deleted:{item.name}")
            except Exception as e:
                logging.error(f"Deletion failed {item}：{e}")
    logging.info(f"In {folder_path} deleted {deleted_cnt} target files.")
#2) ----------------------from pathlib import Path and import shutil-----------------------------
def copy_files(source_folder, destination_folder):
    source_folder = Path(source_folder)
    destination_folder = Path(destination_folder)
    # 检查源目录和目标目录是否存在
    if not source_folder.is_dir():
        raise ValueError(f"Source folder '{source_folder}' does not exist or is not a directory.")
    # if not destination_folder.is_dir():
    #     raise ValueError(f"Destination folder '{destination_folder}' does not exist or is not a directory.")
    try:
        # 确保目标目录存在
        destination_folder.mkdir(parents=True, exist_ok=True)
        # 遍历源目录
        for p in source_folder.rglob("*"):
            if p.is_file():
                source_file_path = p
                relative_path = p.relative_to(source_folder)
                destination_file_path = destination_folder / relative_path
                # 确保目标文件的目录存在
                destination_file_path.parent.mkdir(parents=True, exist_ok=True)
                # 复制文件
                shutil.copy2(source_file_path, destination_file_path)
                logging.info(f"Successfully copied: {source_file_path} -> {destination_file_path}")
    except Exception as e:
        logging.error(f"Error: {e}", exc_info=True)

def copy_list_files(source_dir,target_dir,files_to_copy) -> None:
    """
    将指定文件列表从 source_dir 复制到 target_dir（保留文件名）。
    参数:
        source_dir : 源目录路径
        target_dir : 目标目录路径（不存在则自动创建）
        files_to_copy : 要复制的文件名列表（仅文件名，不含路径）
    """
    source_dir = Path(source_dir)
    target_dir = Path(target_dir)
    # 确保源目录存在
    if not source_dir.is_dir():
        raise ValueError(f"Source folder '{source_dir}' does not exist or is not a directory.")
    # 确保目标目录存在
    target_dir.mkdir(parents=True, exist_ok=True)

    for fname in files_to_copy:
        src = source_dir / fname
        dst = target_dir / fname
        if not src.exists():
            raise FileNotFoundError(f"File {src} does not exist")
        try:
            shutil.copy2(src, dst)
            logging.info(f"Copied: {fname}")
        except Exception as exc:
            logging.error(f"Failed to copy {src}: {exc}", exc_info=True)

def file_copy(source_file, target_dir):
    """
    source_file : 源文件路径
    target_dir  : 目标目录（不存在则自动创建）
    """
    source = Path(source_file)
    target = Path(target_dir)
    if not source.is_file():
        raise FileNotFoundError(f"File {source} does not exist")
    target.mkdir(parents=True, exist_ok=True)
    dest = target / source.name
    try:
        shutil.copy2(source, dest)
        logging.info(f"Copied: {source.name}")
    except Exception as exc:
        logging.error(f"Failed to copy {source}: {exc}", exc_info=True)

def rename_copy(reference_dir: Path,target_dir: Path,file_mapping) -> None:
    """
    将 reference_dir 中的文件按映射改名后复制到 target_dir。
    reference_dir : 源目录
    target_dir    : 目标目录（不存在则自动创建）
    file_mapping = [
        ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
        ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat")
    ]
    """
    ref_dir = Path(reference_dir)
    tgt_dir = Path(target_dir)
    tgt_dir.mkdir(parents=True, exist_ok=True)
    for old_name, new_name in file_mapping:
        src = ref_dir / old_name
        dst = tgt_dir / new_name
        if not src.is_file():
            raise FileNotFoundError(f"File {src} does not exist")
        try:
            shutil.copy2(src, dst)
            logging.info(f"Copied & renamed: {src.name} -> {dst.name}")
        except Exception as exc:
            logging.error(f"Failed to copy {src}: {exc}", exc_info=True)

#3)--------------------------with open file or Path.read()------------------------------
#   from pathlib import Path
def read_file(file_path: Path) -> dict:
    file_dict = {}
    with open(file_path, "r") as file:
        for line in file:
            line = line.strip()
            #跳过空行和注释行
            if not line or line.startswith("#"):
                    continue
            parts = line.split()
            name = parts[0].strip()
            content = parts[1].strip()
            file_dict[name] = content
    return file_dict

def modify_file(file_path: Path, i: float) -> None:
    file_path = Path(file_path)
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines(keepends=True)
        lines[1] = f" {i};\n"
        file_path.write_text("".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.parent}-----{i}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")
    except Exception as e:
        logging.error(f"Unexpected error: {e}", exc_info=True)
#4) ----------------------------------import subprocess----------------------------------
"""
subprocess.run等待命令执行结束
subprocess.run(command, shell=True, cwd=path, check=True)
subprocess.Popen创建子进程后立即返回，可继续 Python代码
subprocess.Popen(command, shell=True, cwd=path)
"""
def command_run(command: str, path: Path) -> None:
    subprocess.run(command, shell=True, cwd=path, check=True)
    logging.info(f"Executed---- {command}!")

def command_popen(command: str, path: Path) -> None:
    proc = subprocess.Popen(command, shell=True, cwd=path)
    logging.info(f"Executed---- {command}!")
    logging.info(f"cmd_proc:{proc.pid + 1}!")

#5) ----------------------------------import time----------------------------------
#   from pathlib import Path
def wait_for_file(file_path: Path, *, interval: int = 30, max_wait=None) -> None:
    """阻塞直到文件出现或超时。"""
    waited = 0
    while not file_path.exists():
        if max_wait and waited >= max_wait:
            raise TimeoutError(f"{file_path} not found after {max_wait}s")
        logging.info("Waiting for %s ... (%ds, totally %ds)", file_path.name, interval, waited)
        time.sleep(interval)
        waited += interval
#
def modify_optimization_file(file_path, start, end):
    try:
        delta = end - start
        lines = file_path.read_text(encoding="utf-8").splitlines()
        lines[9] = f"#define number {delta}"

        if delta == 10:
            b = start + 4.5
            a = b - 2
            c = b + 2
            lines[58] = f" ax={a / 100:.3f};"
            lines[60] = f" bx={b / 100:.3f};"
            lines[62] = f" cx={c / 100:.3f};"
        elif delta == 11:
            b = start + 5
            a = b - 2
            c = b + 2
            lines[58] = f" ax={a / 100:.2f};"
            lines[60] = f" bx={b / 100:.2f};"
            lines[62] = f" cx={c / 100:.2f};"
        else:
            raise SystemExit("Unknown delta")

        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info("Modified optimization file")
    except Exception as e:
        logging.error(f"Error: {e}")
#
#========================main=====================
def main() -> None:
    print(f"Welcome to my function library!")

if __name__ == "__main__":
    main()
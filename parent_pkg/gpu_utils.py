"""
GPU管理工具模块
"""
import subprocess
import time
import logging


def get_best_available_gpu(
    candidate_gpus,
    memory_threshold: int = 1000,
    util_threshold: int = 30,
    wait_interval: int = 60
) -> int:
    """
    不断轮询指定的候选显卡，直到找到一张空闲的卡为止。
    
    参数:
        candidate_gpus: 允许使用的显卡索引列表，按优先级排序。例如 [2, 3]
        memory_threshold: 显存占用阈值(MB)。低于此值认为显存空闲。
        util_threshold: GPU计算利用率阈值(%)。低于此值认为核心空闲。
        wait_interval: 每次检查失败后的等待时间(秒)。
    
    返回:
        int: 选中的空闲显卡索引。
    
    示例:
        >>> gpu_id = get_best_available_gpu([0, 1, 2, 3])
        >>> print(f"使用 GPU {gpu_id}")
    """
    logging.info(f"开始请求 GPU 资源，候选列表: {candidate_gpus}")
    
    while True:
        try:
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

            for gpu_id in candidate_gpus:
                if gpu_id in gpu_status:
                    status = gpu_status[gpu_id]
                    if status['mem'] < memory_threshold and status['util'] < util_threshold:
                        msg = f"✅ 成功锁定 GPU {gpu_id} (当前显存: {status['mem']}MB, 利用率: {status['util']}%)"
                        logging.info(msg)
                        print(f"\n{msg}")
                        return gpu_id
                    else:
                        reject_msg = f"⚠️ GPU {gpu_id} 被跳过 -> 显存: {status['mem']}MB, 利用率: {status['util']}%"
                        logging.info(reject_msg)
                        print(reject_msg)
                else:
                    missing_msg = f"❓ nvidia-smi 没有返回 GPU {gpu_id} 的信息！"
                    logging.warning(missing_msg)
                    print(missing_msg)
                        
            logging.info(f"候选显卡 {candidate_gpus} 均满载运行中，等待 {wait_interval} 秒后再次检查...")
            time.sleep(wait_interval)
            
        except FileNotFoundError:
            err_msg = "致命错误：系统中未找到 nvidia-smi 命令。"
            logging.error(err_msg)
            raise SystemExit(err_msg)
        except Exception as e:
            logging.error(f"检查 GPU 状态时发生异常: {e}。等待 {wait_interval} 秒后重试...")
            time.sleep(wait_interval)

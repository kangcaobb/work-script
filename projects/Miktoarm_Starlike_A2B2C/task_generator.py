import json
import re
from pathlib import Path
# ===================== 1. 核心配置区 =====================
# 需要将任务切分成几个文件 (并发数量)
SPLIT_NUM = 4
def build_task_queue():
    """
    【核心生成器】：在这里用 Python 代码自由组合你的计算任务！
    利用 for 循环，告别臃肿的静态配置。
    """
    tasks = []

    # ---------------------------------------------------------
    # 示例 1: 扫描 DG_C，f 从 0.144 到 0.216，步长 0.012
    # ---------------------------------------------------------
    start_f1 = 0.144
    end_f1 = 0.216
    step1 = 0.012
    # 计算需要走多少步：round 解决浮点数精度问题
    steps1 = int(round((end_f1 - start_f1) / step1)) + 1 
    
    for i in range(steps1):
        curr_f = round(start_f1 + i * step1, 3)
        tasks.append({
            "name": "DG_C", 
            "f": curr_f, 
            "fa1": 0, 
            "mode": "auto", 
            "signal": 1
        })

    # ---------------------------------------------------------
    # 示例 2: 扫描 Q220，你可以直接把 f 写进列表里遍历
    # ---------------------------------------------------------
    for curr_f in [0.204, 0.216, 0.228, 0.240]:
        tasks.append({
            "name": "Q220", 
            "f": curr_f, 
            "fa1": 0, 
            "mode": "auto", 
            "signal": 1
        })

    # ---------------------------------------------------------
    # 示例 3: (进阶) 二维相图扫描！同时改变 f 和 fa1
    # ---------------------------------------------------------
    # for curr_f in [0.120, 0.132]:
    #     for curr_fa1 in range(0, 3):  # fa1 取 0, 1, 2
    #         tasks.append({
    #             "name": "SD_0", 
    #             "f": curr_f, 
    #             "fa1": curr_fa1, 
    #             "mode": "auto", 
    #             "signal": 1
    #         })

    return tasks

# ===================== 2. 本地路径配置区 =====================
BASE_CALC_PATH = Path(
    "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Miktoarm_Starlike_A2B2C/k_eq_1.0_and_chi_eq_162/Ns.eq.500_RK2_Method/")

# ===================== 3. 核心功能：智能寻路与 i 值提取 =====================
def find_closest_anfangs(target_name, target_f, target_fa1):
    """扫描本地目录，寻找最佳初始场，并智能提取 initial_i"""
    print(f"🔍 正在为 {target_name} (f={target_f}, fa1={target_fa1}) 寻找最佳初始场...")

    if not BASE_CALC_PATH.exists():
        print(f"⚠️ 警告：找不到基础目录 {BASE_CALC_PATH}")
        return "DIR_NOT_FOUND", 0

    best_path = None
    min_distance = float('inf')
    best_priority = 1  

    pattern = f"f_eq_fa_eq_fc_eq_*/ε_eq_*/*{target_name}*/*{target_name}*/RK2_SCFT_Calculations"

    for current_path in BASE_CALC_PATH.glob(pattern):
        path_str = str(current_path)
        f_match = re.search(r'f_eq_fa_eq_fc_eq_([0-9.]+)', path_str)
        fa1_match = re.search(r'ε_eq_([0-9]+)over[0-9]+', path_str)

        if f_match and fa1_match:
            curr_f = float(f_match.group(1))
            curr_fa1 = int(fa1_match.group(1))
            
            distance = abs(curr_f - target_f) * 100 + abs(curr_fa1 - target_fa1)
            current_priority = 0 if "Optimierung_" in path_str else 1
            
            if distance < min_distance - 1e-6:
                min_distance = distance
                best_priority = current_priority
                best_path = path_str
            elif abs(distance - min_distance) <= 1e-6:
                if current_priority < best_priority:
                    best_priority = current_priority
                    best_path = path_str

    if best_path:
        priority_label = "Optimierung" if best_priority == 0 else "普通"
        print(f"   ✅ 匹配成功 (偏差值: {min_distance:.3f}, 类别: {priority_label}) -> {best_path}")

        initial_i = 0
        real_params_file = Path(best_path) / "Real_Parameters.dat"
        if real_params_file.exists():
            try:
                with open(real_params_file, "r") as f:
                    lines = f.readlines()
                    if len(lines) >= 4:
                        raw_str = lines[3].strip()
                        val_f = float(raw_str)

                        clean_str = raw_str.rstrip('0') if '.' in raw_str else raw_str
                        if clean_str.endswith('.'): clean_str = clean_str[:-1]

                        if '.' in clean_str:
                            decimals = len(clean_str.split('.')[1])
                            if decimals == 1:
                                initial_i = int(round(val_f * 10))
                            else:
                                initial_i = int(round(val_f * 100))
                        else:
                            initial_i = int(val_f)

                        print(f"   ✅ 成功从 Real_Parameters.dat 提取 initial_i: {initial_i}")
                    else:
                        print(f"   ⚠️ {real_params_file.name} 行数不足 4 行！")
            except Exception as e:
                print(f"   ❌ 读取 {real_params_file.name} 时发生错误: {e}")
        else:
            print(f"   ⚠️ 找不到参数文件: {real_params_file}")

        return best_path, initial_i
    else:
        print(f"   ❌ 未能找到任何包含结构 {target_name} 的历史计算记录！")
        return "NOT_FOUND_PLEASE_CHECK_MANUALLY", 0
# ===================== 4. 主程序 =====================
def main():
    print(f"🚀 正在执行 Python 任务生成器...")
    
    # 1. 直接运行你写的 Python 循环代码，生成任务列表
    raw_tasks = build_task_queue()
    
    if not raw_tasks:
        print("❌ 错误：任务队列为空，请在 build_task_queue() 中编写生成逻辑！")
        return
        
    print(f"✅ 成功通过 For 循环展开了 {len(raw_tasks)} 个计算节点。正在启动本地寻路注入...")
    print("-" * 50)

    # 2. 为每一个任务自动寻找最佳路径和 initial_i
    for task in raw_tasks:
        target_f = task['f']
        target_fa1 = task['fa1']
        target_name = task['name']
        task['anfangs_path'], task['initial_i'] = find_closest_anfangs(target_name, target_f, target_fa1)

    # 3. 自动分发机制
    num_splits = SPLIT_NUM 
    split_tasks = [[] for _ in range(num_splits)]
    
    for i, task in enumerate(raw_tasks):
        split_tasks[i % num_splits].append(task)

    # 4. 写入本地硬盘
    print("-" * 50)
    for i in range(num_splits):
        file_name = f"tasks_{i + 1}.json" if num_splits > 1 else "tasks.json"
        
        if not split_tasks[i]:
            continue
            
        with open(file_name, "w", encoding="utf-8") as f:
            json.dump(split_tasks[i], f, indent=4, ensure_ascii=False)

        print(f"📦 [{file_name}] 生成完毕，内含 {len(split_tasks[i])} 个任务。")

    print("🎉 物理层数据注入与文件切分全部完成！可以启动计算集群了。")

if __name__ == "__main__":
    main()
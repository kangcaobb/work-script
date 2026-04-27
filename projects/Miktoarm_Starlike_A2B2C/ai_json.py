import os
import json
import sys
import re
from pathlib import Path
from zai import ZhipuAiClient
from dotenv import load_dotenv

# ===================== 1. 基础配置区 =====================
load_dotenv()
api_key = os.getenv("ZHIPU_API_KEY")
if not api_key:
    print("❌ 严重错误：找不到 ZHIPU_API_KEY，请检查 .env 文件！")
    sys.exit(1)

client = ZhipuAiClient(api_key=api_key)
MODEL_NAME = "glm-4.5-air"

# ===================== 2. 本地路径配置区 =====================
BASE_CALC_PATH = Path(
    "/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Miktoarm_Starlike_A2B2C/k_eq_1.0_and_chi_eq_162/Ns.eq.500_RK2_Method/")


# ===================== 3. 核心功能：智能寻路引擎 =====================
def find_closest_anfangs(target_name, target_f, target_fa1):
    """
    扫描本地目录，寻找与目标参数 (f, fa1) 最接近的已有计算结果路径。
    新增：距离相同时，优先选择包含 'Optimierung_' 的路径。
    """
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


# ===================== 4. 核心功能：大模型参数提取 =====================
def generate_tasks_params(user_instruction):
    """只让 AI 提取基础物理参数，不生成路径"""
    system_prompt = """
    你是一个极其严谨的科学计算参数提取器。你的最终输出必须是且仅仅是一个合法的 JSON 数组。
    不能包含任何 Markdown 标记（如 ```json 等）或多余的解释。
    JSON 对象必须严格包含以下键：f, fa1, name, mode, signal。其中 mode 默认为 "auto"，signal 默认为 1。
    【绝对禁止】生成 initial_i 和 anfangs_path 键。
    """
    print(f"🧠 正在唤醒智谱 AI ({MODEL_NAME}) 分析您的自然语言指令...")

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_instruction}
            ],
            temperature=0.1,
            max_tokens=4096  # 优化 1：改为安全上限，避免超过模型容量导致静默失败
        )

        json_text = response.choices[0].message.content.strip()

        # 优化 2：更强力的格式清洗，无论AI前面加了什么乱七八糟的都能洗干净
        json_text = json_text.strip("` \n")
        if json_text.lower().startswith("json"):
            json_text = json_text[4:].strip()

        return json_text

    except Exception as e:
        print(f"❌ API 调用失败，请检查网络或 API Key: {e}")
        return None


# ===================== 5. 主程序与分发调度 =====================
def main():
    # ===================== 【核心配置区 → 你只改这里！】=====================
    SPLIT_NUM = 4
    USER_INSTRUCTION = "我要算 DG_C，f从0.144到0.216，步长0.012,fa1=0;Q220,f从0.204到0.240，步长0.012,fa1=0"
    # ==================================================================

    user_instruction = USER_INSTRUCTION
    if not user_instruction:
        print("👇 请输入您的计算要求 (例如：我要算 SD_0，f从0.12到0.15...)")
        user_instruction = input(">>> ")
        if not user_instruction.strip():
            print("❌ 错误：您没有输入任何要求，程序退出。")
            return

    json_str = generate_tasks_params(user_instruction)

    # 优化 3：明确捕捉 AI 返回为空的异常情况
    if not json_str:
        print("❌ 严重错误：大模型返回了空数据或调用失败！请检查上述日志。")
        return

    try:
        raw_tasks = json.loads(json_str)
        print(f"✅ AI 成功解析出 {len(raw_tasks)} 个计算节点。正在启动本地寻路注入...")
        print("-" * 50)
    except json.JSONDecodeError as e:
        print("❌ AI 生成的内容不是合法的 JSON 格式，解析失败！")
        print(f"🔍 错误详情：{e}")
        print("📜 AI 输出原文如下：")
        print(json_str)
        return

    for task in raw_tasks:
        target_f = float(task.get('f', 0))
        target_fa1 = int(task.get('fa1', 0))
        target_name = task.get('name', 'UNKNOWN')
        task['anfangs_path'], task['initial_i'] = find_closest_anfangs(target_name, target_f, target_fa1)

    num_splits = SPLIT_NUM
    split_tasks = [[] for _ in range(num_splits)]

    for i, task in enumerate(raw_tasks):
        split_tasks[i % num_splits].append(task)

    print("-" * 50)
    for i in range(num_splits):
        file_name = f"tasks_test_{i + 1}.json" if num_splits > 1 else "tasks.json"

        # 优化 4：如果分出来的任务列表是空的，就不生成多余的空文件
        if not split_tasks[i]:
            continue

        with open(file_name, "w", encoding="utf-8") as f:
            json.dump(split_tasks[i], f, indent=4, ensure_ascii=False)

        print(f"📦 [{file_name}] 生成完毕，内含 {len(split_tasks[i])} 个任务。")

    print("🎉 全部处理完成！请检查当前目录下的 tasks 文件，然后通过运行脚本启动计算。")


if __name__ == "__main__":
    main()
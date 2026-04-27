# 项目规则

## 函数库使用
本项目有自定义函数库 `parent_pkg`，包含以下功能：
- 文件操作：copy_files, file_copy, rename_copy, copy_list_files
- GPU管理：get_best_available_gpu
- 命令执行：command_run, command_popen
- SCFT计算：get_free_energy, modify_optimization_file_unified 等

**重要**: 使用前请先查看 parent_pkg/function_index.json 了解可用函数。
优先使用已有函数，避免重复造轮子。

## 导入方式
```python
import sys
from pathlib import Path

package_path = "/home/kcao/桌面/python_code/my_work/"
if package_path not in sys.path:
    sys.path.append(package_path)

from parent_pkg import setup_logger, copy_files, command_run
```

## 项目结构
- parent_pkg/     : 函数库（通用工具）
- projects/       : 各项目目录（具体任务）
- _archive/       : 归档的旧代码

## 编码规范
- 使用 pathlib.Path 处理所有路径，不使用 os.path 或字符串拼接
- 使用 logging 模块记录日志，不使用 print
- 日志文件放在脚本同目录，命名为 script_name.log
- 函数需要有清晰的 docstring（中文）

## GPU使用规范
- 使用 get_best_available_gpu([0, 1, 2, 3]) 自动选择空闲GPU
- 命令格式: `CUDA_VISIBLE_DEVICES={gpu_id} ./executable`

## 常用路径
- 计算代码: /media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/
- 数据文件: /media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/myfiles/

## SCFT计算流程
1. 准备参数文件 → 使用 modify_optimization_file_unified
2. 执行RK2计算 → 使用 command_run
3. 收集结果 → 使用 get_free_energy
4. 优化尺寸 → 使用 modify_optimization_file_unified

## 错误处理
- 使用 try-except 捕获异常
- 使用 logging.error() 记录错误
- 关键操作失败时使用 raise SystemExit(1) 退出

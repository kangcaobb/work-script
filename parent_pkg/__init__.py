"""
parent_pkg: 个人Python函数库
============================

使用方式:
    from parent_pkg import copy_files, get_best_available_gpu, setup_logger
    
或者:
    import parent_pkg as pk
    pk.copy_files(src, dst)

模块说明:
    - file_ops: 文件操作函数
    - subprocess_utils: 命令执行函数
    - gpu_utils: GPU管理函数
    - logging_utils: 日志配置函数
    - text_utils: 文本处理函数
    - scft_utils: SCFT计算相关函数
"""

from .logging_utils import setup_logger
from .gpu_utils import get_best_available_gpu
from .subprocess_utils import command_run, command_popen
from .file_ops import (
    copy_files,
    copy_list_files,
    file_copy,
    rename_copy,
    delete_specific_files,
    wait_for_file,
)
from .text_utils import (
    read_file,
    update_line,
    modify_line_by_index,
    modify_file_value,
)
from .scft_utils import (
    get_free_energy,
    get_sym,
    extract_grid_parameters,
    get_i_from_opt_size_file,
    format_energy_output,
    modify_optimization_file_unified,
)

__version__ = "1.0.0"

__all__ = [
    "setup_logger",
    "get_best_available_gpu",
    "command_run",
    "command_popen",
    "copy_files",
    "copy_list_files",
    "file_copy",
    "rename_copy",
    "delete_specific_files",
    "wait_for_file",
    "read_file",
    "update_line",
    "modify_line_by_index",
    "modify_file_value",
    "get_free_energy",
    "get_sym",
    "extract_grid_parameters",
    "get_i_from_opt_size_file",
    "format_energy_output",
    "modify_optimization_file_unified",
]

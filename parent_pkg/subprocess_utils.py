"""
命令执行工具模块
"""
import subprocess
import logging
from pathlib import Path


def command_run(command: str, path: Path) -> None:
    """
    同步执行shell命令，等待命令执行结束。
    
    参数:
        command: 要执行的命令字符串
        path: 执行命令的工作目录
    
    示例:
        >>> command_run("gcc main.c -o main && ./main", Path("/home/user/project"))
    """
    subprocess.run(command, shell=True, cwd=path, check=True)
    logging.info(f"Executed---- {command}!")


def command_popen(command: str, path: Path) -> None:
    """
    异步执行shell命令，创建子进程后立即返回。
    
    参数:
        command: 要执行的命令字符串
        path: 执行命令的工作目录
    
    示例:
        >>> command_popen("nohup ./long_running_task &", Path("/home/user/project"))
    """
    proc = subprocess.Popen(command, shell=True, cwd=path)
    logging.info(f"Executed---- {command}!")
    logging.info(f"cmd_proc:{proc.pid + 1}!")

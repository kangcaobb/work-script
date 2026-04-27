"""
日志配置工具模块
"""
import logging
from pathlib import Path


def setup_logger(
    log_file=None,
    level: int = logging.INFO,
    mode: str = "a"
) -> None:
    """
    按需配置 root logger。
    
    参数:
        log_file: 日志文件路径，如果为 None 则只输出到控制台
        level: 日志级别，默认 INFO
        mode: 文件写入模式，默认追加 ('a')
    
    示例:
        >>> setup_logger()  # 只输出到控制台
        >>> setup_logger(Path(__file__).with_suffix('.log'))  # 输出到文件和控制台
    """
    if logging.root.handlers:
        return
    fmt = "%(asctime)s - %(levelname)s - %(message)s"
    handlers = [logging.StreamHandler()]
    if log_file:
        handlers.append(logging.FileHandler(log_file, mode=mode))
    logging.basicConfig(level=level, format=fmt, handlers=handlers)

"""
文本处理工具模块
"""
import logging
from pathlib import Path


def read_file(file_path: Path) -> dict:
    """
    读取参数文件，返回键值对字典。
    文件格式：每行一个键值对，空行和 # 开头的行被忽略。
    
    参数:
        file_path: 参数文件路径
    
    返回:
        dict: 键值对字典
    
    示例:
        >>> params = read_file(Path("parameters.txt"))
        >>> print(params["chi_ab"])
    """
    file_dict = {}
    with open(file_path, "r") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            name = parts[0].strip()
            content = parts[1].strip()
            file_dict[name] = content
    return file_dict


def update_line(lines: list, var_name: str, value) -> None:
    """
    在文件行列表中更新指定变量的值。
    查找以 "var_name=" 开头的行，并替换其值。
    
    参数:
        lines: 文件行列表（会被原地修改）
        var_name: 变量名
        value: 新值
    
    示例:
        >>> lines = ["chi_ab=60.0;", "chi_ac=162.0;"]
        >>> update_line(lines, "chi_ab", "80.0")
        >>> print(lines[0])  # "chi_ab=80.0;"
    """
    target = f"{var_name}="
    for idx, line in enumerate(lines):
        if line.strip().startswith(target):
            leading = line[:len(line) - len(line.lstrip())]
            lines[idx] = f"{leading}{var_name}={value};"
            return
    logging.warning(f"Not found: {target}")


def modify_line_by_index(file_path: Path, line_index: int, new_content: str) -> None:
    """
    修改文件中指定行的内容。
    
    参数:
        file_path: 文件路径
        line_index: 行索引（从0开始）
        new_content: 新的行内容
    
    示例:
        >>> modify_line_by_index(Path("config.c"), 5, "chi_ab=80.0;")
    """
    file_path = Path(file_path)
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines(keepends=True)
        lines[line_index] = new_content + "\n" if not new_content.endswith("\n") else new_content
        file_path.write_text("".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path}: line {line_index}")
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")
    except Exception as e:
        logging.error(f"Unexpected error: {e}", exc_info=True)


def modify_file_value(file_path: Path, i: float) -> None:
    """
    修改文件第2行的数值（通用版本）。
    
    参数:
        file_path: 文件路径
        i: 新的数值
    
    示例:
        >>> modify_file_value(Path("parameters.dat"), 3.5)
    """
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

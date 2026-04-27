"""
SCFT计算相关工具模块
包含自洽场论计算相关的通用函数
"""
import logging
from pathlib import Path


def get_free_energy(file_path):
    """
    从文件中提取自由能值。
    查找以 'free_energy=' 开头的行，返回等号后的数值。
    
    参数:
        file_path: 文件路径
    
    返回:
        float: 自由能值，如果未找到则返回 None
    
    示例:
        >>> energy = get_free_energy(Path("result.dat"))
        >>> print(f"Free energy: {energy}")
    """
    free_energy = None
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line.startswith('free_energy='):
                value_str = line.split('=', 1)[1].strip()
                free_energy = float(value_str)
                break
    return free_energy


def get_sym(s, sym_map):
    """
    根据结构名称获取对称性信息。
    
    参数:
        s: 结构名称
        sym_map: 结构名称到对称性信息的映射字典
    
    返回:
        list: [对称性名称, 优化名称]
    
    示例:
        >>> sym_map = {"Q220": ["Q220_I43d_Symmetry", "Q220_I43d"]}
        >>> get_sym("Q220", sym_map)
        ['Q220_I43d_Symmetry', 'Q220_I43d']
    """
    if s in sym_map:
        return sym_map[s]
    elif s in ["DG_C", "csBCC", "n4s2_DG", "6_6_6"]:
        return [s, s]
    else:
        raise ValueError(f"无效值：{s}")


def extract_grid_parameters(filename):
    """
    从文件名中提取网格参数。
    
    参数:
        filename: 包含网格信息的文件名
    
    返回:
        tuple: (nx, ny, nz) 网格参数
    
    示例:
        >>> nx, ny, nz = extract_grid_parameters("grid_32_32_32.dat")
    """
    import re
    match = re.search(r'(\d+)_(\d+)_(\d+)', filename)
    if match:
        return int(match.group(1)), int(match.group(2)), int(match.group(3))
    return None, None, None


def get_i_from_opt_size_file(opt_size_file):
    """
    从优化尺寸文件中提取最优尺寸值。
    
    参数:
        opt_size_file: 优化尺寸文件路径
    
    返回:
        float: 最优尺寸值
    
    示例:
        >>> i = get_i_from_opt_size_file(Path("size_and_free_energy.dat"))
    """
    for line in opt_size_file.read_text().splitlines():
        if line.strip().startswith("size="):
            return float(line.split("=")[1].strip())
    return None


def format_energy_output(energy: float) -> str:
    """
    根据能量值大小选择合适的输出格式。
    
    参数:
        energy: 能量值
    
    返回:
        str: 格式化后的能量字符串
    
    示例:
        >>> format_energy_output(-123.456)
        '-123.4560000000000'
    """
    if -1000.0 < energy <= -100.0:
        return f"{energy:18.12f}"
    elif -100.0 < energy <= -10.0:
        return f"{energy:18.13f}"
    elif -10.0 < energy <= -1.0:
        return f"{energy:18.14f}"
    elif -1.0 < energy <= -0.1:
        return f"{energy:18.15f}"
    elif -0.1 < energy <= 0.0:
        return f"{energy:23.15E}"
    elif 0.0 < energy <= 0.1:
        return f"{energy:23.15E}"
    elif 0.1 < energy <= 1.0:
        return f"{energy:18.15f}"
    elif 1.0 < energy <= 10.0:
        return f"{energy:18.14f}"
    elif 10.0 < energy <= 100.0:
        return f"{energy:18.13f}"
    elif 100.0 < energy <= 1000.0:
        return f"{energy:18.12f}"
    else:
        return f"{energy:23.15E}"


def modify_optimization_file_unified(file_path, start, end, mode: str = "size", **kwargs):
    """
    统一的优化文件修改函数，支持多种修改模式。
    
    参数:
        file_path: 文件路径
        start: 起始值
        end: 结束值
        mode: 修改模式
            - "size": 修改尺寸相关参数 (delta = end - start)
            - "boundary": 修改边界相关参数
        **kwargs: 其他参数，如 f (分数), name, nx, ny, nz 等
    
    示例:
        >>> modify_optimization_file_unified(Path("opt.c"), 370, 381, mode="size")
        >>> modify_optimization_file_unified(Path("opt.c"), 39, 0.24, mode="boundary", f=0.24)
    """
    file_path = Path(file_path)
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
        
        if mode == "size":
            delta = end - start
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
                
        elif mode == "boundary":
            f = kwargs.get('f', 0.24)
            p = start + 2
            q = start + 3
            a = p / (500 * f - p)
            c = q / (500 * f - q)
            lines[103] = f"    double extremum_x = find_extremum(xa, ya, n, {a}, {c});"
            
        elif mode == "grid":
            name = kwargs.get('name', '')
            nx = kwargs.get('nx', 32)
            ny = kwargs.get('ny', 32)
            nz = kwargs.get('nz', 32)
            fa1 = kwargs.get('fa1', 0)
            fa2 = kwargs.get('fa2', 0)
            i = end
            
            lines[9] = f"#define number {i}"
            lines[50] = f" nx={nx};"
            lines[52] = f" ny={ny};"
            lines[54] = f" nz={nz};"
            
        file_path.write_text("\n".join(lines), encoding="utf-8")
        logging.info(f"Modified {file_path.name} | mode={mode}")
        
    except FileNotFoundError:
        logging.error(f"Error: File {file_path} not found.")
    except IndexError:
        logging.error(f"Error: File {file_path} does not have enough lines.")
    except Exception as e:
        logging.error(f"Unexpected error: {e}", exc_info=True)

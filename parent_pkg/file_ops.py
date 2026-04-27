"""
文件操作工具模块
"""
import shutil
import logging
from pathlib import Path


def delete_specific_files(folder_path: Path, file_names) -> None:
    """
    删除指定目录及其所有子目录中与 file_names 列表完全匹配的文件。
    
    参数:
        folder_path: 目标目录路径
        file_names: 需要删除的文件名列表
    
    示例:
        >>> delete_specific_files(Path("/home/user/project"), ["temp.dat", "cache.txt"])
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


def copy_files(source_folder, destination_folder):
    """
    递归复制整个目录结构，保持相对路径不变。
    
    参数:
        source_folder: 源目录路径
        destination_folder: 目标目录路径（不存在则自动创建）
    
    示例:
        >>> copy_files("/data/experiment1", "/backup/experiment1")
    """
    source_folder = Path(source_folder)
    destination_folder = Path(destination_folder)
    if not source_folder.is_dir():
        raise ValueError(f"Source folder '{source_folder}' does not exist or is not a directory.")
    try:
        destination_folder.mkdir(parents=True, exist_ok=True)
        for p in source_folder.rglob("*"):
            if p.is_file():
                source_file_path = p
                relative_path = p.relative_to(source_folder)
                destination_file_path = destination_folder / relative_path
                destination_file_path.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source_file_path, destination_file_path)
                logging.info(f"Successfully copied: {source_file_path} -> {destination_file_path}")
    except Exception as e:
        logging.error(f"Error: {e}", exc_info=True)


def copy_list_files(source_dir, target_dir, files_to_copy) -> None:
    """
    将指定文件列表从 source_dir 复制到 target_dir（保留文件名）。
    
    参数:
        source_dir: 源目录路径
        target_dir: 目标目录路径（不存在则自动创建）
        files_to_copy: 要复制的文件名列表（仅文件名，不含路径）
    
    示例:
        >>> copy_list_files("/data/src", "/data/dst", ["file1.dat", "file2.dat"])
    """
    source_dir = Path(source_dir)
    target_dir = Path(target_dir)
    if not source_dir.is_dir():
        raise ValueError(f"Source folder '{source_dir}' does not exist or is not a directory.")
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
    复制单个文件到目标目录。
    
    参数:
        source_file: 源文件路径
        target_dir: 目标目录（不存在则自动创建）
    
    示例:
        >>> file_copy("/data/source.dat", "/backup/")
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


def rename_copy(reference_dir: Path, target_dir: Path, file_mapping) -> None:
    """
    将 reference_dir 中的文件按映射改名后复制到 target_dir。
    
    参数:
        reference_dir: 源目录
        target_dir: 目标目录（不存在则自动创建）
        file_mapping: 文件名映射列表，格式为 [(原文件名, 新文件名), ...]
    
    示例:
        >>> file_mapping = [
        ...     ("final_fluctuating_field_a.dat", "Anfangs_Fluctuating_Field_a.dat"),
        ...     ("final_fluctuating_field_b.dat", "Anfangs_Fluctuating_Field_b.dat")
        ... ]
        >>> rename_copy("/data/src", "/data/dst", file_mapping)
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


def wait_for_file(file_path: Path, *, interval: int = 30, max_wait=None) -> None:
    """
    阻塞直到文件出现或超时。
    
    参数:
        file_path: 等待的文件路径
        interval: 检查间隔时间（秒）
        max_wait: 最大等待时间（秒），None 表示无限等待
    
    示例:
        >>> wait_for_file(Path("/data/result.dat"), interval=10, max_wait=300)
    """
    waited = 0
    while not file_path.exists():
        if max_wait and waited >= max_wait:
            raise TimeoutError(f"{file_path} not found after {max_wait}s")
        logging.info("Waiting for %s ... (%ds, totally %ds)", file_path.name, interval, waited)
        time.sleep(interval)
        waited += interval


import time

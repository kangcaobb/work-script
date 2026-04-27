---
name: "script-generator"
description: "Generates Python scripts using parent_pkg functions. Invoke when user asks to create new script, automate task, or write code for SCFT calculations."
---

# Script Generator

This skill helps generate Python scripts that follow the project's coding conventions and reuse existing functions from parent_pkg.

## Workflow

### Step 1: Analyze Requirements
- Understand what the user wants to accomplish
- Identify the type of task: file operations, GPU management, SCFT calculations, etc.

### Step 2: Check Available Functions
Before writing any code, check `parent_pkg/function_index.json` to find relevant functions:

```json
{
  "quick_reference": {
    "文件复制": ["copy_files", "copy_list_files", "file_copy", "rename_copy"],
    "GPU管理": ["get_best_available_gpu"],
    "命令执行": ["command_run", "command_popen"],
    "SCFT计算": ["get_free_energy", "modify_optimization_file_unified", ...]
  }
}
```

### Step 3: Generate Script Structure
Use the following template:

```python
import sys
from pathlib import Path
import time
import logging

package_path = "/home/kcao/桌面/python_code/my_work/"
if package_path not in sys.path:
    sys.path.append(package_path)

from parent_pkg import (
    setup_logger,
    # ... import needed functions
)

setup_logger()

def main():
    # Main logic here
    pass

if __name__ == "__main__":
    main()
```

### Step 4: Apply Coding Standards
- Use `pathlib.Path` for all file paths
- Use `logging` module for output (not print)
- Log file should be named `script_name.log`
- For GPU tasks, use `get_best_available_gpu([0, 1, 2, 3])`

### Step 5: Add Error Handling
Wrap main operations in try-except blocks with proper logging.

## Common Patterns

### File Batch Processing
```python
from parent_pkg import setup_logger, copy_list_files, file_copy

def process_directory(source_dir, target_dir):
    for item in Path(source_dir).iterdir():
        if item.is_file() and item.suffix == '.dat':
            file_copy(item, target_dir)
```

### GPU Task
```python
from parent_pkg import get_best_available_gpu, command_run

gpu_id = get_best_available_gpu([0, 1, 2, 3])
command_run(f"CUDA_VISIBLE_DEVICES={gpu_id} ./compute", work_path)
```

### SCFT Calculation
```python
from parent_pkg import get_free_energy, modify_optimization_file_unified

energy = get_free_energy(result_file)
modify_optimization_file_unified(opt_file, start, end, mode='size')
```

## Important Rules

1. **Always check function_index.json first** - don't reinvent the wheel
2. **Import from parent_pkg** - use `from parent_pkg import ...`
3. **Use pathlib.Path** - not string paths or os.path
4. **Log everything** - use logging module, not print
5. **Handle errors gracefully** - use try-except with logging.error()

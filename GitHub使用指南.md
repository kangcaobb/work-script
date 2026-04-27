# GitHub 使用指南

## 仓库信息

- **仓库地址**: https://github.com/kangcaobb/work-script
- **本地路径**: /home/kcao/桌面/python_code/my_work
- **主要分支**: main

---

## 一、日常使用流程

### 1. 修改代码后上传

```bash
# 进入项目目录
cd /home/kcao/桌面/python_code/my_work

# 查看修改了哪些文件
git status

# 添加所有修改的文件
git add .

# 提交修改（写清楚做了什么）
git commit -m "描述你的修改内容"

# 推送到GitHub
git push
```

### 2. 只添加特定文件

```bash
# 只添加某个文件
git add parent_pkg/new_function.py

# 只添加某个目录
git add projects/Miktoarm_Starlike_A2B2C/

# 然后提交和推送
git commit -m "添加新函数"
git push
```

### 3. 查看提交历史

```bash
# 查看最近5次提交
git log --oneline -5

# 查看详细历史
git log

# 查看某个文件的修改历史
git log --oneline parent_pkg/scft_utils.py
```

---

## 二、版本回滚

### 1. 查看历史版本

```bash
# 查看提交历史，找到要回滚的版本号
git log --oneline
# 输出示例：
# a1b2c3d (HEAD -> main) 添加新函数
# e4f5g6h 修复bug
# i7j8k9l Initial commit
```

### 2. 回滚到指定版本

```bash
# 方式1: 保留修改，只是撤销commit（推荐）
git reset --soft <版本号>

# 方式2: 撤销commit和add，但保留文件修改
git reset --mixed <版本号>

# 方式3: 完全回滚，丢弃所有修改（危险！）
git reset --hard <版本号>
```

### 3. 撤销某次提交（不删除历史）

```bash
# 创建一个新提交来撤销指定提交的修改
git revert <版本号>
```

### 4. 回滚后强制推送到远程

```bash
# 如果已经push过，需要强制推送
git push -f
```

---

## 三、分支管理

### 1. 创建新分支

```bash
# 创建并切换到新分支
git checkout -b feature/new-feature

# 在新分支上工作...
git add .
git commit -m "开发新功能"

# 推送新分支到GitHub
git push -u origin feature/new-feature
```

### 2. 切换分支

```bash
# 查看所有分支
git branch -a

# 切换到main分支
git checkout main

# 切换到其他分支
git checkout feature/new-feature
```

### 3. 合并分支

```bash
# 切换到目标分支
git checkout main

# 合并其他分支
git merge feature/new-feature

# 推送合并结果
git push
```

### 4. 删除分支

```bash
# 删除本地分支
git branch -d feature/new-feature

# 删除远程分支
git push origin --delete feature/new-feature
```

---

## 四、常用命令速查

| 命令 | 说明 |
|------|------|
| `git status` | 查看当前状态 |
| `git add .` | 添加所有修改 |
| `git commit -m "msg"` | 提交修改 |
| `git push` | 推送到远程 |
| `git pull` | 拉取远程更新 |
| `git log --oneline` | 查看简洁历史 |
| `git diff` | 查看未暂存的修改 |
| `git diff --staged` | 查看已暂存的修改 |
| `git stash` | 暂存当前修改 |
| `git stash pop` | 恢复暂存的修改 |
| `git rm <file>` | 删除文件并暂存 |

---

## 五、常见问题解决

### 1. 推送被拒绝

```bash
# 原因：远程有新提交
# 解决：先拉取再推送
git pull --rebase
git push
```

### 2. 合并冲突

```bash
# 查看冲突文件
git status

# 手动编辑冲突文件，解决冲突标记：
# <<<<<<< HEAD
# 你的修改
# =======
# 别人的修改
# >>>>>>> branch-name

# 解决后添加并提交
git add .
git commit -m "解决冲突"
```

### 3. 撤销未提交的修改

```bash
# 撤销某个文件的修改
git checkout -- <file>

# 撤销所有修改
git checkout -- .
```

### 4. 撤销已暂存但未提交的修改

```bash
# 取消暂存
git reset HEAD <file>

# 然后撤销修改
git checkout -- <file>
```

### 5. 找回删除的文件

```bash
# 查看历史找到文件存在的版本
git log --all --full-history -- <file_path>

# 从指定版本恢复文件
git checkout <版本号> -- <file_path>
```

---

## 六、Token 管理

### 当前Token信息

Token已保存在远程仓库URL中，推送时无需重复输入。

### Token过期后更新

```bash
# 生成新Token后，更新远程URL
git remote set-url origin https://<新TOKEN>@github.com/kangcaobb/work-script.git
```

### 生成新Token

1. 访问 https://github.com/settings/tokens/new
2. 勾选 `repo` 权限
3. 点击 Generate token
4. 复制新Token

---

## 七、最佳实践

### 1. 提交信息规范

```bash
# 好的提交信息
git commit -m "添加GPU自动选择函数"
git commit -m "修复文件复制时的路径错误"
git commit -m "优化自由能计算性能"

# 不好的提交信息
git commit -m "update"
git commit -m "fix"
git commit -m "修改"
```

### 2. 提交频率

- 完成一个小功能就提交一次
- 不要积累太多修改再提交
- 每次提交保持原子性（一个提交只做一件事）

### 3. .gitignore 使用

已配置的忽略规则：
- `__pycache__/` - Python缓存
- `*.log` - 日志文件
- `_archive/` - 归档目录
- `.venv/` - 虚拟环境

如需添加新的忽略规则，编辑 `.gitignore` 文件。

### 4. 重要修改前先备份

```bash
# 创建备份分支
git branch backup-<name>

# 或者创建标签
git tag -a v1.0 -m "版本1.0"
git push origin v1.0
```

---

## 八、GitHub网页操作

### 1. 查看代码

访问 https://github.com/kangcaobb/work-script

### 2. 查看提交历史

点击 "commits" 链接

### 3. 下载特定版本

1. 点击 "Releases"
2. 或点击 "Code" → "Download ZIP"

### 4. 在线编辑

1. 进入文件
2. 点击铅笔图标
3. 编辑并提交

---

## 九、快速参考卡片

```
┌─────────────────────────────────────────────────────┐
│                   Git 快速参考                       │
├─────────────────────────────────────────────────────┤
│  日常流程:                                           │
│    git status → git add . → git commit -m "" → git push │
│                                                     │
│  查看历史: git log --oneline -10                     │
│  回滚版本: git reset --soft <版本号>                 │
│  撤销修改: git checkout -- <file>                    │
│  暂存修改: git stash → git stash pop                 │
│  强制推送: git push -f (谨慎使用)                     │
└─────────────────────────────────────────────────────┘
```

---

*最后更新: 2026-04-27*

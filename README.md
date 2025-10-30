# IT岗位求职记录系统

这是一个使用Flask开发的IT岗位求职记录管理系统，支持添加、编辑、删除岗位信息以及按公司、职位和状态进行筛选功能。

## 项目结构
```
.
├── app.py              # Flask应用主程序
├── jobs.db             # SQLite数据库文件（当前未使用）
├── create_database.sql # 数据库创建SQL脚本
├── requirements.txt    # 项目依赖
├── .gitignore          # Git忽略文件配置
└── templates/          # HTML模板文件
    ├── index.html      # 首页模板
    └── edit.html       # 编辑页面模板
```

## 安装和运行

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 配置MySQL数据库
当前系统使用MySQL数据库，请确保：
- 已安装MySQL服务
- 创建名为`it_jobs`的数据库
- 数据库用户`root`具有正确的密码（当前配置为`132132132m`）

可以使用以下SQL语句创建数据库：
```sql
CREATE DATABASE it_jobs DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

系统启动时会自动创建所需的数据表结构。

### 3. 运行应用
```bash
python app.py
```

应用将在 http://127.0.0.1:5000/ 上运行

## Git操作指南

### 创建GitHub仓库的步骤

1. **登录GitHub账号**
   - 访问 [GitHub官网](https://github.com/)
   - 登录您的GitHub账号

2. **创建新仓库**
   - 点击右上角的 "+" 图标
   - 选择 "New repository"

3. **配置仓库信息**
   - **Repository name**: 输入仓库名称，例如 "it-job-tracker"
   - **Description** (可选): 输入项目描述，例如 "Flask开发的IT岗位求职记录管理系统"
   - **Public/Private**: 选择仓库可见性
   - **Initialize this repository with**: 暂时不要勾选任何选项
   - 点击 "Create repository"

4. **复制仓库URL**
   - 创建成功后，复制显示的仓库URL，例如:
   ```
   https://github.com/wen89757/it-job-tracker.git
   ```

### 初始化本地仓库并推送代码

1. **确保已安装Git**
   - Windows: 下载并安装 [Git for Windows](https://git-scm.com/download/win)
   - macOS: 使用Homebrew安装 `brew install git`
   - Linux: `sudo apt-get install git` 或 `sudo yum install git`

2. **配置Git用户信息**
   ```bash
git config --global user.name "wen89757"
git config --global user.email "your.email@example.com"
   ```

3. **初始化本地仓库**
   ```bash
# 方法1：使用引号包围路径（推荐在Windows PowerShell中使用）
cd "d:\作业——软件构造\作业七"

# 方法2：先切换驱动器，再切换目录
d:
cd "作业——软件构造\作业七"

git init
git add .
git commit -m "Initial commit: IT岗位求职记录系统"
   ```

4. **添加远程仓库**
   ```bash
git remote add origin https://github.com/yourusername/it-job-tracker.git
   ```

5. **推送到GitHub**
   ```bash
git push -u origin master
   ```
   或者使用main分支
   ```bash
git push -u origin main
   ```

### 克隆和拉取代码

1. **克隆仓库**
   ```bash
git clone https://github.com/yourusername/it-job-tracker.git
dcd it-job-tracker
   ```

2. **拉取最新代码**
   ```bash
git pull origin master
   ```
   或者使用main分支
   ```bash
git pull origin main
   ```

3. **创建新分支**
   ```bash
git checkout -b feature/new-feature
   ```

4. **切换分支**
   ```bash
git checkout master
   ```

5. **查看分支**
   ```bash
git branch
   ```

## 使用Trae管理代码

Trae是一个现代化的IDE，支持Git操作。您可以：

1. **打开项目**：使用Trae的"Open Folder"功能打开项目目录
2. **查看Git状态**：在文件浏览器中可以看到文件的Git状态（未跟踪、修改等）
3. **提交更改**：右键点击文件或目录，选择"Stage"和"Commit"
4. **推送拉取**：在Git面板中使用推送和拉取按钮进行远程操作
5. **分支管理**：在Git面板中可以创建、切换和管理分支

## 功能说明

1. **岗位列表**：显示所有岗位信息，支持分页查看
2. **搜索筛选**：按公司名称、职位名称和状态筛选岗位
3. **添加岗位**：录入新的岗位信息
4. **编辑岗位**：修改已有岗位信息
5. **删除岗位**：移除不需要的岗位记录
6. **状态管理**：跟踪岗位申请状态（未投递、已投递、面试中、已录用、已拒绝）
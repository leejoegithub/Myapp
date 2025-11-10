# 学生管理系统

一个基于 Python 和 PySide6 的现代化学生信息管理系统，提供完整的 CRUD（创建、读取、更新、删除）功能。

## 功能特性

### 核心功能
- ✅ **学生信息管理**：完整的增删改查操作
- ✅ **数据持久化**：使用 SQLite 数据库存储数据
- ✅ **实时搜索**：支持按姓名、年级、邮箱、电话等字段搜索
- ✅ **表格排序**：点击表头即可对数据进行排序
- ✅ **数据验证**：自动验证邮箱格式、电话号码等

### 界面特性
- 🎨 **多主题支持**：支持白色、黑色和系统主题切换
- 🎯 **高对比度输入框**：输入内容始终清晰可见，适配系统主题
- 📱 **现代化 UI**：美观的用户界面设计
- 🔍 **实时状态栏**：显示当前选中行列信息和系统时间

### 用户体验
- ⌨️ **快捷键支持**：
  - `Ctrl+N`：创建学生
  - `Ctrl+U`：更新学生
  - `Ctrl+D`：删除学生
  - `F1`：显示帮助
- 📋 **双击加载**：双击表格行自动加载学生信息到表单
- 💾 **自动保存**：数据自动保存到本地数据库

## 系统要求

- Python 3.8 或更高版本
- PySide6 6.5.0 或更高版本
- SQLite3（Python 内置）

## 安装步骤

### 1. 克隆或下载项目

```bash
git clone <repository-url>
cd AiTest03
```

### 2. 创建虚拟环境（推荐）

```bash
python -m venv .venv
```

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux/Mac:**
```bash
source .venv/bin/activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

### 运行程序

```bash
python main.py
```

### 基本操作

1. **创建学生**
   - 在左侧表单填写学生信息（姓名必填）
   - 点击"创建学生"按钮或使用快捷键 `Ctrl+N`

2. **更新学生**
   - 在右侧表格中双击或单击选中学生记录
   - 学生信息会自动加载到左侧表单
   - 修改信息后点击"更新学生"按钮或使用快捷键 `Ctrl+U`

3. **删除学生**
   - 在右侧表格中选中要删除的学生记录
   - 点击"删除选中"按钮或使用快捷键 `Ctrl+D`
   - 确认删除操作

4. **搜索学生**
   - 在搜索框中输入关键词
   - 系统会自动搜索姓名、年级、邮箱、电话字段

5. **切换主题**
   - 点击菜单栏"主题"菜单
   - 选择"系统主题"、"白色主题"或"黑色主题"

## 项目结构

```
AiTest03/
├── main.py              # 程序入口
├── gui.py                # GUI 界面模块
├── database.py           # 数据库操作模块
├── requirements.txt      # 项目依赖
├── students.db           # SQLite 数据库文件（自动创建）
├── README.md             # 项目说明文档
├── LICENSE               # 许可证文件
└── .gitignore           # Git 忽略文件
```

## 数据库结构

学生表（student）包含以下字段：

- `id`：主键，自动递增
- `name`：姓名（必填）
- `age`：年龄
- `grade`：年级
- `email`：邮箱
- `phone`：电话
- `address`：地址
- `created_at`：创建时间（自动记录）

## 技术栈

- **GUI 框架**：PySide6 (Qt6)
- **数据库**：SQLite3
- **编程语言**：Python 3.8+

## 开发说明

### 代码结构

- `main.py`：应用程序入口，初始化 QApplication 和主窗口
- `gui.py`：包含 `StudentManagementGUI` 类，实现所有 UI 组件和业务逻辑
- `database.py`：包含 `StudentDB` 类，封装所有数据库操作

### 主题系统

项目支持三种主题模式：

1. **系统主题**：使用 Qt 系统调色板，自动适配系统浅色/深色模式
2. **白色主题**：固定的浅色主题
3. **黑色主题**：固定的深色主题

主题切换通过菜单栏"主题"菜单实现，样式定义在 `gui.py` 的 `get_system_theme()`、`get_light_theme()` 和 `get_dark_theme()` 方法中。

## 打包为可执行文件

项目已配置 PyInstaller，可以使用以下命令打包：

```bash
pyinstaller StudentManager.spec
```

打包后的可执行文件位于 `dist/` 目录。

## 常见问题

### Q: 数据库文件在哪里？

A: 数据库文件 `students.db` 位于项目根目录，程序首次运行时会自动创建。

### Q: 如何备份数据？

A: 直接复制 `students.db` 文件即可备份所有数据。

### Q: 支持导入/导出数据吗？

A: 当前版本不支持，但可以通过直接操作 SQLite 数据库文件实现。

## 贡献

欢迎提交 Issue 和 Pull Request！

## 许可证

本项目采用 MIT 许可证，详见 [LICENSE](LICENSE) 文件。

## 更新日志

### v1.0.0
- ✅ 初始版本发布
- ✅ 完整的 CRUD 功能
- ✅ 多主题支持
- ✅ 搜索和排序功能
- ✅ 数据验证

## 作者

Student Management Team

## 致谢

- PySide6 开发团队
- SQLite 开发团队
- 所有贡献者和用户


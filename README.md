# NTPyBrowser 浏览器项目

![License](https://img.shields.io/badge/License-PolyForm%20Noncommercial%201.0.0-green)
![Version](https://img.shields.io/badge/Version-2.5-blue)
![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Framework](https://img.shields.io/badge/Framework-PySide6%20(Qt%206)-brightgreen)

## 项目简介

**NTPyBrowser** 是 [PyBrowser](https://github.com/helloworldpxy/pybrowser) 的新架构版本（New Technology），基于 **PySide6 (Qt 6)** 构建，采用全新 UI 设计和模块化架构。

> ⚠️ **重要声明**
> 本项目采用 [PolyForm Noncommercial License 1.0.0](LICENSE) 许可证，**禁止商业用途**。
> **禁止将本项目用于任何比赛、竞赛或学术评估目的。**
> 如需将本项目用于比赛用途，请联系作者获取授权：[hklpl@icloud.com](mailto:hklpl@icloud.com)

> 📌 **关于本项目**
> NTPyBrowser 目前主要进行 **UI 和功能上的更新**，稳定性方面可能不如 PyBrowser。
> 追求稳定性的用户请选择 [PyBrowser](https://github.com/helloworldpxy/pybrowser)。
> **预计在 v3.0 版本与 PyBrowser 项目合并**，届时 NT 版本的改进将并入 PyBrowser 主线，NTPyBrowser 项目将停止更新。

## 与 PyBrowser 的关系

| 项目 | 框架 | 定位 | 状态 |
|------|------|------|------|
| [PyBrowser](https://github.com/helloworldpxy/pybrowser) | PyQt5 | 稳定版本，仅做稳定性维护 | v2.5，长期维护 |
| **NTPyBrowser** | PySide6 (Qt 6) | 新架构，UI 和功能先行 | v2.5，活跃开发 |

## 新架构特性

相比 PyBrowser v2.5，NTPyBrowser 带来以下改进：

- **PySide6 (Qt 6) 架构**
  从 PyQt5 升级到 PySide6，基于 Qt 6 框架，获得更好的性能和更宽松的 LGPL 许可证。

- **全新 UI 设计**
  深邃蓝调暗色主题，圆角设计，更现代的视觉风格。

- **侧边栏搜索**
  支持在书签和历史记录中进行实时搜索过滤。

- **书签管理搜索**
  书签管理对话框支持搜索功能，快速定位目标书签。

- **优化的标签页样式**
  圆角胶囊形标签页，更清晰的选中/未选中状态区分。

- **改进的地址栏**
  圆角药丸形地址栏，更明显的聚焦反馈。

- **Emoji 图标**
  侧边栏标签页使用 Emoji 图标（📌 书签、🕐 历史），更直观。

- **独立配置目录**
  使用 `~/.ntpybrowser/` 独立存储配置，与 PyBrowser 互不干扰。

## 功能特性

继承 PyBrowser v2.5 的全部功能：

- **模块化架构** — 代码结构清晰，易于维护和扩展
- **多标签页管理** — 支持关闭、拖拽、快捷键操作
- **导航控制** — 前进、后退、停止加载和刷新
- **智能地址栏** — 自动补全 `https://` 前缀
- **动态标签页标题** — 标签页标题随网页标题自动更新
- **书签管理** — 添加、删除和管理书签，数据持久化
- **浏览历史记录** — 自动记录浏览历史
- **数据持久化** — 所有数据自动保存到本地文件
- **明暗主题切换** — Ctrl+Shift+T 切换主题
- **安全状态显示** — 实时显示 HTTPS/HTTP 安全状态

## 快捷键

| 快捷键 | 功能 |
|--------|------|
| `Ctrl+T` | 新建标签页 |
| `Ctrl+W` | 关闭当前标签页 |
| `Ctrl+L` | 聚焦地址栏 |
| `F5` | 刷新页面 |
| `Ctrl+D` | 添加书签 |
| `Ctrl+Shift+T` | 切换明暗主题 |

## 项目结构

```
NTPyBrowser/
├── main.py              # 主入口文件
├── core/                # 核心模块
│   ├── __init__.py
│   ├── web_view.py      # 自定义 WebView 组件
│   └── tab_manager.py   # 标签页管理器
├── ui/                  # 用户界面模块
│   ├── __init__.py
│   ├── toolbar.py       # 导航工具栏
│   ├── sidebar.py       # 侧边栏组件（含搜索）
│   ├── dialogs.py       # 对话框组件（含搜索）
│   └── styles.py        # 主题管理与样式表
├── utils/               # 工具模块
│   ├── __init__.py
│   ├── history.py       # 历史记录管理
│   ├── bookmarks.py     # 书签管理
│   └── settings.py      # 设置管理
├── LICENSE              # 许可证文件
├── README.md            # 项目说明文档
├── UPDATE.md            # 更新日志
└── environment.yml      # Conda 环境配置文件
```

## 安装指南

### 方式一：使用 Conda（推荐）

1. 克隆仓库：
   ```bash
   git clone https://github.com/helloworldpxy/pybrowser.git
   cd NTPyBrowser
   ```

2. 创建并激活 Conda 环境：
   ```bash
   conda env create -f environment.yml
   conda activate ntpyb
   ```

3. 运行浏览器：
   ```bash
   python main.py
   ```

### 方式二：使用 pip

1. 安装依赖：
   ```bash
   pip install PySide6>=6.5.0
   ```

2. 运行：
   ```bash
   python main.py
   ```

### 依赖环境

- Python 3.9 或更高版本
- PySide6>=6.5.0（WebEngine 已内置）

## 配置文件位置

NTPyBrowser 的配置文件保存在用户主目录下的 `.ntpybrowser` 文件夹中：

- **Windows**: `C:\Users\<用户名>\.ntpybrowser\`
- **macOS**: `/Users/<用户名>/.ntpybrowser/`
- **Linux**: `/home/<用户名>/.ntpybrowser/`

## 开发者

- **开发者**: [helloworldpxy](https://github.com/helloworldpxy)
- **GitHub**: https://github.com/helloworldpxy/pybrowser
- **版本**: 2.5
- **构建日期**: 2026-06-17

## 许可证

本项目采用 [PolyForm Noncommercial License 1.0.0](LICENSE) 许可证。

- ✅ 允许：个人学习、研究、非商业用途
- ❌ 禁止：商业用途、比赛用途（未经授权）
- 📧 比赛用途授权请联系：[hklpl@icloud.com](mailto:hklpl@icloud.com)

## 联系方式

- **邮箱**: [hklpl@icloud.com](mailto:hklpl@icloud.com)
- **GitHub Issues**: https://github.com/helloworldpxy/pybrowser/issues

---

© 2026 helloworldpxy. All rights reserved.

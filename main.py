# main.py
# NTPyBrowser v2.5 - 主入口文件 (PySide6 · 全新架构)
# 开发者: helloworldpxy
# GitHub: https://github.com/helloworldpxy/pybrowser
# 许可证: PolyForm Noncommercial License 1.0.0

import sys
import time

from PySide6.QtCore import Qt, QTimer, QUrl
from PySide6.QtGui import QColor, QFont, QPainter, QPixmap, QIcon, QKeySequence, QShortcut
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QSplashScreen, QMessageBox, QStatusBar, QProgressBar, QLabel,
    QStyle, QTabWidget
)

from core import TabManager
from ui import NavigationToolbar, SidebarDock, SettingsDialog, BookmarkManagerDialog, ThemeManager
from utils import HistoryManager, BookmarkManager, SettingsManager


class BrowserWindow(QMainWindow):
    """NTPyBrowser 主窗口"""

    VERSION = "2.5"
    BUILD_DATE = "2026-06-17"

    def __init__(self):
        super().__init__()

        # 初始化管理器
        self.settings_manager = SettingsManager()
        self.history_manager = HistoryManager(self.settings_manager.get_max_history())
        self.bookmark_manager = BookmarkManager()

        # 初始化主题管理器
        self._theme_manager = ThemeManager.instance()
        saved_theme = self.settings_manager.get_theme()
        self._theme_manager.set_theme(saved_theme)

        # 设置窗口属性
        self.setWindowTitle(f"NTPyBrowser v{self.VERSION}")
        self.setWindowIcon(QIcon.fromTheme("web-browser") if QIcon.hasThemeIcon("web-browser") else QIcon())
        self.setGeometry(100, 100, 1400, 800)

        # 设置 UI
        self._setup_ui()
        self._setup_connections()
        self._setup_shortcuts()

        # 创建第一个标签页
        homepage = self.settings_manager.get_homepage()
        self.tab_manager.add_tab(QUrl(homepage), "主页")

        # 恢复侧边栏状态
        sidebar_visible = self.settings_manager.is_sidebar_visible()
        self.sidebar.setVisible(sidebar_visible)
        self.toolbar.sidebar_btn.setChecked(sidebar_visible)

        # 应用主题
        self._apply_theme()

    def _setup_ui(self):
        """设置用户界面"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 工具栏
        self.toolbar = NavigationToolbar()
        main_layout.addWidget(self.toolbar)

        # 标签页
        self.tab_widget = QTabWidget()
        self.tab_widget.setTabsClosable(True)
        self.tab_widget.setMovable(True)
        main_layout.addWidget(self.tab_widget)

        # 标签页管理器
        self.tab_manager = TabManager(self.tab_widget)

        # 侧边栏
        self.sidebar = SidebarDock(self)
        self.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, self.sidebar)

        # 状态栏
        self._setup_statusbar()

    def _setup_statusbar(self):
        """设置状态栏"""
        tm = self._theme_manager
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)

        # 进度条（细线条，放在状态栏上方）
        self.progress_bar = QProgressBar()
        self.progress_bar.setMaximumWidth(200)
        self.progress_bar.setMaximumHeight(4)
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setStyleSheet(tm.progress_bar())
        self.progress_bar.hide()

        # 安全状态
        self.security_label = QLabel("🔒 安全")
        self.security_label.setStyleSheet(
            f"color: {tm.theme.SECURITY_SAFE}; padding: 0 10px; font-size: 12px;"
        )

        # 版本标签
        version_label = QLabel(f"v{self.VERSION}")
        version_label.setStyleSheet(
            f"color: {tm.theme.TEXT_DIM}; padding: 0 10px; font-size: 11px;"
        )

        self.status_bar.addPermanentWidget(version_label)
        self.status_bar.addPermanentWidget(self.security_label)
        self.status_bar.addPermanentWidget(self.progress_bar)

    def _setup_connections(self):
        """设置信号连接"""
        # 工具栏信号
        self.toolbar.back_requested.connect(self._on_back)
        self.toolbar.forward_requested.connect(self._on_forward)
        self.toolbar.reload_requested.connect(self._on_reload)
        self.toolbar.stop_requested.connect(self._on_stop)
        self.toolbar.home_requested.connect(self._on_home)
        self.toolbar.navigate_requested.connect(self._on_navigate)
        self.toolbar.bookmark_requested.connect(self._on_add_bookmark)
        self.toolbar.new_tab_requested.connect(self._on_new_tab)
        self.toolbar.sidebar_toggle_requested.connect(self._on_toggle_sidebar)
        self.toolbar.settings_requested.connect(self._on_show_settings)
        self.toolbar.theme_toggle_requested.connect(self._on_theme_toggle)

        # 标签页信号
        self.tab_manager.current_changed.connect(self._on_current_tab_changed)
        self.tab_manager.title_updated.connect(self._on_title_updated)
        self.tab_manager.url_updated.connect(self._on_url_updated)
        self.tab_manager.load_progress_updated.connect(self._on_load_progress)

        # 侧边栏信号
        self.sidebar.sidebar.bookmark_selected.connect(self._on_open_bookmark)
        self.sidebar.sidebar.history_selected.connect(self._on_open_history)
        self.sidebar.sidebar.clear_history_requested.connect(self._on_clear_history)
        self.sidebar.sidebar.manage_bookmarks_requested.connect(self._on_manage_bookmarks)

    def _setup_shortcuts(self):
        """设置快捷键"""
        QShortcut(QKeySequence("Ctrl+T"), self, self._on_new_tab)
        QShortcut(QKeySequence("Ctrl+W"), self, self._on_close_current_tab)
        QShortcut(QKeySequence("Ctrl+L"), self, lambda: self.toolbar.url_bar.setFocus())
        QShortcut(QKeySequence("F5"), self, self._on_reload)
        QShortcut(QKeySequence("Ctrl+D"), self, self._on_add_bookmark)
        QShortcut(QKeySequence("Ctrl+Shift+T"), self, self._on_theme_toggle)

    # ──────────── 事件处理 ────────────

    def _on_back(self):
        view = self.tab_manager.current_view()
        if view:
            view.back()

    def _on_forward(self):
        view = self.tab_manager.current_view()
        if view:
            view.forward()

    def _on_reload(self):
        view = self.tab_manager.current_view()
        if view:
            view.reload()

    def _on_stop(self):
        view = self.tab_manager.current_view()
        if view:
            view.stop()

    def _on_home(self):
        view = self.tab_manager.current_view()
        if view:
            view.navigate_to(self.settings_manager.get_homepage())

    def _on_navigate(self, url: str):
        view = self.tab_manager.current_view()
        if view:
            view.navigate_to(url)
            self.history_manager.add(url, view.get_title())
            self.sidebar.sidebar.update_history(self.history_manager.get_all())

    def _on_new_tab(self):
        self.tab_manager.add_tab(QUrl(self.settings_manager.get_homepage()), "新标签页")

    def _on_close_current_tab(self):
        self.tab_manager.close_tab(self.tab_manager.current_index())

    def _on_add_bookmark(self):
        view = self.tab_manager.current_view()
        if view:
            if self.bookmark_manager.add(view.get_url(), view.get_title()):
                QMessageBox.information(self, "成功", "书签已添加！")
                self.sidebar.sidebar.update_bookmarks(self.bookmark_manager.get_all())
            else:
                QMessageBox.information(self, "提示", "该书签已存在！")

    def _on_toggle_sidebar(self, visible: bool):
        self.sidebar.setVisible(visible)
        self.settings_manager.set_sidebar_visible(visible)

    def _on_theme_toggle(self):
        self._theme_manager.toggle_theme()
        self._apply_theme()
        self.settings_manager.set_theme(self._theme_manager.theme_name)

    def _apply_theme(self):
        """应用当前主题到所有组件"""
        tm = self._theme_manager
        self.setStyleSheet(tm.main_window() + tm.tab_widget())
        self.tab_widget.setStyleSheet(tm.tab_widget())
        self.toolbar.apply_theme()
        self.sidebar.apply_theme()
        self.status_bar.setStyleSheet(tm.statusbar())
        self.progress_bar.setStyleSheet(tm.progress_bar())
        safe_color = tm.theme.SECURITY_SAFE
        self.security_label.setStyleSheet(f"color: {safe_color}; padding: 0 10px; font-size: 12px;")

    def _on_show_settings(self):
        current_settings = {
            'homepage': self.settings_manager.get_homepage(),
            'max_history': self.settings_manager.get_max_history()
        }
        dialog = SettingsDialog(self.VERSION, self.BUILD_DATE, current_settings, self)
        dialog.settings_saved.connect(self._on_settings_saved)
        dialog.exec()

    def _on_settings_saved(self, settings: dict):
        self.settings_manager.update(settings)
        self.history_manager.set_max_items(settings.get('max_history', 50))

    def _on_current_tab_changed(self, index: int):
        view = self.tab_manager.current_view()
        if view:
            self.toolbar.update_url(view.get_url())
            self._update_security_status(view.get_url())

    def _on_title_updated(self, index: int, title: str):
        view = self.tab_manager.current_view()
        if view and index == self.tab_manager.current_index():
            url = view.get_url()
            if url and not url.startswith('about:'):
                self.history_manager.add(url, title)
                self.sidebar.sidebar.update_history(self.history_manager.get_all())

    def _on_url_updated(self, index: int, url: QUrl):
        if index == self.tab_manager.current_index():
            self.toolbar.update_url(url.toString())
            self._update_security_status(url.toString())

    def _on_load_progress(self, index: int, progress: int):
        if index == self.tab_manager.current_index():
            if progress < 100:
                self.progress_bar.setValue(progress)
                self.progress_bar.show()
                self.toolbar.set_loading_state(True)
            else:
                self.progress_bar.hide()
                self.toolbar.set_loading_state(False)

    def _on_open_bookmark(self, url: str):
        view = self.tab_manager.current_view()
        if view:
            view.navigate_to(url)

    def _on_open_history(self, url: str):
        view = self.tab_manager.current_view()
        if view:
            view.navigate_to(url)

    def _on_clear_history(self):
        reply = QMessageBox.question(
            self, '确认', '确定要清除所有历史记录吗？',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.history_manager.clear()
            self.sidebar.sidebar.update_history([])

    def _on_manage_bookmarks(self):
        bookmarks = self.bookmark_manager.get_all()
        dialog = BookmarkManagerDialog(bookmarks, self)
        dialog.bookmarks_updated.connect(self._on_bookmarks_updated)
        dialog.exec()

    def _on_bookmarks_updated(self, bookmarks: list):
        self.bookmark_manager.update(bookmarks)
        self.sidebar.sidebar.update_bookmarks(bookmarks)

    def _update_security_status(self, url: str):
        tm = self._theme_manager
        if url.startswith('https://'):
            self.security_label.setText("🔒 安全")
            self.security_label.setStyleSheet(
                f"color: {tm.theme.SECURITY_SAFE}; padding: 0 10px; font-size: 12px;"
            )
        elif url.startswith('http://'):
            self.security_label.setText("🔓 不安全")
            self.security_label.setStyleSheet(
                f"color: {tm.theme.SECURITY_UNSAFE}; padding: 0 10px; font-size: 12px;"
            )
        else:
            self.security_label.setText("")

    def closeEvent(self, event):
        geometry = self.saveGeometry()
        self.settings_manager.set_window_geometry(geometry.toHex().data().decode())
        event.accept()


class SplashScreen(QSplashScreen):
    """启动画面"""

    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.FramelessWindowHint)
        self._create_splash()

    def _create_splash(self):
        tm = ThemeManager.instance()
        colors = tm.splash_screen()

        pixmap = QPixmap(600, 300)
        pixmap.fill(QColor(colors['background']))

        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # 标题
        painter.setPen(QColor(colors['accent']))
        painter.setFont(QFont("Segoe UI", 28, QFont.Weight.Bold))
        painter.drawText(pixmap.rect().adjusted(0, 40, 0, 0), Qt.AlignmentFlag.AlignCenter, "NTPyBrowser")

        # 副标题
        painter.setPen(QColor(colors['text']))
        painter.setFont(QFont("Segoe UI", 11))
        painter.drawText(pixmap.rect().adjusted(0, 90, 0, 0), Qt.AlignmentFlag.AlignCenter, "基于 PySide6 (Qt 6) 的全新架构")

        # 版本
        painter.setFont(QFont("Segoe UI", 10))
        painter.drawText(pixmap.rect().adjusted(0, 120, 0, 0), Qt.AlignmentFlag.AlignCenter, "版本 2.5")

        # 加载提示
        painter.setPen(QColor(colors['text']))
        painter.setFont(QFont("Segoe UI", 9))
        painter.drawText(pixmap.rect().adjusted(0, 160, 0, 0), Qt.AlignmentFlag.AlignCenter, "正在加载...")

        # 进度条背景
        progress_width = 360
        progress_height = 6
        x = (pixmap.width() - progress_width) // 2
        y = pixmap.height() - 70
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(colors['progress_bg']))
        painter.drawRoundedRect(x, y, progress_width, progress_height, 3, 3)

        # 进度条前景
        painter.setBrush(QColor(colors['accent']))
        painter.drawRoundedRect(x, y, progress_width // 2, progress_height, 3, 3)

        painter.end()
        self.setPixmap(pixmap)

    def show_message(self, message: str):
        tm = ThemeManager.instance()
        self.showMessage(
            message,
            Qt.AlignmentFlag.AlignBottom | Qt.AlignmentFlag.AlignHCenter,
            QColor(tm.theme.TEXT_PRIMARY)
        )


def main():
    """主函数"""
    app = QApplication(sys.argv)
    app.setApplicationName("NTPyBrowser")
    app.setApplicationVersion("2.5")
    app.setStyle("Fusion")

    # 启动画面
    splash = SplashScreen()
    splash.show()

    for i in range(1, 6):
        splash.show_message(f"正在初始化... ({i}/5)")
        app.processEvents()
        time.sleep(0.08)

    # 主窗口
    window = BrowserWindow()

    time.sleep(0.2)
    splash.finish(window)
    window.show()

    QTimer.singleShot(1000, lambda: QMessageBox.information(
        window, "欢迎",
        f"欢迎使用 NTPyBrowser v{window.VERSION}！\n\n"
        f"全新特性：\n"
        f"• 基于 PySide6 (Qt 6) 构建\n"
        f"• 全新 UI 设计，深邃蓝调暗色主题\n"
        f"• 侧边栏搜索功能\n"
        f"• 书签管理搜索\n"
        f"• 模块化架构设计\n"
        f"• 多标签页浏览\n"
        f"• 快捷键支持 (Ctrl+T/W/L/D/F5)\n\n"
        f"构建日期：{window.BUILD_DATE}\n"
        f"开发者：helloworldpxy"
    ))

    sys.exit(app.exec())


if __name__ == "__main__":
    main()

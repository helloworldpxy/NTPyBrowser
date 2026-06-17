# ui/toolbar.py
# NTPyBrowser v2.5 - 导航工具栏 (PySide6 · 全新 UI)

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QToolButton, QLineEdit, QStyle, QWidget, QHBoxLayout
)

from .styles import ThemeManager


class NavigationToolbar(QWidget):
    """导航工具栏"""

    back_requested = Signal()
    forward_requested = Signal()
    reload_requested = Signal()
    stop_requested = Signal()
    home_requested = Signal()
    navigate_requested = Signal(str)
    bookmark_requested = Signal()
    new_tab_requested = Signal()
    sidebar_toggle_requested = Signal(bool)
    settings_requested = Signal()
    theme_toggle_requested = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self._theme_manager = ThemeManager.instance()
        self._setup_ui()

    def _setup_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(8, 6, 8, 6)
        layout.setSpacing(4)

        # 导航按钮组
        self.back_btn = self._create_button("后退", QStyle.StandardPixmap.SP_ArrowBack)
        self.back_btn.clicked.connect(self.back_requested.emit)
        layout.addWidget(self.back_btn)

        self.forward_btn = self._create_button("前进", QStyle.StandardPixmap.SP_ArrowForward)
        self.forward_btn.clicked.connect(self.forward_requested.emit)
        layout.addWidget(self.forward_btn)

        self.reload_btn = self._create_button("刷新", QStyle.StandardPixmap.SP_BrowserReload)
        self.reload_btn.clicked.connect(self.reload_requested.emit)
        layout.addWidget(self.reload_btn)

        self.stop_btn = self._create_button("停止", QStyle.StandardPixmap.SP_BrowserStop)
        self.stop_btn.clicked.connect(self.stop_requested.emit)
        self.stop_btn.setVisible(False)
        layout.addWidget(self.stop_btn)

        self.home_btn = self._create_button("主页", QStyle.StandardPixmap.SP_DirHomeIcon)
        self.home_btn.clicked.connect(self.home_requested.emit)
        layout.addWidget(self.home_btn)

        layout.addSpacing(6)

        # 地址栏
        self.url_bar = QLineEdit()
        self.url_bar.setPlaceholderText("  输入网址或搜索...")
        self.url_bar.setStyleSheet(self._theme_manager.url_bar())
        self.url_bar.returnPressed.connect(self._on_url_bar_return_pressed)
        layout.addWidget(self.url_bar, 1)

        layout.addSpacing(6)

        # 功能按钮组
        self.bookmark_btn = self._create_button("添加书签", QStyle.StandardPixmap.SP_DialogSaveButton)
        self.bookmark_btn.clicked.connect(self.bookmark_requested.emit)
        layout.addWidget(self.bookmark_btn)

        self.new_tab_btn = self._create_button("新标签页", QStyle.StandardPixmap.SP_FileDialogNewFolder)
        self.new_tab_btn.clicked.connect(self.new_tab_requested.emit)
        layout.addWidget(self.new_tab_btn)

        self.sidebar_btn = self._create_button("侧边栏", QStyle.StandardPixmap.SP_FileDialogDetailedView)
        self.sidebar_btn.setCheckable(True)
        self.sidebar_btn.setChecked(True)
        self.sidebar_btn.toggled.connect(self.sidebar_toggle_requested.emit)
        layout.addWidget(self.sidebar_btn)

        self.settings_btn = self._create_button("设置", QStyle.StandardPixmap.SP_FileDialogListView)
        self.settings_btn.clicked.connect(self.settings_requested.emit)
        layout.addWidget(self.settings_btn)

        self.theme_btn = self._create_button("切换主题", QStyle.StandardPixmap.SP_FileDialogInfoView)
        self.theme_btn.clicked.connect(self.theme_toggle_requested.emit)
        layout.addWidget(self.theme_btn)

    def _create_button(self, tooltip: str, icon_type) -> QToolButton:
        btn = QToolButton()
        btn.setIcon(self.style().standardIcon(icon_type))
        btn.setToolTip(tooltip)
        btn.setStyleSheet(self._theme_manager.toolbar())
        btn.setFixedSize(32, 32)
        return btn

    def _on_url_bar_return_pressed(self):
        url = self.url_bar.text().strip()
        if url:
            self.navigate_requested.emit(url)

    def update_url(self, url: str):
        self.url_bar.setText(url)
        self.url_bar.setCursorPosition(0)

    def set_loading_state(self, loading: bool):
        self.reload_btn.setVisible(not loading)
        self.stop_btn.setVisible(loading)

    def apply_theme(self):
        tm = self._theme_manager
        self.setStyleSheet(tm.toolbar())
        self.url_bar.setStyleSheet(tm.url_bar())
        for btn in self.findChildren(QToolButton):
            btn.setStyleSheet(tm.toolbar())

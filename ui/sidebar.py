# ui/sidebar.py
# NTPyBrowser v2.5 - 侧边栏组件 (PySide6 · 全新 UI)

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QDockWidget, QWidget, QVBoxLayout, QHBoxLayout,
    QTabWidget, QListWidget, QListWidgetItem, QPushButton,
    QLineEdit
)

from .styles import ThemeManager


class Sidebar(QWidget):
    """侧边栏，包含书签和历史记录"""

    bookmark_selected = Signal(str)
    history_selected = Signal(str)
    clear_history_requested = Signal()
    manage_bookmarks_requested = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self._theme_manager = ThemeManager.instance()
        self._setup_ui()

    def _setup_ui(self):
        tm = self._theme_manager
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # 搜索栏
        self.search_bar = QLineEdit()
        self.search_bar.setPlaceholderText("  搜索书签或历史...")
        self.search_bar.setStyleSheet(tm.url_bar())
        self.search_bar.setFixedHeight(32)
        self.search_bar.textChanged.connect(self._on_search)
        layout.addWidget(self.search_bar)

        # 标签页
        self.tabs = QTabWidget()

        self.bookmark_list = QListWidget()
        self.bookmark_list.setStyleSheet(tm.sidebar())
        self.bookmark_list.itemDoubleClicked.connect(self._on_bookmark_double_clicked)
        self.tabs.addTab(self.bookmark_list, "📌 书签")

        self.history_list = QListWidget()
        self.history_list.setStyleSheet(tm.sidebar())
        self.history_list.itemDoubleClicked.connect(self._on_history_double_clicked)
        self.tabs.addTab(self.history_list, "🕐 历史")

        layout.addWidget(self.tabs, 1)

        # 按钮
        btn_layout = QHBoxLayout()
        btn_layout.setContentsMargins(8, 8, 8, 8)
        btn_layout.setSpacing(8)

        clear_btn = QPushButton("清除历史")
        clear_btn.setStyleSheet(tm.button_danger())
        clear_btn.clicked.connect(self.clear_history_requested.emit)
        btn_layout.addWidget(clear_btn)

        manage_btn = QPushButton("管理书签")
        manage_btn.setStyleSheet(tm.button_primary())
        manage_btn.clicked.connect(self.manage_bookmarks_requested.emit)
        btn_layout.addWidget(manage_btn)

        layout.addLayout(btn_layout)

        # 保存原始数据用于搜索
        self._all_bookmarks = []
        self._all_history = []

    def _on_search(self, text: str):
        """搜索过滤"""
        keyword = text.strip().lower()
        if not keyword:
            self._refresh_bookmarks(self._all_bookmarks)
            self._refresh_history(self._all_history)
            return
        # 过滤书签
        filtered_b = [b for b in self._all_bookmarks
                      if keyword in b.get('title', '').lower() or keyword in b.get('url', '').lower()]
        self._refresh_bookmarks(filtered_b)
        # 过滤历史
        filtered_h = [h for h in self._all_history
                      if keyword in h.get('title', '').lower() or keyword in h.get('url', '').lower()]
        self._refresh_history(filtered_h)

    def _refresh_bookmarks(self, bookmarks: list):
        self.bookmark_list.clear()
        for b in bookmarks:
            self.bookmark_list.addItem(QListWidgetItem(f"{b['title']}\n{b['url']}"))

    def _refresh_history(self, history: list):
        self.history_list.clear()
        for h in history:
            self.history_list.addItem(QListWidgetItem(f"{h['title']}\n{h['url']}\n{h['timestamp']}"))

    def _on_bookmark_double_clicked(self, item: QListWidgetItem):
        lines = item.text().split('\n')
        url = lines[1] if len(lines) > 1 else lines[0]
        self.bookmark_selected.emit(url)

    def _on_history_double_clicked(self, item: QListWidgetItem):
        lines = item.text().split('\n')
        url = lines[1] if len(lines) > 1 else lines[0]
        self.history_selected.emit(url)

    def update_bookmarks(self, bookmarks: list):
        self._all_bookmarks = bookmarks
        self._refresh_bookmarks(bookmarks)

    def update_history(self, history: list):
        self._all_history = history
        self._refresh_history(history)

    def apply_theme(self):
        tm = self._theme_manager
        self.bookmark_list.setStyleSheet(tm.sidebar())
        self.history_list.setStyleSheet(tm.sidebar())
        self.search_bar.setStyleSheet(tm.url_bar())


class SidebarDock(QDockWidget):
    """侧边栏停靠窗口"""

    def __init__(self, parent=None):
        super().__init__("侧边栏", parent)
        self._theme_manager = ThemeManager.instance()
        self._setup_ui()

    def _setup_ui(self):
        self.setAllowedAreas(Qt.DockWidgetArea.LeftDockWidgetArea | Qt.DockWidgetArea.RightDockWidgetArea)
        self.setFeatures(
            QDockWidget.DockWidgetFeature.DockWidgetMovable
            | QDockWidget.DockWidgetFeature.DockWidgetFloatable
        )
        self.setMinimumWidth(280)
        self.sidebar = Sidebar()
        self.setWidget(self.sidebar)

    def apply_theme(self):
        tm = self._theme_manager
        self.setStyleSheet(tm.dock_widget())
        self.sidebar.apply_theme()

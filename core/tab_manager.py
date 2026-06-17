# core/tab_manager.py
# NTPyBrowser v2.5 - 标签页管理器 (PySide6)

from PySide6.QtCore import QUrl, Signal, QObject
from PySide6.QtWidgets import QTabWidget

from .web_view import WebView


class TabManager(QObject):
    """标签页管理器，统一管理所有标签页的创建、关闭和切换"""

    tab_created = Signal(int, WebView)
    tab_closed = Signal(int)
    current_changed = Signal(int)
    title_updated = Signal(int, str)
    url_updated = Signal(int, QUrl)
    load_progress_updated = Signal(int, int)

    def __init__(self, tab_widget: QTabWidget, parent=None):
        super().__init__(parent)
        self.tab_widget = tab_widget
        self._views: list[WebView] = []

        self.tab_widget.tabCloseRequested.connect(self._on_tab_close_requested)
        self.tab_widget.currentChanged.connect(self._on_current_changed)

    def add_tab(self, url: QUrl = None, title: str = "新标签页") -> WebView:
        if url is None:
            url = QUrl("https://www.google.com")

        view = WebView()
        view.setUrl(url)

        view.title_changed.connect(lambda t, v=view: self._on_view_title_changed(v, t))
        view.url_changed.connect(lambda u, v=view: self._on_view_url_changed(v, u))
        view.load_progress.connect(lambda p, v=view: self._on_view_load_progress(v, p))

        index = self.tab_widget.addTab(view, title)
        self._views.append(view)
        self.tab_widget.setCurrentIndex(index)

        self.tab_created.emit(index, view)
        return view

    def close_tab(self, index: int):
        if self.tab_widget.count() > 1 and 0 <= index < len(self._views):
            view = self._views.pop(index)
            self.tab_widget.removeTab(index)
            view.deleteLater()
            self.tab_closed.emit(index)

    def current_view(self) -> WebView:
        current_index = self.tab_widget.currentIndex()
        if 0 <= current_index < len(self._views):
            return self._views[current_index]
        return None

    def current_index(self) -> int:
        return self.tab_widget.currentIndex()

    def count(self) -> int:
        return self.tab_widget.count()

    def _on_tab_close_requested(self, index: int):
        self.close_tab(index)

    def _on_current_changed(self, index: int):
        self.current_changed.emit(index)

    def _on_view_title_changed(self, view: WebView, title: str):
        if view in self._views:
            index = self._views.index(view)
            display_title = title[:24] + "..." if len(title) > 24 else title
            self.tab_widget.setTabText(index, display_title)
            self.title_updated.emit(index, title)

    def _on_view_url_changed(self, view: WebView, url: QUrl):
        if view in self._views:
            index = self._views.index(view)
            self.url_updated.emit(index, url)

    def _on_view_load_progress(self, view: WebView, progress: int):
        if view in self._views:
            index = self._views.index(view)
            self.load_progress_updated.emit(index, progress)

# core/web_view.py
# NTPyBrowser v2.5 - 自定义 WebView 组件 (PySide6)

from PySide6.QtCore import QUrl, Signal
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWebEngineCore import QWebEnginePage
from PySide6.QtGui import QIcon


class WebPage(QWebEnginePage):
    """自定义网页，处理新窗口请求等"""

    def __init__(self, parent=None):
        super().__init__(parent)

    def createWindow(self, window_type):
        """在新标签页中打开链接，而不是新窗口"""
        new_view = WebView()
        return new_view.page()


class WebView(QWebEngineView):
    """自定义 WebView 组件，扩展基础功能"""

    # 自定义信号
    title_changed = Signal(str)
    url_changed = Signal(QUrl)
    load_progress = Signal(int)
    load_finished = Signal(bool)
    icon_changed = Signal(QIcon)

    def __init__(self, parent=None):
        super().__init__(parent)

        # 设置自定义页面
        self._page = WebPage(self)
        self.setPage(self._page)

        # 连接信号
        self.titleChanged.connect(self._on_title_changed)
        self.urlChanged.connect(self._on_url_changed)
        self.loadProgress.connect(self._on_load_progress)
        self.loadFinished.connect(self._on_load_finished)
        self.iconChanged.connect(self._on_icon_changed)

    def _on_title_changed(self, title: str):
        self.title_changed.emit(title)

    def _on_url_changed(self, url: QUrl):
        self.url_changed.emit(url)

    def _on_load_progress(self, progress: int):
        self.load_progress.emit(progress)

    def _on_load_finished(self, ok: bool):
        self.load_finished.emit(ok)

    def _on_icon_changed(self, icon: QIcon):
        self.icon_changed.emit(icon)

    def navigate_to(self, url: str):
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        self.setUrl(QUrl(url))

    def get_url(self) -> str:
        return self.url().toString()

    def get_title(self) -> str:
        return self.page().title()

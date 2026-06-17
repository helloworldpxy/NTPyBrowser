# ui/styles.py
# NTPyBrowser v2.5 - 主题管理与样式表 (PySide6 · 全新 UI)

from PySide6.QtCore import QObject, Signal


class DarkTheme:
    """暗色主题 - 深邃蓝调"""
    BACKGROUND_DARK = "#0f1117"
    BACKGROUND_MEDIUM = "#161822"
    BACKGROUND_LIGHT = "#1e2030"
    BACKGROUND_LIGHTER = "#2a2d3e"
    BACKGROUND_HOVER = "#333650"
    TEXT_PRIMARY = "#e0e0f0"
    TEXT_SECONDARY = "#8888aa"
    TEXT_DIM = "#555577"
    ACCENT_PRIMARY = "#6c63ff"
    ACCENT_HOVER = "#8b83ff"
    ACCENT_PRESSED = "#5a52e0"
    DANGER = "#ff5577"
    DANGER_HOVER = "#ff7788"
    SUCCESS = "#50fa7b"
    WARNING = "#ffb86c"
    BORDER = "#2a2d3e"
    BORDER_FOCUS = "#6c63ff"
    SHADOW = "rgba(0, 0, 0, 0.4)"
    SECURITY_SAFE = "#50fa7b"
    SECURITY_UNSAFE = "#ff5577"
    TAB_ACTIVE_BG = "#6c63ff"
    TAB_ACTIVE_TEXT = "#ffffff"
    TAB_INACTIVE_BG = "#1e2030"
    TAB_INACTIVE_TEXT = "#8888aa"
    URL_BG = "#1a1c2a"
    URL_BORDER = "#2a2d3e"
    SIDEBAR_BG = "#12141e"
    SIDEBAR_ITEM_HOVER = "#1e2030"
    SIDEBAR_ITEM_SELECTED = "#2a2d50"


class LightTheme:
    """亮色主题 - 纯净白调"""
    BACKGROUND_DARK = "#f0f2f5"
    BACKGROUND_MEDIUM = "#ffffff"
    BACKGROUND_LIGHT = "#e8eaef"
    BACKGROUND_LIGHTER = "#d8dbe3"
    BACKGROUND_HOVER = "#c8cce0"
    TEXT_PRIMARY = "#1a1c2e"
    TEXT_SECONDARY = "#5a5c70"
    TEXT_DIM = "#9898aa"
    ACCENT_PRIMARY = "#6c63ff"
    ACCENT_HOVER = "#5a52e0"
    ACCENT_PRESSED = "#4a42d0"
    DANGER = "#e04060"
    DANGER_HOVER = "#c03050"
    SUCCESS = "#30a050"
    WARNING = "#e0a030"
    BORDER = "#d0d3dd"
    BORDER_FOCUS = "#6c63ff"
    SHADOW = "rgba(0, 0, 0, 0.08)"
    SECURITY_SAFE = "#30a050"
    SECURITY_UNSAFE = "#e04060"
    TAB_ACTIVE_BG = "#6c63ff"
    TAB_ACTIVE_TEXT = "#ffffff"
    TAB_INACTIVE_BG = "#e8eaef"
    TAB_INACTIVE_TEXT = "#5a5c70"
    URL_BG = "#f5f6fa"
    URL_BORDER = "#d0d3dd"
    SIDEBAR_BG = "#f8f9fc"
    SIDEBAR_ITEM_HOVER = "#e8eaef"
    SIDEBAR_ITEM_SELECTED = "#dde0f0"


class ThemeManager(QObject):
    """主题管理器（单例）"""

    theme_changed = Signal(str)
    _instance = None

    def __init__(self):
        super().__init__()
        self._theme = DarkTheme()
        self._theme_name = 'dark'

    @classmethod
    def instance(cls) -> 'ThemeManager':
        if cls._instance is None:
            cls._instance = ThemeManager()
        return cls._instance

    @property
    def theme(self):
        return self._theme

    @property
    def theme_name(self) -> str:
        return self._theme_name

    def set_theme(self, name: str):
        if name == self._theme_name:
            return
        self._theme = LightTheme() if name == 'light' else DarkTheme()
        self._theme_name = name
        self.theme_changed.emit(self._theme_name)

    def toggle_theme(self):
        self.set_theme('light' if self._theme_name == 'dark' else 'dark')

    def is_dark(self) -> bool:
        return self._theme_name == 'dark'

    # ──────────── 样式表生成 ────────────

    def main_window(self) -> str:
        t = self._theme
        return f"""
            QMainWindow {{
                background-color: {t.BACKGROUND_DARK};
            }}
        """

    def tab_widget(self) -> str:
        t = self._theme
        return f"""
            QTabWidget::pane {{
                border: none;
                background-color: {t.BACKGROUND_MEDIUM};
                top: -1px;
            }}
            QTabBar {{
                background-color: {t.BACKGROUND_DARK};
                padding-left: 4px;
            }}
            QTabBar::tab {{
                background-color: {t.TAB_INACTIVE_BG};
                color: {t.TAB_INACTIVE_TEXT};
                padding: 8px 20px;
                margin-right: 2px;
                margin-top: 4px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                min-width: 80px;
                font-size: 12px;
            }}
            QTabBar::tab:selected {{
                background-color: {t.TAB_ACTIVE_BG};
                color: {t.TAB_ACTIVE_TEXT};
            }}
            QTabBar::tab:hover:!selected {{
                background-color: {t.BACKGROUND_LIGHTER};
                color: {t.TEXT_PRIMARY};
            }}
            QTabBar::close-button {{
                image: none;
                subcontrol-position: right;
                padding: 2px;
            }}
        """

    def toolbar(self) -> str:
        t = self._theme
        return f"""
            QToolBar {{
                background-color: {t.BACKGROUND_MEDIUM};
                padding: 4px 8px;
                border: none;
            }}
            QToolButton {{
                background-color: transparent;
                border: none;
                padding: 6px;
                border-radius: 6px;
                color: {t.TEXT_PRIMARY};
                font-size: 13px;
            }}
            QToolButton:hover {{
                background-color: {t.BACKGROUND_LIGHTER};
            }}
            QToolButton:checked {{
                background-color: {t.ACCENT_PRIMARY};
                color: {t.TAB_ACTIVE_TEXT};
            }}
            QToolButton:pressed {{
                background-color: {t.ACCENT_PRESSED};
            }}
        """

    def url_bar(self) -> str:
        t = self._theme
        return f"""
            QLineEdit {{
                background-color: {t.URL_BG};
                color: {t.TEXT_PRIMARY};
                border: 2px solid {t.URL_BORDER};
                border-radius: 20px;
                padding: 8px 16px;
                font-size: 14px;
                selection-background-color: {t.ACCENT_PRIMARY};
            }}
            QLineEdit:focus {{
                border: 2px solid {t.BORDER_FOCUS};
            }}
        """

    def sidebar(self) -> str:
        t = self._theme
        return f"""
            QListWidget {{
                background-color: {t.SIDEBAR_BG};
                color: {t.TEXT_PRIMARY};
                border: none;
                outline: none;
                font-size: 12px;
            }}
            QListWidget::item {{
                padding: 10px 12px;
                border-bottom: 1px solid {t.BORDER};
                border-radius: 4px;
            }}
            QListWidget::item:hover {{
                background-color: {t.SIDEBAR_ITEM_HOVER};
            }}
            QListWidget::item:selected {{
                background-color: {t.SIDEBAR_ITEM_SELECTED};
                color: {t.ACCENT_PRIMARY};
            }}
        """

    def progress_bar(self) -> str:
        t = self._theme
        return f"""
            QProgressBar {{
                border: none;
                background-color: {t.BACKGROUND_LIGHT};
                border-radius: 4px;
                max-height: 4px;
            }}
            QProgressBar::chunk {{
                background-color: {t.ACCENT_PRIMARY};
                border-radius: 4px;
            }}
        """

    def button_primary(self) -> str:
        t = self._theme
        return f"""
            QPushButton {{
                background-color: {t.ACCENT_PRIMARY};
                color: #ffffff;
                border: none;
                padding: 8px 20px;
                border-radius: 6px;
                font-size: 13px;
                font-weight: 600;
            }}
            QPushButton:hover {{
                background-color: {t.ACCENT_HOVER};
            }}
            QPushButton:pressed {{
                background-color: {t.ACCENT_PRESSED};
            }}
        """

    def button_danger(self) -> str:
        t = self._theme
        return f"""
            QPushButton {{
                background-color: {t.DANGER};
                color: #ffffff;
                border: none;
                padding: 8px 20px;
                border-radius: 6px;
                font-size: 13px;
                font-weight: 600;
            }}
            QPushButton:hover {{
                background-color: {t.DANGER_HOVER};
            }}
        """

    def button_secondary(self) -> str:
        t = self._theme
        return f"""
            QPushButton {{
                background-color: {t.BACKGROUND_LIGHTER};
                color: {t.TEXT_PRIMARY};
                border: 1px solid {t.BORDER};
                padding: 8px 20px;
                border-radius: 6px;
                font-size: 13px;
            }}
            QPushButton:hover {{
                background-color: {t.BACKGROUND_HOVER};
            }}
        """

    def dialog(self) -> str:
        t = self._theme
        return f"""
            QDialog {{
                background-color: {t.BACKGROUND_DARK};
                color: {t.TEXT_PRIMARY};
            }}
            QGroupBox {{
                color: {t.TEXT_PRIMARY};
                border: 1px solid {t.BORDER};
                border-radius: 8px;
                margin-top: 12px;
                padding-top: 20px;
                font-weight: 600;
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                left: 12px;
                padding: 0 6px;
                color: {t.ACCENT_PRIMARY};
            }}
            QLabel {{
                color: {t.TEXT_PRIMARY};
            }}
            QLineEdit {{
                background-color: {t.URL_BG};
                color: {t.TEXT_PRIMARY};
                border: 1px solid {t.BORDER};
                border-radius: 6px;
                padding: 6px 10px;
            }}
            QLineEdit:focus {{
                border: 1px solid {t.BORDER_FOCUS};
            }}
            QSpinBox {{
                background-color: {t.URL_BG};
                color: {t.TEXT_PRIMARY};
                border: 1px solid {t.BORDER};
                border-radius: 6px;
                padding: 4px 8px;
            }}
        """

    def statusbar(self) -> str:
        t = self._theme
        return f"""
            QStatusBar {{
                background-color: {t.BACKGROUND_MEDIUM};
                color: {t.TEXT_SECONDARY};
                border-top: 1px solid {t.BORDER};
                font-size: 11px;
            }}
        """

    def dock_widget(self) -> str:
        t = self._theme
        return f"""
            QDockWidget {{
                color: {t.TEXT_PRIMARY};
                titlebar-close-icon: none;
            }}
            QDockWidget::title {{
                background-color: {t.SIDEBAR_BG};
                padding: 8px 12px;
                border-bottom: 1px solid {t.BORDER};
                font-weight: 600;
                font-size: 13px;
            }}
        """

    def splash_screen(self) -> dict:
        t = self._theme
        return {
            'background': t.BACKGROUND_DARK,
            'text': t.TEXT_PRIMARY,
            'accent': t.ACCENT_PRIMARY,
            'progress_bg': t.BACKGROUND_LIGHTER,
        }


class Styles:
    """兼容层：转发到 ThemeManager"""

    @classmethod
    def _tm(cls):
        return ThemeManager.instance()

    @classmethod
    def main_window(cls) -> str:
        return cls._tm().main_window()

    @classmethod
    def tab_widget(cls) -> str:
        return cls._tm().tab_widget()

    @classmethod
    def toolbar(cls) -> str:
        return cls._tm().toolbar()

    @classmethod
    def url_bar(cls) -> str:
        return cls._tm().url_bar()

    @classmethod
    def sidebar(cls) -> str:
        return cls._tm().sidebar()

    @classmethod
    def progress_bar(cls) -> str:
        return cls._tm().progress_bar()

    @classmethod
    def button_primary(cls) -> str:
        return cls._tm().button_primary()

    @classmethod
    def button_danger(cls) -> str:
        return cls._tm().button_danger()

    @classmethod
    def dialog(cls) -> str:
        return cls._tm().dialog()

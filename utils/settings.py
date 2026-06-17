# utils/settings.py
# NTPyBrowser v2.5 - 设置管理

import json
from pathlib import Path
from typing import Dict, Any


class SettingsManager:
    """设置管理器"""

    DEFAULT_SETTINGS = {
        'homepage': 'https://www.google.com',
        'max_history': 50,
        'window_geometry': None,
        'sidebar_visible': True,
        'last_visited': None,
        'theme': 'dark'
    }

    def __init__(self):
        self._settings: Dict[str, Any] = {}
        self._config_dir = self._get_config_dir()
        self._settings_file = self._config_dir / "settings.json"
        self._config_dir.mkdir(parents=True, exist_ok=True)
        self._load()

    def _get_config_dir(self) -> Path:
        return Path.home() / ".ntpybrowser"

    def _load(self):
        try:
            if self._settings_file.exists():
                with open(self._settings_file, 'r', encoding='utf-8') as f:
                    loaded = json.load(f)
                    self._settings = {**self.DEFAULT_SETTINGS, **loaded}
            else:
                self._settings = self.DEFAULT_SETTINGS.copy()
        except (json.JSONDecodeError, IOError):
            self._settings = self.DEFAULT_SETTINGS.copy()

    def _save(self):
        try:
            with open(self._settings_file, 'w', encoding='utf-8') as f:
                json.dump(self._settings, f, ensure_ascii=False, indent=2)
        except IOError:
            pass

    def get(self, key: str, default: Any = None) -> Any:
        return self._settings.get(key, default)

    def set(self, key: str, value: Any):
        self._settings[key] = value
        self._save()

    def update(self, settings: Dict[str, Any]):
        self._settings.update(settings)
        self._save()

    def get_homepage(self) -> str:
        return self._settings.get('homepage', 'https://www.google.com')

    def set_homepage(self, url: str):
        self._settings['homepage'] = url
        self._save()

    def get_max_history(self) -> int:
        return self._settings.get('max_history', 50)

    def get_window_geometry(self):
        return self._settings.get('window_geometry')

    def set_window_geometry(self, geometry):
        self._settings['window_geometry'] = geometry
        self._save()

    def is_sidebar_visible(self) -> bool:
        return self._settings.get('sidebar_visible', True)

    def set_sidebar_visible(self, visible: bool):
        self._settings['sidebar_visible'] = visible
        self._save()

    def get_theme(self) -> str:
        return self._settings.get('theme', 'dark')

    def set_theme(self, theme: str):
        self._settings['theme'] = theme
        self._save()

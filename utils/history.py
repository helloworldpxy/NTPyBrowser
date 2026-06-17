# utils/history.py
# NTPyBrowser v2.5 - 历史记录管理

import json
from datetime import datetime
from pathlib import Path
from typing import List, Dict


class HistoryManager:
    """历史记录管理器"""

    def __init__(self, max_items: int = 50):
        self.max_items = max_items
        self._history: List[Dict] = []
        self._config_dir = self._get_config_dir()
        self._history_file = self._config_dir / "history.json"
        self._config_dir.mkdir(parents=True, exist_ok=True)
        self._load()

    def _get_config_dir(self) -> Path:
        return Path.home() / ".ntpybrowser"

    def _load(self):
        try:
            if self._history_file.exists():
                with open(self._history_file, 'r', encoding='utf-8') as f:
                    self._history = json.load(f)
        except (json.JSONDecodeError, IOError):
            self._history = []

    def _save(self):
        try:
            with open(self._history_file, 'w', encoding='utf-8') as f:
                json.dump(self._history, f, ensure_ascii=False, indent=2)
        except IOError:
            pass

    def add(self, url: str, title: str):
        item = {
            'url': url,
            'title': title,
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self._history.insert(0, item)
        if len(self._history) > self.max_items:
            self._history = self._history[:self.max_items]
        self._save()

    def get_all(self) -> List[Dict]:
        return self._history.copy()

    def clear(self):
        self._history.clear()
        self._save()

    def set_max_items(self, max_items: int):
        self.max_items = max_items
        if len(self._history) > max_items:
            self._history = self._history[:max_items]
            self._save()

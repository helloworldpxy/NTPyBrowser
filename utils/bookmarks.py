# utils/bookmarks.py
# NTPyBrowser v2.5 - 书签管理

import json
from datetime import datetime
from pathlib import Path
from typing import List, Dict


class BookmarkManager:
    """书签管理器"""

    def __init__(self):
        self._bookmarks: List[Dict] = []
        self._config_dir = self._get_config_dir()
        self._bookmarks_file = self._config_dir / "bookmarks.json"
        self._config_dir.mkdir(parents=True, exist_ok=True)
        self._load()

    def _get_config_dir(self) -> Path:
        return Path.home() / ".ntpybrowser"

    def _load(self):
        try:
            if self._bookmarks_file.exists():
                with open(self._bookmarks_file, 'r', encoding='utf-8') as f:
                    self._bookmarks = json.load(f)
        except (json.JSONDecodeError, IOError):
            self._bookmarks = []

    def _save(self):
        try:
            with open(self._bookmarks_file, 'w', encoding='utf-8') as f:
                json.dump(self._bookmarks, f, ensure_ascii=False, indent=2)
        except IOError:
            pass

    def add(self, url: str, title: str) -> bool:
        for existing in self._bookmarks:
            if existing['url'] == url:
                return False
        self._bookmarks.append({
            'url': url,
            'title': title,
            'added': datetime.now().strftime("%Y-%m-%d")
        })
        self._save()
        return True

    def remove(self, index: int) -> bool:
        if 0 <= index < len(self._bookmarks):
            self._bookmarks.pop(index)
            self._save()
            return True
        return False

    def get_all(self) -> List[Dict]:
        return self._bookmarks.copy()

    def update(self, bookmarks: List[Dict]):
        self._bookmarks = bookmarks.copy()
        self._save()

    def is_bookmarked(self, url: str) -> bool:
        return any(b['url'] == url for b in self._bookmarks)

"""JSON-based storage layer for Simple_blog_management."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class Storage:
    """Handles reading and writing blog posts on disk."""

    def __init__(self, file_path: str | Path = "data/posts.json") -> None:
        self.file_path = Path(file_path)

    def load_posts(self) -> list[dict[str, Any]]:
        """Return stored posts as a list, or an empty list if missing."""
        if not self.file_path.exists():
            return []

        raw_text = self.file_path.read_text(encoding="utf-8").strip()
        if not raw_text:
            return []

        data = json.loads(raw_text)
        if isinstance(data, dict):
            posts = data.get("posts", [])
            return posts if isinstance(posts, list) else []
        return data if isinstance(data, list) else []

    def save_posts(self, posts: list[dict[str, Any]]) -> None:
        """Create parent folders if needed and write posts as UTF-8 JSON."""
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(posts, indent=2, ensure_ascii=False)
        self.file_path.write_text(payload + "\n", encoding="utf-8")
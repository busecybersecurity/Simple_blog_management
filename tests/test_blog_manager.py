from pathlib import Path

from src.blog_manager import BlogManager
from src.storage import Storage


def create_manager(tmp_path: Path) -> BlogManager:
    storage = Storage(tmp_path / "posts.json")
    return BlogManager(storage)


def test_empty_initial_posts(tmp_path: Path) -> None:
    manager = create_manager(tmp_path)
    assert manager.list_posts() == []


def test_add_and_filter_by_category(tmp_path: Path) -> None:
    manager = create_manager(tmp_path)
    first = manager.add_post("First Post", "Content 1", "Python")
    manager.add_post("Second Post", "Content 2", "Security")

    python_posts = manager.filter_by_category("Python")
    assert len(python_posts) == 1
    assert python_posts[0]["id"] == first["id"]


def test_update_post(tmp_path: Path) -> None:
    manager = create_manager(tmp_path)
    post = manager.add_post("Old Title", "Old content", "Python")

    updated = manager.update_post(post["id"], title="New Title")
    assert updated is not None
    assert updated["title"] == "New Title"
    assert updated["content"] == "Old content"


def test_delete_post(tmp_path: Path) -> None:
    manager = create_manager(tmp_path)
    post = manager.add_post("To Delete", "Text", "General")

    assert manager.delete_post(post["id"]) is True
    assert manager.list_posts() == []
    assert manager.delete_post(999) is False
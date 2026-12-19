from datetime import datetime

from src.storage import Storage


class BlogManager:
    """Manages blog posts and categories with optional JSON storage."""

    def __init__(self, storage: Storage | None = None) -> None:
        self.storage = storage
        self.posts = self.storage.load_posts() if self.storage is not None else []
        max_id = max((post.get("id", 0) for post in self.posts), default=0)
        self.next_id = max_id + 1

    def _persist(self) -> None:
        if self.storage is not None:
            self.storage.save_posts(self.posts)

    def add_post(self, title, content, category="General", author="Buse"):
        """Create and add a new blog post."""
        clean_title = title.strip()
        clean_content = content.strip()
        clean_category = category.strip() or "General"

        if not clean_title or not clean_content:
            raise ValueError("Title and content cannot be empty.")

        post = {
            "id": self.next_id,
            "title": clean_title,
            "content": clean_content,
            "category": clean_category,
            "author": author,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        }
        self.posts.append(post)
        self.next_id += 1
        self._persist()
        return post

    def list_posts(self, category=None):
        """Return all posts, or filter by category if provided."""
        if not category:
            return list(self.posts)

        return self.filter_by_category(category)

    def filter_by_category(self, category):
        """Return posts matching the given category (case-insensitive)."""
        target_category = category.strip().lower()
        return [
            post for post in self.posts
            if post["category"].lower() == target_category
        ]

    def find_post(self, post_id):
        """Find a single post by its ID."""
        for post in self.posts:
            if post["id"] == post_id:
                return post
        return None

    def update_post(
        self,
        post_id,
        title=None,
        content=None,
        category=None,
        new_title=None,
        new_content=None,
        new_category=None,
    ):
        """Update an existing post and return it, or None if not found."""
        post = self.find_post(post_id)
        if not post:
            return None

        target_title = title if title is not None else new_title
        target_content = content if content is not None else new_content
        target_category = category if category is not None else new_category

        if target_title is not None and target_title.strip():
            post["title"] = target_title.strip()

        if target_content is not None and target_content.strip():
            post["content"] = target_content.strip()

        if target_category is not None and target_category.strip():
            post["category"] = target_category.strip()

        post["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M")
        self._persist()
        return post

    def delete_post(self, post_id):
        """Delete a post by its ID."""
        post = self.find_post(post_id)
        if not post:
            return False

        self.posts.remove(post)
        self._persist()
        return True

    def list_categories(self):
        """Return unique categories sorted alphabetically."""
        categories = {post["category"] for post in self.posts}
        return sorted(categories)


if __name__ == "__main__":
    manager = BlogManager()

    manager.add_post(
        title="First Steps with Python",
        content="Rebuilding my blog project in clean Python.",
        category="Python",
    )
    manager.add_post(
        title="Database Basics",
        content="Practicing relational tables and queries.",
        category="SQL",
    )

    print("All Posts:")
    for item in manager.list_posts():
        print(f"[{item['id']}] ({item['category']}) {item['title']} - {item['content']}")

    manager.update_post(1, title="First Steps with Python (Updated)")
    manager.delete_post(2)

    print("\nRemaining Posts:")
    for item in manager.list_posts():
        print(f"[{item['id']}] ({item['category']}) {item['title']}")
from datetime import datetime


class BlogManager:
    """Manages blog posts and categories in memory."""

    def __init__(self):
        self.posts = []
        self.next_id = 1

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
        return post

    def list_posts(self, category=None):
        """Return all posts, or filter by category if provided."""
        if not category:
            return list(self.posts)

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

    def update_post(self, post_id, new_title=None, new_content=None, new_category=None):
        """Update an existing post's title, content, or category."""
        post = self.find_post(post_id)
        if not post:
            return False

        if new_title is not None and new_title.strip():
            post["title"] = new_title.strip()

        if new_content is not None and new_content.strip():
            post["content"] = new_content.strip()

        if new_category is not None and new_category.strip():
            post["category"] = new_category.strip()

        post["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M")
        return True

    def delete_post(self, post_id):
        """Delete a post by its ID."""
        post = self.find_post(post_id)
        if not post:
            return False

        self.posts.remove(post)
        return True

    def list_categories(self):
        """Return unique categories sorted alphabetically."""
        categories = {post["category"] for post in self.posts}
        return sorted(categories)


if __name__ == "__main__":
    manager = BlogManager()

    # Create sample posts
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

    # Read posts
    print("All Posts:")
    for item in manager.list_posts():
        print(f"[{item['id']}] ({item['category']}) {item['title']} - {item['content']}")

    # Update post #1
    manager.update_post(1, new_title="First Steps with Python (Updated)")

    # Delete post #2
    manager.delete_post(2)

    print("\nRemaining Posts:")
    for item in manager.list_posts():
        print(f"[{item['id']}] ({item['category']}) {item['title']}")
class UpdatePostResource:
    @staticmethod
    def parse_response(post):
        return {
            "id": post.id,
            "title": post.title,
            "content": post.content,
            "tags": [t for t in post.tags.split(",") if t],  # ← ここがポイント
            "updated_at": post.updated_at.isoformat() if hasattr(post, "updated_at") else None,
        }

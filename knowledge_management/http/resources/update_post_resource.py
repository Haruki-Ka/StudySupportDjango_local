class UpdatePostResource:
    @staticmethod
    def parse_response(post):
        return {
            "id": str(post.id),  # ← 絶対必要
            "title": post.title,
            "content": post.content,
            "tags": [
                {
                    "id": t.id,
                    "name": getattr(t, "tag_name", t.name if hasattr(t, "name") else None),
                }
                for t in post.tags.all()
            ],
            "updated_at": post.updated_at.isoformat() if hasattr(post, "updated_at") else None,
        }

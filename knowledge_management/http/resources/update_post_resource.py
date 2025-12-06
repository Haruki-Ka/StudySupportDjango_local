class UpdatePostResource:
    @staticmethod
    def parse_response(post):
        return {
            "id": post.id,
            "title": post.title,
            "content": post.content,
            "tags": [str(tag.id) for tag in post.tags.all()],
            "updated_at": post.updated_at.isoformat() if hasattr(post, "updated_at") else None,
        }

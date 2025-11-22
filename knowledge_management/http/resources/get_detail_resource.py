from typing import Dict


class GetDetailResource:
    def parse_response(self, post) -> Dict:
        return {
            "id": str(post.id),  # ← 必須！！！ Next.js が必要
            "title": post.title,
            "content": post.content,
            "author": getattr(post.author, "username", None),
            "tags": [
                {
                    "id": t.id,
                    "name": getattr(t, "tag_name", t.name if hasattr(t, "name") else None),
                }
                for t in post.tags.all()
            ],
            "updated_at": post.updated_at.isoformat() if hasattr(post, "updated_at") else None,
        }

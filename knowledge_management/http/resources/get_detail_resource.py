from typing import Dict


class GetDetailResource:
    def parse_response(self, post) -> Dict:
        """
        Postオブジェクトを受け取り、スキーマに変換して返す。

        Args:
            post: Postオブジェクト

        Returns:
            Dict: 投稿データの辞書
        """
        tag_ids = post.tags.split(",") if hasattr(post, "tags") and post.tags else []
        return {
            "title": post.title,
            "content": post.content,
            "tags": [tag_id.strip() for tag_id in tag_ids],
            "author_id": getattr(post, "author_id", None),
            "author_username": getattr(getattr(post, "author", None), "username", None),
            "created_at": (
                post.created_at.isoformat()
                if getattr(post, "created_at", None)
                else None
            ),
            "updated_at": (
                post.updated_at.isoformat()
                if getattr(post, "updated_at", None)
                else None
            ),
        }

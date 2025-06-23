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
        return {
            "title": post.title,
            "content": post.content,
            "tags": post.tags.split(",") if hasattr(post, "tags") and post.tags else [],
        }

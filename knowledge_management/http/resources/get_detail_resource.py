from typing import Dict

from knowledge_management.http.services.tag_service import TagService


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
            "tags": TagService.string_to_tags(post.tags),
        }

from typing import Dict, Optional
from knowledge_management.models import Like


class GetDetailResource:
    def parse_response(self, post, user: Optional[object] = None) -> Dict:
        """
        Postオブジェクトを受け取り、スキーマに変換して返す。

        Args:
            post: Postオブジェクト
            user: リクエストユーザー（いいね判定のため）

        Returns:
            Dict: 投稿データの辞書
        """
<<<<<<< HEAD
        tag_ids = [tag.id for tag in post.tags.all()] if hasattr(post, "tags") else []
=======
        # いいね数を計算
        try:
            like_count = Like.objects.filter(post=post).count()
        except Exception:
            like_count = 0

        liked_by_user = False
        if user is not None and getattr(user, "is_authenticated", False):
            try:
                liked_by_user = (
                    Like.objects.filter(post=post, user=user).exists()
                )
            except Exception:
                liked_by_user = False

>>>>>>> aiit/dev
        return {
            "title": post.title,
            "content": post.content,
            "tags": tag_ids,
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
            # 追加項目
            "like_count": like_count,
            "liked_by_user": liked_by_user,
        }

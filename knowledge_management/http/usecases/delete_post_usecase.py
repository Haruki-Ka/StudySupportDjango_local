from typing import Optional

from knowledge_management.models import Post
from knowledge_management.http.repositories.delete_post_repository import (
    DeletePostRepository,
)


class DeletePostUseCase:
    """
    投稿削除のユースケース。
    - 投稿が存在しない場合は ValueError
    - 投稿者とユーザーが異なる場合は PermissionError
    """

    def __init__(self):
        self.repository = DeletePostRepository()

    def execute(self, post_id: str, user_id: Optional[int]) -> int:
        try:
            post = Post.objects.get(id=post_id)

            # 投稿者とログインユーザーが同一かチェック
            if post.author_id != user_id:
                raise PermissionError("この投稿を削除する権限がありません。")

            post.delete()
            return 1

        except Post.DoesNotExist:
            raise ValueError(f"ID {post_id} の投稿が見つかりません。")

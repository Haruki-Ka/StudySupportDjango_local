from knowledge_management.http.repositories.delete_post_repository import (
    DeletePostRepository,
)
from knowledge_management.models import Post


class DeletePostUseCase:
    def __init__(self):
        self.repository = DeletePostRepository()

    def execute(self, post_id, user_id):
        try:
            post = Post.objects.get(id=post_id)

            # 投稿者とログインユーザーが同一かチェック
            if post.author_id != user_id:
                raise PermissionError("この投稿を削除する権限がありません。")

            post.delete()
            return 1

        except Post.DoesNotExist:
            raise ValueError(f"ID {post_id} の投稿が見つかりません。")

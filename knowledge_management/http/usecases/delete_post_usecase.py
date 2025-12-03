from knowledge_management.http.repositories.delete_post_repository import (
    DeletePostRepository,
)
from knowledge_management.models import Post
import logging

from knowledge_management.http.services.chroma_service import ChromaService


class DeletePostUseCase:
    def __init__(self):
        self.repository = DeletePostRepository()
        self._logger = logging.getLogger(__name__)
        self._chroma = ChromaService()

    def execute(self, post_id, user_id):
        try:
            post = Post.objects.get(id=post_id)

            # 投稿者とログインユーザーが同一かチェック
            if post.author_id != user_id:
                raise PermissionError("この投稿を削除する権限がありません。")

            post.delete()
            self._chroma.delete_post_by_id(str(post_id))

            return 1

        except Post.DoesNotExist:
            raise ValueError(f"ID {post_id} の投稿が見つかりません。")
        except Exception as e:
            self._logger.exception("投稿の削除に失敗しました。")
            raise e

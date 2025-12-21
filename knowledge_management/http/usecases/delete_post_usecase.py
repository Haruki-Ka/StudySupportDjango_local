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
            try:
                self._chroma.delete_post_by_id(str(post_id))
            except Exception as chroma_error:
                # ChromaDB deletion may fail if OPENAI_API_KEY is not configured
                # Log error but don't block post deletion
                self._logger.warning("ChromaDB deletion failed", exc_info=chroma_error)

            return 1

        except Post.DoesNotExist:
            raise ValueError(f"ID {post_id} の投稿が見つかりません。")
        except Exception as e:
            self._logger.exception("投稿の削除に失敗しました。")
            raise e

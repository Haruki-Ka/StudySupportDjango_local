from django.contrib.auth.models import User

from knowledge_management.http.services.action_log_service import ActionLogService
from knowledge_management.http.services.chroma_service import ChromaService
from knowledge_management.http.services.tag_service import TagService
from ..repositories.update_post_repository import UpdatePostRepository


class UpdatePostUseCase:
    def __init__(self):
        self.repo = UpdatePostRepository()
        self.chroma_service = ChromaService()

    def execute(self, post_id, user: User, title=None, content=None, tags=None):
        post = self.repo.get_by_id(post_id)
        if not post:
            raise ValueError(
                f"Post id={post_id} not found"
            )  # ←ここで 404 用にエラー投げる

        if title is not None:
            post.title = title
        if content is not None:
            post.content = content
        if tags is not None:
            if isinstance(tags, list):
                post.tags = TagService.tags_to_string(tags)
            else:
                post.tags = tags  # 既に文字列ならそのまま

        self.repo.save(post)

        ActionLogService.log_update_action(user, post)

        self.chroma_service.upsert_post_chunks(post)
        return post

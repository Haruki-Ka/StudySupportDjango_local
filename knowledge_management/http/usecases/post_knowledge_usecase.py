from django.contrib.auth.models import User

from knowledge_management.http.services.action_log_service import ActionLogService
from ..repositories.post_knowledge_repository import PostKnowledgeRepository
from knowledge_management.models import Post
import uuid


class PostKnowledgeUseCase:
    def __init__(self):
        self.repository = PostKnowledgeRepository()

    def execute(self, user: User, title: str, content: str, tags) -> uuid.UUID:
        # tags は Tag ID のリスト
        tag_ids = tags if isinstance(tags, list) else []

        post = self.repository.create_post(user.id, title, content, tag_ids)
        ActionLogService.log_create_action(user, post)

        # post は Post オブジェクトのはず
        if isinstance(post, Post):
            return post.id
        else:
            # 念のため UUID が返ってきた場合の処理
            return post

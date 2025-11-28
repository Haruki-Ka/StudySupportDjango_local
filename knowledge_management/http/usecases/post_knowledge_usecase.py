from django.contrib.auth.models import User

from knowledge_management.http.services.action_log_service import ActionLogService
from ..repositories.post_knowledge_repository import PostKnowledgeRepository
from knowledge_management.models import Post
import uuid


class PostKnowledgeUseCase:
    def __init__(self):
        self.repository = PostKnowledgeRepository()

    def execute(self, user: User, title: str, content: str, tags) -> uuid.UUID:
        # tags は list, tuple, または str の可能性がある
        if isinstance(tags, (list, tuple)):
            tags_str = ",".join([str(t) for t in tags])
        elif isinstance(tags, str):
            tags_str = tags
        else:
            tags_str = str(tags) if tags else ""

        post = self.repository.create_post(user.id, title, content, tags_str)
        ActionLogService.log_create_action(user, post)
        
        # post は Post オブジェクトのはず
        if isinstance(post, Post):
            return post.id
        else:
            # 念のため UUID が返ってきた場合の処理
            return post

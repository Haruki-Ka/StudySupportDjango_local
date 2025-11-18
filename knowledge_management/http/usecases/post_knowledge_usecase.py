from django.contrib.auth.models import User

from knowledge_management.http.services.action_log_service import ActionLogService
from ..repositories.post_knowledge_repository import PostKnowledgeRepository
import uuid


class PostKnowledgeUseCase:
    def __init__(self):
        self.repository = PostKnowledgeRepository()

    def execute(self, user: User, title: str, content: str, tags: str) -> uuid.UUID:
        tags_str = ",".join(tags)
        post = self.repository.create_post(user.id, title, content, tags_str)
        ActionLogService.log_create_action(user, post)
        return post.id

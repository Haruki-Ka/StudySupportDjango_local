from django.contrib.auth.models import User
from typing import List, Optional

from knowledge_management.http.services.action_log_service import ActionLogService
from ..repositories.post_knowledge_repository import PostKnowledgeRepository
import uuid


class PostKnowledgeUseCase:
    def __init__(self):
        self.repository = PostKnowledgeRepository()

    def execute(
        self, user: User, title: str, content: str, tags: Optional[List[int]] = None
    ) -> uuid.UUID:
        """Create a knowledge post.

        Args:
            user: 投稿者となる Django ユーザー。
            title: タイトル文字列。
            content: 本文。
            tags: タグID(int)のリスト。None/未指定の場合はタグ無し。
        """
        # tags は Tag ID のリスト
        tag_ids = tags if isinstance(tags, list) else []

        post = self.repository.create_post(user.id, title, content, tag_ids)
        ActionLogService.log_create_action(user, post)

        return post.id

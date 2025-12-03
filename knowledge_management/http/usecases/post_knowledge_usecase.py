import logging
from django.contrib.auth.models import User

import uuid
from typing import Iterable

from knowledge_management.http.services.action_log_service import ActionLogService
from knowledge_management.http.services.chroma_service import ChromaService
from knowledge_management.http.services.tag_service import TagService
from ..repositories.post_knowledge_repository import PostKnowledgeRepository


class PostKnowledgeUseCase:
    def __init__(self):
        self.repository = PostKnowledgeRepository()
        self.chroma_service = ChromaService()

    def execute(self, user: User, title: str, content: str, tags_str: str) -> uuid.UUID:
        post = self.repository.create_post(user.id, title, content, tags_str)
        ActionLogService.log_create_action(user, post)
        self.chroma_service.upsert_post_chunks(post)
        return post.id

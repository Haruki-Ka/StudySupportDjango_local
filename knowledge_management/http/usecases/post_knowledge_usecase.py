from django.contrib.auth.models import User
from typing import List, Optional
import logging
import uuid

from knowledge_management.http.services.action_log_service import ActionLogService
from knowledge_management.http.services.chroma_service import ChromaService
from knowledge_management.http.validators.tag_validators import validate_and_normalize_tag_ids
from ..repositories.post_knowledge_repository import PostKnowledgeRepository


class PostKnowledgeUseCase:
    def __init__(self):
        self.repository = PostKnowledgeRepository()
        self.chroma_service = ChromaService()
        self._logger = logging.getLogger(__name__)

    def execute(
        self, user: User, title: str, content: str, tags: Optional[List[int]] = None
    ) -> uuid.UUID:
        """Create a knowledge post.

        Args:
            user: Django user who creates the post.
            title: Title string.
            content: Content body.
            tags: List of tag IDs (int). None is allowed; when None or omitted, no tags are assigned.
        """
        tag_ids = validate_and_normalize_tag_ids(tags)

        from django.db import transaction
        with transaction.atomic():
            post = self.repository.create_post(user.id, title, content, tag_ids)
            ActionLogService.log_create_action(user, post)
        try:
            self.chroma_service.upsert_post_chunks(post)
        except Exception as e:
            # ChromaDB embedding may fail if OPENAI_API_KEY is not configured
            # Log error but don't block post creation
            self._logger.warning(f"ChromaDB upsert failed: {e}")
        return post.id

from django.contrib.auth.models import User
import logging
from django.db import transaction

from knowledge_management.http.services.action_log_service import ActionLogService
from knowledge_management.http.services.chroma_service import ChromaService
from knowledge_management.http.validators.tag_validators import validate_and_normalize_tag_ids
from ..repositories.update_post_repository import UpdatePostRepository


class UpdatePostUseCase:
    def __init__(self):
        self.repo = UpdatePostRepository()
        self.chroma_service = ChromaService()
        self._logger = logging.getLogger(__name__)

    def execute(self, post_id, user: User, title=None, content=None, tags=None):
        post = self.repo.get_by_id(post_id)
        if not post:
            raise ValueError(
                f"Post id={post_id} not found"
            )  # Raise error for 404 response

        if title is not None:
            post.title = title
        if content is not None:
            post.content = content

        tag_ids = None
        if tags is not None:
            tag_ids = validate_and_normalize_tag_ids(tags)

        with transaction.atomic():
            self.repo.save(post)
            if tag_ids is not None:
                # Set tags after validation (ManyToMany relationship)
                post.tags.set(tag_ids)
            ActionLogService.log_update_action(user, post)
        try:
            self.chroma_service.upsert_post_chunks(post)
        except Exception as e:
            # ChromaDB embedding may fail if OPENAI_API_KEY is not configured
            # Log error but don't block post update
            self._logger.warning("ChromaDB upsert failed", exc_info=e)
        return post

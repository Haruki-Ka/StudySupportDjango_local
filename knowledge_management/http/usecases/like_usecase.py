import logging

from django.core.exceptions import ObjectDoesNotExist, ValidationError
from django.db import transaction

from knowledge_management.http.repositories.like_repository import LikeRepository
from knowledge_management.http.repositories.post_knowledge_repository import PostKnowledgeRepository

logger = logging.getLogger(__name__)

class PostIdNotFoundException(Exception):
    pass

class LikeUseCase:

    def __init__(self,
                 like_repository: LikeRepository,
                 post_repository: PostKnowledgeRepository):
        self.like_repository = like_repository
        self.post_repository = post_repository

    @transaction.atomic
    def toggle_like(self, user, post_id):
        try:
            post_instance =  self.post_repository.get_post(post_id)
        except (ObjectDoesNotExist, ValidationError):
            logger.warning(f"Post not found: {post_id} for like toggle")
            raise PostIdNotFoundException("Post not found.")
        except Exception as e:
            logger.error(f"Error retrieving post {post_id} for like toggle: {e}")
            raise

        return self.like_repository.toggle_like(user, post_instance)

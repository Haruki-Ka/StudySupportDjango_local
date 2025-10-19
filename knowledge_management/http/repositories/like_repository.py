import logging
from django.contrib.auth import get_user_model

from knowledge_management.models import Like

User = get_user_model()
logger = logging.getLogger(__name__)


class LikeRepository:
    def toggle_like(self, user, post):
        try:
            like, created = Like.objects.get_or_create(user=user, post=post)
        except Exception as e:
            logger.error(f"Error toggling like for user {user.id} on post {post}: {e}")
            raise
        if not created:
            like.delete()
            return False

        return True

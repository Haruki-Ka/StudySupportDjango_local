from django.contrib.auth.models import User
from knowledge_management.models import Post, PostActionLog
import logging


class ActionLogService:
    @staticmethod
    def log_post_action(user: User, post: Post, action: str):
        """
        投稿操作をログに記録する
        """
        try:
            PostActionLog.objects.create(post=post, user=user, action=action)
        except Exception as e:
            logger = logging.getLogger(__name__)
            logger.exception("Failed to log post action")

    @staticmethod
    def log_view_action(user: User, post: Post):
        """
        投稿閲覧をログに記録する
        """
        ActionLogService.log_post_action(user, post, "view")

    @staticmethod
    def log_create_action(user: User, post: Post):
        """
        投稿作成をログに記録する
        """
        ActionLogService.log_post_action(user, post, "create")

    @staticmethod
    def log_update_action(user: User, post: Post):
        """
        投稿更新をログに記録する
        """
        ActionLogService.log_post_action(user, post, "update")

    @staticmethod
    def log_delete_action(user: User, post: Post):
        """
        投稿削除をログに記録する
        """
        ActionLogService.log_post_action(user, post, "delete")

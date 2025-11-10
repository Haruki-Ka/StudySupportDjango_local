from django.contrib.auth.models import User
from knowledge_management.models import Post, PostActionLog


class ActionLogService:
    @staticmethod
    def log_post_action(user: User, post: Post, action: str):
        """
        投稿操作をログに記録する
        """
        try:
            PostActionLog.objects.create(post=post, user=user, action=action)
        except Exception as e:
            # ログ記録に失敗してもメイン処理は継続
            print(f"Failed to log action: {e}")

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

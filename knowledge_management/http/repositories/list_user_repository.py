from django.contrib.auth.models import User


class UserListRepository:
    def get_users(self):

        # ベースクエリ
        queryset = User.objects.all()

        # アクティブユーザーフィルタ
        queryset = queryset.filter(is_active=True)

        # 並び順（最新順）
        queryset = queryset.order_by("-date_joined")

        return queryset

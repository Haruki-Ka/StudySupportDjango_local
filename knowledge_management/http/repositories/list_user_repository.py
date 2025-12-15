from django.contrib.auth.models import User


class UserListRepository:
    def get_users(self):
        queryset = User.objects.all()
        queryset = queryset.filter(is_active=True)
        queryset = queryset.order_by("-date_joined")

        return queryset

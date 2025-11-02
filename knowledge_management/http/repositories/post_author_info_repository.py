from typing import Union

from django.contrib.auth import get_user_model
from knowledge_management.models import Post


class PostAuthorIdFetcher:
    def get_author_id(self, post_id):
        return Post.objects.filter(id=post_id).values_list("author_id", flat=True).first()


class PostAuthorMailAddrFetcher:
    User = get_user_model()

    def get_email_by_id(self, user_id: int) -> Union[str, None]:
        # オブジェクト丸ごと読みたくないなら values_list/only を使う
        return self.User.objects.filter(id=user_id).values_list("email", flat=True).first()

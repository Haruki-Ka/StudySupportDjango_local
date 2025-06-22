from knowledge_management.models import Post
from django.http import Http404


class GetDetailRepository:
    def get_detail(self, post_id: str) -> Post:
        try:
            return Post.objects.get(id=post_id)
        except Post.DoesNotExist:
            raise Http404("投稿が見つかりません")

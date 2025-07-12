from knowledge_management.models import Post
from django.http import Http404


class GetDetailRepository:
    def get_detail(self, post_id: str) -> Post:
        try:
            post = Post.objects.get(id=post_id)
            post.view_count = post.view_count + 1
            post.save(update_fields=["view_count"])
            return post
        except Post.DoesNotExist:
            raise Http404("投稿が見つかりません")

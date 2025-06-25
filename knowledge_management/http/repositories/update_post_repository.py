from knowledge_management.models import Post  # あなたのモデル名に合わせて


class UpdatePostRepository:
    def get_by_id(self, post_id):
        return Post.objects.filter(id=post_id).select_related().first()

    def save(self, post):
        post.save()
        return post

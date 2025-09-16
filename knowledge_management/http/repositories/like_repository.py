from django.contrib.auth import get_user_model
from django.http import Http404

from knowledge_management.models import Like, Post

User = get_user_model()

class LikeRepository:
    def toggle_like(self, user, post_id):
        try:
            post_instance = Post.objects.get(id=post_id)
        except Post.DoesNotExist:
            raise Http404("Post not found.")

        # TODO 認証ができたらここは直す
        user = User.objects.get(username='sampleuser')

        like, created = Like.objects.get_or_create(user=user, post=post_instance)

        if not created:
            like.delete()
            return False

        return True
from knowledge_management.models import Post
import uuid


class PostKnowledgeRepository:
    def create_post(self, user_id, title, content, tags) -> uuid.UUID:
        tag_string = ",".join(tags)  # CharField 用に文字列にする
        post = Post.objects.create(
            author_id=user_id, title=title, content=content, tags=tag_string
        )
        return post.id

    def get_post(self, post_id) -> Post:
        return Post.objects.get(id=post_id)

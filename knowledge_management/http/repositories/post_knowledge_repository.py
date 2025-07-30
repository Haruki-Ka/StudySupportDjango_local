from knowledge_management.models import Post
import uuid


class PostKnowledgeRepository:
    def create_post(self, title, content, tags) -> uuid.UUID:
        tag_string = ",".join(tags)  # CharField 用に文字列にする
        post = Post.objects.create(title=title, content=content, tags=tag_string)
        return post.id

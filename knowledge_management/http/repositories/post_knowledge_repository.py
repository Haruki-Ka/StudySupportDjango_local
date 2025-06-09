from knowledge_management.models import Post
import uuid


class PostKnowledgeRepository:
    def create_post(self, title, content, tags) -> uuid.UUID:
        post = Post.objects.create(
            title=title,
            content=content,
            tags=tags,
        )
        return post.id

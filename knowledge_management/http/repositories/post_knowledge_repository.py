from knowledge_management.models import Post


class PostKnowledgeRepository:
    def create_post(self, user_id, title, content, tags) -> Post:
        # tags は Tag ID のリスト
        post = Post.objects.create(
            author_id=user_id, title=title, content=content
        )
        if tags:
            post.tags.set(tags)
        return post  # Post オブジェクトを返す

    def get_post(self, post_id) -> Post:
        return Post.objects.get(id=post_id)

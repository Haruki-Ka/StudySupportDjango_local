from knowledge_management.models import Post


class PostKnowledgeRepository:
    def create_post(self, user_id, title, content, tags) -> Post:
        # tags は既に正規化された文字列として渡される想定
        # リストの場合は UseCase 側で join 済み
        if isinstance(tags, (list, tuple)):
            tag_string = ",".join([str(t) for t in tags])
        else:
            tag_string = str(tags) if tags else ""
        
        post = Post.objects.create(
            author_id=user_id, title=title, content=content, tags=tag_string
        )
        return post  # Post オブジェクトを返す

    def get_post(self, post_id) -> Post:
        return Post.objects.get(id=post_id)

from typing import Iterable, Optional

from knowledge_management.models import Post, Tag


class PostKnowledgeRepository:
    def create_post(
        self,
        user_id: int,
        title: str,
        content: str,
        tags: Optional[Iterable[int]] = None,
    ) -> Post:
        # tags は Tag ID のリスト
        post = Post.objects.create(
            author_id=user_id, title=title, content=content
        )
        if tags:
            tag_ids = list(tags)
            # 事前に存在確認（全IDが存在するか）
            existing_ids = set(Tag.objects.filter(id__in=tag_ids).values_list("id", flat=True))
            missing = [tid for tid in tag_ids if tid not in existing_ids]
            if missing:
                # コントローラ側で400を返すために例外を投げる
                raise ValueError(f"Invalid tag IDs: {missing}")
            post.tags.set(tag_ids)
        return post  # Post オブジェクトを返す

    def get_post(self, post_id: str) -> Post:
        return Post.objects.get(id=post_id)

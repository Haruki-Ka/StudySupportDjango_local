from __future__ import annotations
from typing import List, Optional
from django.db import transaction
from knowledge_management.models import Post, Tag


class PostKnowledgeRepository:
    @transaction.atomic
    def create_post(
        self,
        title: str,
        content: str,
        tag_ids: Optional[List[int]] = None,
        author_id: Optional[int] = None,   # ← 任意で作者も受ける
    ) -> Post:
        kwargs = {"title": title, "content": content}
        if author_id is not None:
            kwargs["author_id"] = author_id

        post = Post.objects.create(**kwargs)

        if tag_ids:
            # アクティブタグだけ紐付け
            tags = list(Tag.objects.filter(id__in=tag_ids, is_active=True))
            post.tags.set(tags)

        # 直後にタグも読み込んで返す
        return Post.objects.prefetch_related("tags").get(pk=post.pk)

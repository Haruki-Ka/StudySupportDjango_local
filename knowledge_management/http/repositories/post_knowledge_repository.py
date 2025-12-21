from typing import Iterable, Optional
from django.db import transaction

from knowledge_management.models import Post
from knowledge_management.http.validators.tag_validators import validate_and_normalize_tag_ids


class PostKnowledgeRepository:
    def create_post(
        self,
        user_id: int,
        title: str,
        content: str,
        tags: Optional[Iterable[int]] = None,
    ) -> Post:
        tag_ids = validate_and_normalize_tag_ids(tags)

        with transaction.atomic():
            post = Post.objects.create(
                author_id=user_id, title=title, content=content
            )

            if tag_ids:
                post.tags.set(tag_ids)
        return post  # Return Post object

    def get_post(self, post_id: str) -> Post:
        return Post.objects.get(id=post_id)

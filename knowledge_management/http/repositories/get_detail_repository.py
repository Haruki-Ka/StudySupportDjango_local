from __future__ import annotations

from typing import Dict, Any
from knowledge_management.models import Post


def _tag_display(t) -> str:
    return getattr(t, "name", getattr(t, "tag_name", "")) or ""


class GetDetailRepository:
    def get_post(self, post_id: str) -> Dict[str, Any]:
        post = Post.objects.prefetch_related("tags").get(pk=post_id)
        return {
            "id": str(post.id),
            "title": post.title,
            "content": post.content,
            "tags": [_tag_display(t) for t in post.tags.all()],
            "created_at": getattr(post, "created_at", None)
            and post.created_at.isoformat(),
            "updated_at": getattr(post, "updated_at", None)
            and post.updated_at.isoformat(),
        }

from __future__ import annotations
from typing import Any, Dict, List, Optional
from knowledge_management.http.repositories.post_knowledge_repository import PostKnowledgeRepository


def _tag_display(t) -> str:
    return getattr(t, "name", getattr(t, "tag_name", "")) or ""


class PostKnowledgeUsecase:
    def __init__(self, repo: Optional[PostKnowledgeRepository] = None) -> None:
        self.repo = repo or PostKnowledgeRepository()

    def execute(
        self,
        title: str,
        content: str,
        tag_ids: Optional[List[int]] = None,
        user_id: Optional[int] = None,
    ) -> Dict[str, Any]:
        post = self.repo.create_post(
            title=title,
            content=content,
            tag_ids=tag_ids,
            author_id=user_id,
        )
        return {
            "response": {"success": True, "message": "投稿が保存されました。", "post_id": str(post.id)},
            "post": {
                "id": str(post.id),
                "title": post.title,
                "content": post.content,
                "tags": [_tag_display(t) for t in post.tags.all()],
                "created_at": getattr(post, "created_at", None) and post.created_at.isoformat(),
                "updated_at": getattr(post, "updated_at", None) and post.updated_at.isoformat(),
            },
        }

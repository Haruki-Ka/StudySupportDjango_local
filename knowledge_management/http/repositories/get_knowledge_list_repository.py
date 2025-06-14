from typing import List, Dict
from knowledge_management.models import Post
from django.db import models


class GetKnowledgeListRepository:
    def get_knowledge_list(
        self, search_query: str, tags_list: List[str], limit: int, offset: int
    ) -> List[Dict]:
        queryset = Post.objects.all()

        if search_query:
            queryset = queryset.filter(
                models.Q(title__icontains=search_query)
                | models.Q(content__icontains=search_query)
            )

        if tags_list:
            for tag_name in tags_list:
                queryset = queryset.filter(tags__icontains=tag_name)

        queryset = queryset.distinct().order_by("-created_at")

        if limit:
            queryset = queryset[offset: offset + limit]
        else:
            queryset = queryset[offset:]

        return [
            {
                "id": str(p.id),
                "title": p.title,
                "content": p.content,
                "tags": p.tags.split(",") if p.tags else [],
                "created_at": p.created_at.isoformat(),
            }
            for p in queryset
        ]

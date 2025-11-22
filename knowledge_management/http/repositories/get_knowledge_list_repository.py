# knowledge_management/repositories/get_knowledge_list_repository.py
from typing import List, Dict, Tuple
from knowledge_management.models import Post
from django.db import models
import math


class GetKnowledgeListRepository:
    def __init__(self):
        self.PAGE_SIZE = 10

    def get_knowledge_list(
        self, search_query: str, tags_list: List[str], page: int = 1
    ) -> Tuple[List[Dict], Dict]:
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

        total_count = queryset.count()
        total_pages = math.ceil(total_count / self.PAGE_SIZE) if total_count > 0 else 1

        page = max(1, min(page, total_pages))
        offset = (page - 1) * self.PAGE_SIZE
        queryset = queryset[offset:offset + self.PAGE_SIZE]

        knowledge_list = [
            {
                "id": str(p.id),
                "title": p.title,
                "content": p.content,
                "tags": p.tags.split(",") if p.tags else [],
                "created_at": p.created_at.isoformat(),
            }
            for p in queryset
        ]

        pagination_info = {
            "total_count": total_count,
            "total_pages": total_pages,
            "current_page": page,
            "page_size": self.PAGE_SIZE,
            "count": len(knowledge_list),
        }

        return knowledge_list, pagination_info

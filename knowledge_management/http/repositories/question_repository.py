import math
from typing import Optional
from django.db import transaction
from django.db.models import Q
from knowledge_management.models import Question
from knowledge_management.http.validators.tag_validators import validate_and_normalize_tag_ids

PAGE_SIZE = 10


class QuestionRepositoryInterface:
    def create(self, title: str, body: str, tags: Optional[list[int]], author):
        raise NotImplementedError

    def get(self, free_word: Optional[str] = None, tags: Optional[list[int]] = None, page: int = 1):
        raise NotImplementedError

    def get_by_id(self, question_id: str):
        raise NotImplementedError


class DjangoQuestionRepository(QuestionRepositoryInterface):
    def create(self, title: str, body: str, tags: Optional[list[int]], author):
        tag_ids = validate_and_normalize_tag_ids(tags)

        with transaction.atomic():
            q = Question.objects.create(
                title=title,
                body=body,
                author=author,
            )
            if tag_ids:
                q.tags.set(tag_ids)
        return q

    def get(self, free_word: Optional[str] = None, tags: Optional[list[int]] = None, page: int = 1):
        qs = Question.objects.select_related("author").prefetch_related('tags').all()
        if free_word:
            qs = qs.filter(Q(title__icontains=free_word) | Q(body__icontains=free_word))
        if tags:
            # Filter by tags with AND condition (only questions containing all tags)
            for tag_id in tags:
                qs = qs.filter(tags__id=tag_id)
            qs = qs.distinct().order_by('-created_at', '-id')
        else:
            qs = qs.order_by('-created_at', '-id')
        total_count = qs.count()
        total_pages = math.ceil(total_count / PAGE_SIZE)
        start = (page - 1) * PAGE_SIZE
        end = start + PAGE_SIZE
        return qs[start:end], total_pages, total_count

    def get_by_id(self, question_id: str):
        """Retrieve a single question by question ID"""
        try:
            return Question.objects.select_related("author").prefetch_related("tags").get(id=question_id)
        except Question.DoesNotExist:
            return None

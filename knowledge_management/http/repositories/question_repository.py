import math
from typing import Optional, List
from knowledge_management.models import Question

PAGE_SIZE = 10


class QuestionRepositoryInterface:
    def create(self, title: str, body: str, tags: Optional[str], author):
        raise NotImplementedError

    def get(self, free_word: Optional[str] = None, tags: Optional[list[int]] = None, page: int = 1):
        raise NotImplementedError


class DjangoQuestionRepository(QuestionRepositoryInterface):
    def create(self, title: str, body: str, tags: Optional[str], author):
        q = Question.objects.create(
            title=title,
            body=body,
            tags=tags,
            author=author,
        )
        return q

    def get(self, free_word: Optional[str] = None, tags: Optional[list[int]] = None, page: int = 1):
        qs = Question.objects.select_related("author").all()
        if free_word:
            qs = qs.filter(title__icontains=free_word) | qs.filter(body__icontains=free_word)
        if tags:
            qs = qs.filter(tags__in=tags)
        total_count = qs.count()
        total_pages = math.ceil(total_count / PAGE_SIZE)
        start = (page - 1) * PAGE_SIZE
        end = start + PAGE_SIZE
        return qs[start:end], total_pages, total_count

from typing import Optional
from knowledge_management.models import Question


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
        qs = Question.objects.all()
        if free_word:
            qs = qs.filter(title__icontains=free_word) | qs.filter(body__icontains=free_word)
        if tags:
            qs = qs.filter(tags__in=tags)
        page_size = 10
        start = (page - 1) * page_size
        end = start + page_size
        return qs[start:end]


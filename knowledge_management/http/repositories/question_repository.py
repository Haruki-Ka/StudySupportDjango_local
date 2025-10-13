from typing import Optional
from knowledge_management.models import Question


class QuestionRepositoryInterface:
    def create(self, title: str, body: str, tags: Optional[str], author):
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

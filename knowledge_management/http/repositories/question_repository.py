import math
from typing import Optional
from knowledge_management.models import Question

PAGE_SIZE = 10


class QuestionRepositoryInterface:
    def create(self, title: str, body: str, tags: Optional[str], author):
        raise NotImplementedError

    def get(self, free_word: Optional[str] = None, tags: Optional[list[int]] = None, page: int = 1):
        raise NotImplementedError

    def get_by_id(self, question_id: str):
        raise NotImplementedError


class DjangoQuestionRepository(QuestionRepositoryInterface):
    def create(self, title: str, body: str, tags: Optional[list], author):
        q = Question.objects.create(
            title=title,
            body=body,
            author=author,
        )
        if tags:
            q.tags.set(tags)
        return q

    def get(self, free_word: Optional[str] = None, tags: Optional[list[int]] = None, page: int = 1):
        qs = Question.objects.select_related("author").all().order_by('-created_at')
        if free_word:
            qs = qs.filter(title__icontains=free_word) | qs.filter(body__icontains=free_word)
        if tags:
            # 各タグでAND条件でフィルタ（すべてのタグを含む質問のみ）
            for tag_id in tags:
                qs = qs.filter(tags__id=tag_id)
        qs = qs.distinct().order_by('-created_at')
        total_count = qs.count()
        total_pages = math.ceil(total_count / PAGE_SIZE)
        start = (page - 1) * PAGE_SIZE
        end = start + PAGE_SIZE
        return qs[start:end], total_pages, total_count

    def get_by_id(self, question_id: str):
        """質問IDで単一の質問を取得"""
        try:
            return Question.objects.select_related("author").get(id=question_id)
        except Question.DoesNotExist:
            return None

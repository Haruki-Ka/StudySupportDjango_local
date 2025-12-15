import math
from typing import Optional
from knowledge_management.models import Question, Tag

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
        q = Question.objects.create(
            title=title,
            body=body,
            author=author,
        )
        if tags:
            tag_ids = list(tags)
            existing_ids = set(Tag.objects.filter(id__in=tag_ids).values_list("id", flat=True))
            missing = [tid for tid in tag_ids if tid not in existing_ids]
            if missing:
                raise ValueError(f"Invalid tag IDs: {missing}")
            q.tags.set(tag_ids)
        return q

    def get(self, free_word: Optional[str] = None, tags: Optional[list[int]] = None, page: int = 1):
        qs = Question.objects.select_related("author").prefetch_related('tags').all().order_by('-created_at')
        if free_word:
            qs = qs.filter(title__icontains=free_word) | qs.filter(body__icontains=free_word)
        if tags:
            # 各タグでAND条件でフィルタ（すべてのタグを含む質問のみ）
            for tag_id in tags:
                qs = qs.filter(tags__id=tag_id)
            qs = qs.distinct()
        qs = qs.order_by('-created_at')
        total_count = qs.count()
        total_pages = math.ceil(total_count / PAGE_SIZE)
        start = (page - 1) * PAGE_SIZE
        end = start + PAGE_SIZE
        return qs[start:end], total_pages, total_count

    def get_by_id(self, question_id: str):
        """質問IDで単一の質問を取得"""
        try:
            return Question.objects.select_related("author").prefetch_related("tags").get(id=question_id)
        except Question.DoesNotExist:
            return None

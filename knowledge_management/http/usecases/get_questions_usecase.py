import logging
from rest_framework.views import APIView
from knowledge_management.http.repositories.question_repository import DjangoQuestionRepository

logger = logging.getLogger(__name__)


class GetQuestionsUseCase(APIView):
    def execute(self, free_word=None, tags=None, page=1):
        question_repository = DjangoQuestionRepository()
        try:
            questions, total_page, total_count = question_repository.get(
                free_word=free_word,
                tags=tags,
                page=page
            )
        except Exception as e:
            logger.error(f"failed query parameters - free_word: {free_word}, tags: {tags}, page: {page}")
            logger.error(f"Error retrieving questions: {e}")
            raise e

        question_list = [
            {
                "questionId": q.id,
                "title": q.title,
                "body": q.body,
                "tags": [str(tag.id) for tag in q.tags.all()],
                "authorId": q.author_id,
                "authorName": q.author.username,
            }
            for q in questions
        ]
        return question_list, total_page, total_count

import logging
from rest_framework.views import APIView
from rest_framework.response import Response

from knowledge_management.http.usecases.get_questions_usecase import GetQuestionsUseCase

logger = logging.getLogger(__name__)


class ListQuestionController(APIView):
    def get(self, request):
        try:
            logger.info(f"user {request.user.id} is listing questions with params: {request.query_params}")
            free_word = request.query_params.get("free_word")
            tags = request.query_params.getlist("tags")
            page = int(request.query_params.get("page", 1))
            tags = [int(tag) for tag in tags] if tags else None

            usecase = GetQuestionsUseCase()
            question_list, total_page, total_count = usecase.execute(free_word=free_word, tags=tags, page=page)

            return Response({"status": "success", "questionList": question_list, "totalPage": total_page,
                             "totalCount": total_count, "currentPage": page}, )
        except Exception:
            return Response({"status": "error", "message": "システムエラーが発生しました。管理者に連絡して下さい。"},
                            status=500)

from rest_framework.views import APIView


class ListQuestionController(APIView):
    def __init__(self, question_service):
        super().__init__()
        self.question_service = question_service

    def get(self, request):


        try:
            questions = self.question_service.list_questions()
            response = {
                "status": "success",
                "data": questions
            }
            return response
        except Exception as e:
            response = {
                "status": "error",
                "message": str(e)
            }
            return response
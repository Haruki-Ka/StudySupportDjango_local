from rest_framework.views import APIView


class GetQuestionsUseCase(APIView):
    def __init__(self, question_service):
        self.question_service = question_service

    def execute(self):
        questions = self.question_service.list_questions()
        return questions
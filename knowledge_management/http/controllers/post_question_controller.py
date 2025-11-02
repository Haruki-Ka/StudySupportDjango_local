from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

from knowledge_management.http.resources.question_serializer import (
    QuestionCreateSerializer,
    QuestionResponseSerializer,
)
from knowledge_management.http.usecases.post_question_usecase import PostQuestionUseCase
from knowledge_management.http.repositories.question_repository import (
    DjangoQuestionRepository,
)


@method_decorator(csrf_exempt, name="dispatch")
class PostQuestionController(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def post(self, request):
        serializer = QuestionCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        title = serializer.validated_data.get("title", "")
        body = serializer.validated_data.get("body", "")
        tags = serializer.validated_data.get("tags", "")

        repo = DjangoQuestionRepository()
        usecase = PostQuestionUseCase(repo)

        try:
            question = usecase.execute(title=title, body=body, tags=tags, author=request.user)
            resp = QuestionResponseSerializer(question).data
            return Response({"response": resp}, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception:
            return Response({"error": "server error"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def get(self,request):
        serializer = QuestionCreateSerializer(data=request.data)



        return Response({"message": "Knowledge Management Service is running."}, status=status.HTTP_200_OK)

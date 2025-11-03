from rest_framework import status
from rest_framework.decorators import permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from django.conf import settings

from ..requests.send_email_serializer import SendEmailSerializer
from knowledge_management.http.usecases.send_email_usecase import (
    SendEmailUseCase,
    EmailTemporaryFailure,
)


@permission_classes([IsAuthenticated])
class SendEmailView(APIView):
    def post(self, request):
        serializer = SendEmailSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        usecase = SendEmailUseCase()
        try:
            usecase.execute(
                post_id=serializer.validated_data["post_id"],
                subject=serializer.validated_data["subject"],
                body=serializer.validated_data["body"],
                user=request.user,
            )
            return Response(status=status.HTTP_204_NO_CONTENT)

        except EmailTemporaryFailure:
            return Response(
                {
                    "detail": "システムエラーが発生しました。時間をおいて再度お試しください。改善しない場合は管理者にお問い合わせください。"
                },
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        except Exception as e:
            error_id = getattr(e, "error_id", None)
            body = {"detail": "エラーが発生しました。管理者にお問い合わせください。"}
            if error_id:
                if not settings.DEBUG:
                    body["error_id"] = error_id
                else:
                    body["error_id"] = error_id
            return Response(body, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

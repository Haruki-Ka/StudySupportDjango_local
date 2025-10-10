from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from knowledge_management.http.usecases.auth_usecases import (
    RegisterUserUseCase,
    AuthResult,
    LoginUserUseCase,
    LogoutUserUseCase,
    GetCurrentUserUseCase,
)


class RegisterController(APIView):

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        email = request.data.get("email")

        result: AuthResult = RegisterUserUseCase.execute(
            username=username, password=password, email=email
        )

        if result.is_success():
            return Response(
                {"success": True, "token": result.data["token"]},
                status=status.HTTP_201_CREATED,
            )
        else:
            http_status = status.HTTP_400_BAD_REQUEST
            if result.error == "Username already exists.":
                http_status = status.HTTP_409_CONFLICT
            return Response(
                {"success": False, "error": result.error}, status=http_status
            )


class LoginController(APIView):

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        result: AuthResult = LoginUserUseCase.execute(username, password)

        if result.is_success():
            return Response(
                {"success": True, "token": result.data["token"]},
                status=status.HTTP_200_OK,
            )
        else:
            http_status = status.HTTP_401_UNAUTHORIZED
            if result.error.endswith("required."):
                http_status = status.HTTP_400_BAD_REQUEST  # Bad Request

            return Response(
                {"success": False, "error": result.error}, status=http_status
            )


class LogoutController(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):

        result: AuthResult = LogoutUserUseCase.execute(request)

        if result.is_success():
            return Response({"success": True}, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response(
                {"success": False, "error": result.error},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class GetCurrentUserController(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        result: AuthResult = GetCurrentUserUseCase.execute(request)

        if result.is_success():
            return Response(
                {"success": True, "user": result.data["user"]},
                status=status.HTTP_200_OK,
            )
        else:
            return Response(
                {"success": False, "error": result.error},
                status=status.HTTP_401_UNAUTHORIZED,
            )

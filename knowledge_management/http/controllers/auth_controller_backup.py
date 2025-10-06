from django.contrib.auth import authenticate
from django.db import IntegrityError
from rest_framework import permissions, status
from rest_framework.authtoken.admin import User
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView


class RegisterController(APIView):

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        email = request.data.get('email')

        if not username or not password or not email:
            return Response({"success": False, "error": request.data.get('password')},
                            status=status.HTTP_400_BAD_REQUEST)

        try:
            user = User.objects.create_user(username=username, password=password,email=email)
            token, _ = Token.objects.get_or_create(user=user)

            return Response({"success": True, "token": token.key},
                            status=status.HTTP_201_CREATED)
        except IntegrityError:
            return Response({"success": False, "error": "Username already exists."}, status=status.HTTP_409_CONFLICT)


class LoginController(APIView):

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(username=username, password=password)

        if user:
            token, _ = Token.objects.get_or_create(user=user)
            return Response({"success": True, "token": token.key}, status=status.HTTP_200_OK)
        else:
            return Response({"success": False, "error": "Invalid credentials."}, status=status.HTTP_401_UNAUTHORIZED)

class LogoutController(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        request.user.auth_token.delete()
        return Response({"success": True}, status=status.HTTP_200_OK)

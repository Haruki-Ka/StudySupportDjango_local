from django.http import JsonResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status # HTTPステータスコードを使うためにインポート
from rest_framework.permissions import AllowAny # これを追加
from .serializers import UserRegistrationSerializer

class UserProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            "message": "Authentication successful! You are logged in.",
            "username": request.user.username,
            "email": request.user.email,
            "user_id": request.user.id
        })


class UserRegistrationView(APIView):
    # 誰でもアクセスを許可する（ログイン不要）
    permission_classes = [AllowAny]

    def post(self, request):
        # シリアライザーにPOSTされたデータを渡す
        serializer = UserRegistrationSerializer(data=request.data)

        # データが有効かどうかを検証
        if serializer.is_valid():
            # 有効であればユーザーを保存
            user = serializer.save()

            # 保存に成功したら、ユーザー情報（パスワード除く）を返却
            return Response(
                {"message": "User registered successfully.",
                 "user_id": user.id,
                 "username": user.username},
                status=status.HTTP_201_CREATED  # 201 Created を返す
            )

        # 検証に失敗した場合、エラーメッセージを返却
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

def hello(request):
    return JsonResponse({'message': 'こんにちは、Djangoからです！'})

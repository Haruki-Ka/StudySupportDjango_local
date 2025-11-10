from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from ..usecases.list_user_usecase import UserListUseCase
from ..resources.user_list_resource import UserListResource


class UserListController(APIView):

    def get(self, request):
        try:

            # ユースケース実行
            usecase = UserListUseCase()
            users = usecase.execute()

            # レスポンス整形
            resource = UserListResource()
            response = resource.parse_response(users)

            return Response(response, status=status.HTTP_200_OK)

        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import Http404
from ..resources.get_detail_resource import GetDetailResource
from ..usecases.get_detail_usecase import GetDetailUseCase


class GetDetailController(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, post_id):
        try:
            # ユースケースを実行
            usecase = GetDetailUseCase()
            post_detail = usecase.execute(post_id)

            # レスポンスを返す
            resource = GetDetailResource()
            response = resource.parse_response(post_detail)

            return Response(response, status=status.HTTP_200_OK)
        except Http404 as e:
            return Response({"error": str(e)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

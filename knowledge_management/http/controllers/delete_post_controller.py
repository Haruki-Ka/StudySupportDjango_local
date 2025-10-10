from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from knowledge_management.http.usecases.delete_post_usecase import DeletePostUseCase


class DeletePostController(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, post_id):
        try:
            usecase = DeletePostUseCase()
            deleted_count = usecase.execute(post_id)

            return Response(
                {
                    "success": True,
                    "deleted_count": deleted_count,
                    "message": f"{deleted_count} 件の投稿を削除しました。",
                },
                status=status.HTTP_200_OK,
            )

        except ValueError as ve:
            return Response(
                {"success": False, "error": str(ve)},
                status=status.HTTP_404_NOT_FOUND,
            )

        except Exception as e:
            return Response(
                {"success": False, "error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from ..resources.update_post_resource import UpdatePostResource
from ..usecases.update_post_usecase import UpdatePostUseCase


class UpdatePostController(APIView):
    permission_classes = [IsAuthenticated]

    def put(self, request, post_id):
        return self._update_post(request, post_id)

    def patch(self, request, post_id):
        return self._update_post(request, post_id)

    def _update_post(self, request, post_id):
        try:
            usecase = UpdatePostUseCase()
            updated_post = usecase.execute(
                post_id=post_id,
                title=request.data.get("title"),
                content=request.data.get("content"),
                tags=request.data.get("tags"),
            )

            resource = UpdatePostResource()
            response_data = resource.parse_response(updated_post)

            return Response({"response": response_data}, status=status.HTTP_200_OK)

        except ValueError as ve:
            return Response({"error": str(ve)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

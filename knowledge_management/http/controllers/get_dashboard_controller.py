from knowledge_management.http.usecases.get_dashboard_usecase import GetDashboardUseCase
from knowledge_management.http.requests.get_dashboard_serializer import (
    GetDashboardSerializer,
)
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class GetDashboardController(APIView):
    def get(self, request):
        if not request.user.is_staff:
            return Response(
                {
                    "error": "Permission denied",
                    "detail": "Staff privileges required to access dashboard",
                },
                status=status.HTTP_403_FORBIDDEN,
            )

        serializer = GetDashboardSerializer(data=request.GET)
        if not serializer.is_valid():
            return Response(
                {"error": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST,
            )

        validated_data = serializer.validated_data
        start_date = validated_data["start_date"]
        end_date = validated_data["end_date"]

        usecase = GetDashboardUseCase()
        try:
            dashboard_data = usecase.execute(
                start_date=start_date, end_date=end_date, user_id=request.user.id
            )
            return Response(dashboard_data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

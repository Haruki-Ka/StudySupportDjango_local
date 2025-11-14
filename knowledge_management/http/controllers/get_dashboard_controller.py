from dataclasses import asdict
import logging

from knowledge_management.http.usecases.get_dashboard_usecase import GetDashboardUseCase
from knowledge_management.http.requests.get_dashboard_serializer import (
    GetDashboardSerializer,
)
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

logger = logging.getLogger(__name__)


class GetDashboardController(APIView):
    def get(self, request):
        if not request.user.is_staff:
            return Response(
                {
                    "success": False,
                    "error": "Permission denied",
                    "detail": "Staff privileges required to access dashboard",
                },
                status=status.HTTP_403_FORBIDDEN,
            )

        serializer = GetDashboardSerializer(data=request.GET)
        if not serializer.is_valid():
            return Response(
                {"success": False, "error": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST,
            )

        validated_data = serializer.validated_data
        start_date = validated_data["start_date"]
        end_date = validated_data["end_date"]

        usecase = GetDashboardUseCase()
        result = usecase.execute(
            start_date=start_date, end_date=end_date, user_id=request.user.id
        )

        if result.is_success():
            dashboard_payload = {
                "period": asdict(result.period) if result.period else None,
                "user": asdict(result.user) if result.user else None,
                "daily_stats": [asdict(ds) for ds in result.daily_stats],
                "total_stats": (
                    asdict(result.total_stats) if result.total_stats else None
                ),
            }
            return Response(
                {"success": True, "dashboard": dashboard_payload},
                status=status.HTTP_200_OK,
            )
        else:
            return Response(
                {"success": False, "error": result.error},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

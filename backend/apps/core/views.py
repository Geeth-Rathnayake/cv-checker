"""Core API endpoints including system liveness health check."""

from django.db import OperationalError, connection
from drf_spectacular.utils import OpenApiResponse, extend_schema
from rest_framework import serializers, status
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView


class HealthCheckResponseSerializer(serializers.Serializer):
    """Schema serializer for health check response."""

    status = serializers.CharField()
    service = serializers.CharField()
    phase = serializers.CharField()
    database = serializers.CharField()


class HealthCheckView(APIView):
    """Public liveness endpoint reporting backend API and database status."""

    permission_classes = [AllowAny]
    authentication_classes = []

    @extend_schema(
        summary="Backend API health check",
        responses={200: OpenApiResponse(response=HealthCheckResponseSerializer)},
    )
    def get(self, request: Request) -> Response:
        """Return API liveness and database connectivity status."""
        db_status = "unavailable"
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1;")
                cursor.fetchone()
            db_status = "connected"
        except OperationalError:
            db_status = "unavailable"

        payload = {
            "status": "ok",
            "service": "ats-backend",
            "phase": "01",
            "database": db_status,
        }
        return Response(payload, status=status.HTTP_200_OK)

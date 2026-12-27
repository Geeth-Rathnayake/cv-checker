"""Phase 01 foundational tests for backend configuration, security, and core endpoints."""

from django.conf import settings
from django.contrib.auth import get_user_model
from django.db import OperationalError, connection
from django.test import override_settings
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

from apps.core.tasks import ping_worker


def test_custom_user_model_configured() -> None:
    """Verify the minimal custom User model is active before domain modeling."""
    user_model = get_user_model()
    assert user_model._meta.label == "accounts.User"


def test_argon2_primary_password_hasher() -> None:
    """Verify Argon2 is configured as the primary password hasher."""
    assert settings.PASSWORD_HASHERS[0] == "django.contrib.auth.hashers.Argon2PasswordHasher"


def test_private_storage_outside_static_root() -> None:
    """Ensure private CV storage is separated from public static files."""
    assert settings.PRIVATE_STORAGE_ROOT != settings.STATIC_ROOT
    assert settings.STATIC_ROOT not in settings.PRIVATE_STORAGE_ROOT.parents


def test_health_check_endpoint_reports_unavailable_db(monkeypatch) -> None:
    """Verify GET /api/v1/health/ returns 200 OK and degrades gracefully if DB is offline."""

    def _raise_operational_error():
        raise OperationalError("simulated offline database")

    monkeypatch.setattr(connection, "cursor", _raise_operational_error)
    client = APIClient()
    response = client.get(reverse("health-check"))
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {
        "status": "ok",
        "service": "ats-backend",
        "phase": "01",
        "database": "unavailable",
    }


@override_settings(CELERY_TASK_ALWAYS_EAGER=True, CELERY_TASK_EAGER_PROPAGATES=True)
def test_celery_ping_task_logic() -> None:
    """Verify Celery task definition executes cleanly in eager unit test mode."""
    result = ping_worker.delay("phase01")
    assert result.get() == {"status": "ok", "echo": "phase01"}

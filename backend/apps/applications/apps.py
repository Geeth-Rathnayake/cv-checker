"""AppConfig for applications."""

from django.apps import AppConfig


class ApplicationsConfig(AppConfig):
    """Configuration for the applications application."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.applications"

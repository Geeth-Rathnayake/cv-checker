"""AppConfig for interviews."""

from django.apps import AppConfig


class InterviewsConfig(AppConfig):
    """Configuration for the interviews application."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.interviews"

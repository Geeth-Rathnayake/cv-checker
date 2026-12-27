"""AppConfig for candidates."""

from django.apps import AppConfig


class CandidatesConfig(AppConfig):
    """Configuration for the candidates application."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.candidates"

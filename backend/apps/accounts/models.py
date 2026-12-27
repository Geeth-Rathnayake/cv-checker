"""Minimal custom User model created prior to initial migrations.

Detailed HR and Applicant role hierarchies will be finalized in Phase 02.
"""

from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """Custom user model reserving extension points for Phase 02."""

    class Meta:
        db_table = "accounts_user"
        verbose_name = "user"
        verbose_name_plural = "users"

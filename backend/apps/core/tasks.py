"""Background test tasks for verifying Celery + Redis worker connectivity."""

from celery import shared_task


@shared_task(name="apps.core.tasks.ping_worker")
def ping_worker(payload: str = "pong") -> dict[str, str]:
    """Simple test task verifying background worker execution."""
    return {"status": "ok", "echo": payload}

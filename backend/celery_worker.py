from celery import Celery

celery = Celery(
    "vulnscan",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0",
    include=["app.workers.tasks"]
)

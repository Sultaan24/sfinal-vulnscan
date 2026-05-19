from celery import Celery

from app.scanner.scan import run_scan

celery = Celery(
    "worker",

    broker="redis://localhost:6379/0",

    backend="redis://localhost:6379/0"
)


@celery.task
def run_scan_task(url):

    return run_scan(url)

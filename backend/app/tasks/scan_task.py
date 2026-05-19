from app.workers.celery_app import celery
import time
import random

@celery.task
def run_scan_task(url):

    time.sleep(5)

    score = random.randint(70, 95)

    return {
        "url": url,
        "score": score,
        "ssl": {
            "status": "Valid SSL",
            "issuer": "Google Trust Services",
            "days_left": 64
        },
        "technology": {
            "server": "gws",
            "framework": "React"
        },
        "results": [
            {
                "name": "Missing HSTS Header",
                "severity": "danger"
            },
            {
                "name": "Clickjacking Protection Enabled",
                "severity": "success"
            },
            {
                "name": "Missing CSP Header",
                "severity": "warning"
            }
        ]
    }

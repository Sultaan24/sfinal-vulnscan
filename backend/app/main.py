from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from celery.result import AsyncResult

from app.celery_worker import (
    celery,
    run_scan_task
)

app = FastAPI()

# CORS

app.add_middleware(
    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)

# HOME

@app.get("/")
def home():

    return {
        "message": "VulnScan Lite API Running"
    }

# START SCAN

@app.post("/scan")
def scan(data: dict):

    url = data.get("url")

    if not url:

        return {
            "error": "URL required"
        }

    task = run_scan_task.delay(url)

    return {

        "task_id": task.id,

        "status": "queued"
    }

# SCAN STATUS

@app.get("/scan-status/{task_id}")
def scan_status(task_id: str):

    task = AsyncResult(
        task_id,
        app=celery
    )

    if task.state == "PENDING":

        return {
            "status": "PENDING"
        }

    elif task.state == "SUCCESS":

        return {

            "status": "SUCCESS",

            "result": task.result
        }

    elif task.state == "FAILURE":

        return {

            "status": "FAILURE"
        }

    return {
        "status": task.state
    }

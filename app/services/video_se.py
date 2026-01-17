from celery.result import AsyncResult
import uuid
from app.celery_app import celery_app
from app.schemas.task import TaskResponse, TaskRequests
from app.tasks import download_video

async def add_task(task_request: TaskRequests):
    compression = task_request.compression
    format = 'bestvideo[height<=480]+bestaudio/best[height<=480]' if compression else 'bestvideo+bestaudio/best'

    if 'http' not in task_request.url:
        raise 

    task = download_video.delay(task_request.url, uuid.uuid4(), format)
    return TaskResponse(id=task.id, status='proccessing')

async def get_response(task_id: str):
    res = AsyncResult(task_id, app=celery_app)

    if res.ready():
        response = res.result
        return TaskResponse(**response)
    
    return TaskResponse(status='proccessing')
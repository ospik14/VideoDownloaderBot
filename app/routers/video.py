from fastapi import APIRouter
from app.schemas.task import TaskRequests
from app.services.video_se import get_response, add_task

router = APIRouter(
    prefix='/video',
    tags=['video']
)

@router.post('/download')
async def download(task_request: TaskRequests):
    return await add_task(task_request)

@router.get('/status/{task_id}')
async def get_status(task_id: str):
    return await get_response(task_id)
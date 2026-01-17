import asyncio
from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.core.config import MEDIA_PATH
from app.services.cleaner import FileCleaner
from app.routers import video

clean_service = FileCleaner(
    folder_path=MEDIA_PATH,
    inteval=300,
    max_age=600
)

@asynccontextmanager
async def lifespan(app: FastAPI):

    cleaner_task = asyncio.create_task(clean_service.clean_loop())
    yield

    cleaner_task.cancel()
    try:
        await cleaner_task
    except asyncio.CancelledError:
        pass

app = FastAPI(lifespan=lifespan)

app.mount('/downloads', StaticFiles(directory=MEDIA_PATH), name='media')
app.include_router(router=video.router)

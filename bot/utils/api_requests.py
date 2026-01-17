import asyncio
import os
from pathlib import Path
import aiohttp


API_URL = os.getenv('API_URL', 'http://localhost:8000')
BASE_DIR = f'{Path(__file__).resolve().parent.parent.parent}'


class ServerConnectionError(Exception):
    pass

class VideoError(Exception):
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message 
        
class TimeError(Exception):
    pass

async def create_task(url: str, is_compressed: bool):
    async with aiohttp.ClientSession() as session:
        try:
            async with session.post(f'{API_URL}/video/download', json={'url': url, 'compression': is_compressed}) as resp:
                data = await resp.json()
                task_id = data.get('id')
        except Exception as e:
            raise ServerConnectionError
        
        for _ in range(30):
            await asyncio.sleep(2)
            
            async with session.get(f'{API_URL}/video/status/{task_id}') as resp:
                data = await resp.json()

            status = data.get('status')

            if status == 'success':
                return f'{BASE_DIR}/{data.get("file_path")}'
                    
            elif status == "error":
                raise VideoError(message=f"❌ Помилка: {data.get('message')}")
            
        raise TimeError
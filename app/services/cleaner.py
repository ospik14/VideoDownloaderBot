import asyncio
import time
from pathlib import Path


class FileCleaner:
    def __init__(self, folder_path: str, inteval: int = 300, max_age: int = 600):
        self.folder = Path(folder_path)
        self.interval = inteval
        self.max_age = max_age
        self.is_running = False

    async def clean_loop(self):
        self.is_running = True

        while(self.is_running):
            try:
                self._clean()
            except Exception as e:
                print(f"Cleaner Error: {e}")

            try:
                await asyncio.sleep(self.interval)
            except asyncio.CancelledError:
                break

    def _clean(self):

        current_time = time.time()

        for file in self.folder.iterdir():
            if file.is_file():
                if current_time - file.stat().st_mtime > self.max_age:
                    try:
                        file.unlink()
                    except Exception as e:
                        print(f"Failed to delete {file}: {e}")
    
import os
from pathlib import Path
import asyncio
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
from bot.handlers.handlers import router


BASE_DIR = f'{Path(__file__).resolve().parent.parent}'
env_path = f'{BASE_DIR}/.env'

load_dotenv(dotenv_path=env_path)

TOKEN = os.getenv('BOT_TOKEN')

bot = Bot(token=TOKEN)
dp = Dispatcher()

dp.include_router(router)

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
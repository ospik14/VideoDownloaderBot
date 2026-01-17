# 📹 Ultimate Video Downloader Bot

**Async Microservice Architecture | Python 3.11 | Docker**

Телеграм-бот для завантаження відео з **TikTok, YouTube, Instagram** без водяних знаків.
Проект побудований на мікросервісній архітектурі з використанням черг задач, що дозволяє обробляти "важкі" відео без блокування основного інтерфейсу.

---

## 🔥 Ключові можливості

* **Мультиплатформеність:** Підтримка TikTok, YouTube (Video/Shorts), Instagram (Reels).
* **Вибір якості:** Користувач сам обирає: максимальна якість (4K/1080p) або стиснення (для економії трафіку).
* **Smart Download:**
    * Файли < 50 МБ надсилаються прямо в чат.
    * Файли > 50 МБ надаються через пряме посилання на локальний сервер (обхід лімітів Telegram).
* **Автоматичне очищення:** Система сама видаляє завантажені файли через заданий час, щоб не забивати диск.

---

## 🛠 Технічний стек

Проект розділений на 3 незалежні сервіси, запаковані в Docker:

* 🤖 **Bot Service:** `Python` + `Aiogram 3` (FSM, Inline Keyboards).
* 🔌 **API Service:** `FastAPI` (приймає задачі, роздає статику).
* 👷‍♂️ **Worker Service:** `Celery` + `Redis` (асинхронне завантаження відео через `yt-dlp`).
* 🐳 **Infrastructure:** `Docker` + `Docker Compose`.

---

## 🏗 Архітектура

1.  **Bot:** Отримує посилання -> Валідує -> Відправляє запит на API.
2.  **API:** Створює задачу в Celery і повертає ID.
3.  **Celery Worker:** Завантажує відео, обробляє формат (ffmpeg), зберігає на диск.
4.  **Bot:** Опитує API або отримує вебхук (опціонально) і віддає файл користувачу.

---

## 🚀 Як запустити проект

### 1. Клонування репозиторію
```bash
git clone [https://github.com/ospik14/VideoDownloaderBot.git](https://github.com/ospik14/VideoDownloaderBot.git)
cd VideoDownloaderBot

2. Налаштування змінних оточення

Створіть файл .env у корені проекту і заповніть його:

# Telegram Bot
BOT_TOKEN=your_telegram_bot_token_here

# Services Configuration
REDIS_URL = 'redis://redis:6379/0'
API_URL = '//api:8000'
NGROK_URL = 'you_ngrok_url'


3. Запуск через Docker Compose

Вся магія однією командою:
```bash

docker-compose up --build -d

Після цього бот почне відповідати, а API буде доступне за адресою http://localhost:8000.



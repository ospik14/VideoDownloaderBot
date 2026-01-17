from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError
from app.celery_app import celery_app
from app.core.config import MEDIA_PATH

@celery_app.task()
def download_video(url: str, file_id: str, format: str):

    options = {
        'format': format,     
        'merge_output_format': 'mp4',
        'outtmpl': f'{MEDIA_PATH}/{file_id}',
        'noplaylist': True,
        'quiet': True
    }

    try:
        with YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=False)
            if info.get('duration') > 3600:
                return {'status': 'error', 'message': 'Відео занадто довге!'}
            ydl.download(url)
            
        return {'status': 'success', 'file_path': f'downloads/{file_id}.mp4'}
    
    except DownloadError as e:
        error_text = str(e)
        user_message = 'Помилка завантаження, з відео щось не так...'
        if 'tiktok' in url and ('Video not available' or '403'):
            user_message = 'TikTok оновив алгоритми захисту. Скачування тимчасово не працює.'
        
        return {'status': 'error', 'message': user_message}
    

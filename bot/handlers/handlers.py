import os
from aiogram.filters import CommandStart
from aiogram import types, F, Router
from aiogram.fsm.context import FSMContext
from bot.utils.api_requests import create_task, API_URL, ServerConnectionError, VideoError, TimeError
from bot.states import DownloadState
from bot.keyboards.inline import get_quality_keyboard


router = Router()

@router.message(CommandStart())
async def start_cmd(message: types.Message):
    await message.answer('Привіт! Кидай посилання на TikTok, YouTube або іншу платформу')

@router.message(F.text.contains('http'))
async def handle_url(message: types.Message, state: FSMContext):
    

    await state.update_data(url=message.text)
    await state.set_state(DownloadState.waiting_for_choice)

    await message.answer(
        "📹 Яку якість завантажити?",
        reply_markup=get_quality_keyboard()
    )
    

@router.callback_query(F.data.startswith('quality_'))
async def process_quality_choice(callback: types.CallbackQuery, state: FSMContext):
    await callback.answer()

    data = await state.get_data()
    url = data.get('url')

    if not url:
        await callback.message.edit_text("⏳ Час вичерпано. Надішліть посилання ще раз.")
        return
    
    is_compressed = (callback.data == 'quality_compressed')

    status_text = "📱 Качаю стиснуте..." if is_compressed else "💎 Качаю оригінал..."
    msg = await callback.message.edit_text(status_text)

    try:
        video_path = await create_task(url, is_compressed)
    except ServerConnectionError:
        await msg.edit_text(f"Помилка з'єднання з сервером")
        return
    except VideoError as e:
        await msg.edit_text(e.message)
        return
    except TimeError:
        await msg.edit_text("Час очікування вичерпано. Спробуйте пізніше.")
    

    try:
        file_size = os.path.getsize(video_path)
        limit_mb = 50 * 1024 * 1024

        if file_size < limit_mb:
            video_file = types.FSInputFile(video_path)
            await callback.message.answer_video(video_file, caption = 'Ваше відео! 🎬')
        else:
            filename = os.path.basename(video_path)
            download_link = f'https://desinential-epidermal-eveline.ngrok-free.dev/downloads/{filename}'
            await callback.message.answer(
                f"📂 <b>Файл завеликий для Telegram ({file_size // 1024 // 1024} МБ).</b>\n\n"
                f"🔗 Ви можете завантажити його за \n<a href=\"{download_link}\">посиланням</a>",
                parse_mode="HTML",
                disable_web_page_preview=True
            )
        await msg.delete()
    except Exception as e:
        await msg.edit_text(f"Файл скачався, але я не можу його відправити: {e}")

    finally:
        await state.clear()
    
        
    

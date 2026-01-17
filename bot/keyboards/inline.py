from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def get_quality_keyboard():

    btn_compressed = InlineKeyboardButton(
        text="📱 Стиснуте (швидко)", 
        callback_data="quality_compressed"
    )
    btn_original = InlineKeyboardButton(
        text="💎 Оригінал (довше)", 
        callback_data="quality_original"
    )

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn_compressed],
            [btn_original]
        ]
    )
    return keyboard
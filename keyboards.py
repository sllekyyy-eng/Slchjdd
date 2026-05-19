
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🧬 Профиль"), KeyboardButton(text="🌑 Охота")],
        [KeyboardButton(text="⚔️ PvP"), KeyboardButton(text="🏛 Клан")],
        [KeyboardButton(text="🎒 Инвентарь")]
    ],
    resize_keyboard=True
)

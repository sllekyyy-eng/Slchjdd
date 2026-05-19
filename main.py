
import asyncio
import random

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message

from config import BOT_TOKEN, ADMIN_ID
from database import *
from keyboards import menu

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: Message):
    await create_player(
        message.from_user.id,
        message.from_user.username or "unknown"
    )

    await message.answer(
        "🌑 Добро пожаловать в BLOOM OF DARK",
        reply_markup=menu
    )

@dp.message(Command("profile"))
@dp.message(F.text == "🧬 Профиль")
async def profile(message: Message):
    player = await get_player(message.from_user.id)

    if not player:
        return await message.answer("Игрок не найден.")

    text = f'''
🧬 PROFILE

👤 @{player[1]}
🏛 Фракция: {player[2]}

⭐ Уровень: {player[3]}
📚 EXP: {player[4]}

💰 Монеты: {player[5]}
❤️ HP: {player[6]}
⚡ Энергия: {player[7]}
'''

    await message.answer(text)

@dp.message(Command("hunt"))
@dp.message(F.text == "🌑 Охота")
async def hunt(message: Message):
    coins = random.randint(10, 50)
    exp = random.randint(5, 20)

    events = [
        "Ты нашел артефакт.",
        "Ты победил зараженного.",
        "Ты пережил нападение теней.",
        "ROOT наблюдает за тобой."
    ]

    await reward(message.from_user.id, coins, exp)

    await message.answer(
        f"🌑 ОХОТА\n\n"
        f"{random.choice(events)}\n\n"
        f"+{coins} монет\n"
        f"+{exp} EXP"
    )

@dp.message(Command("admin"))
async def admin(message: Message):
    if message.from_user.id != ADMIN_ID:
        return

    await message.answer(
        "👑 ADMIN PANEL\n"
        "/stats\n"
        "/event\n"
        "/give"
    )

async def main():
    await init_db()
    print("BLOOM OF DARK STARTED")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

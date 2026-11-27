
import asyncio
from getpass import getpass
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import (
    FSInputFile,
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    WebAppInfo
)

dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🌐 Открыть eSIMur",
                    web_app=WebAppInfo(
                        url="https://murik313.github.io/eSIMur-mini-app/"
                    )
                )
            ]
        ]
    )

    await message.answer_photo(
        photo=FSInputFile("welcome.jpg"),
        caption=(
            "👋 Добро пожаловать в eSIMur!\n\n"
            "🌍 Мобильный интернет для путешествий.\n"
            "📱 Без физической SIM-карты.\n\n"
            "Нажмите кнопку ниже, чтобы открыть магазин."
        ),
        reply_markup=keyboard
    )


async def main():
    bot = Bot(token=getpass("Введите токен бота: "))
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
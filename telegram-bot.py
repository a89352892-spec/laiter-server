import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command

BOT_TOKEN = "8608579686:AAFY88tzI2hPu2Q06GIAktgTdBrNu5pMOa4"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="VPN", callback_data="vpn_menu")]
        ]
    )
    await message.answer("Выбери опцию:", reply_markup=keyboard)

@dp.callback_query(lambda c: c.data == "vpn_menu")
async def vpn_menu_handler(callback: types.CallbackQuery):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Бесплатный VPN", callback_data="free_vpn")],
            [InlineKeyboardButton(text="Назад", callback_data="back_main")]
        ]
    )
    await callback.message.edit_text("Выбери тип VPN:", reply_markup=keyboard)

@dp.callback_query(lambda c: c.data == "free_vpn")
async def free_vpn_handler(callback: types.CallbackQuery):
    link = "https://raw.githubusercontent.com/igareck/vpn-configs-for-russia/refs/heads/main/BLACK_VLESS_RUS_mobile.txt"
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Скачать конфиг", url=link)],
            [InlineKeyboardButton(text="Назад", callback_data="vpn_menu")]
        ]
    )
    await callback.message.edit_text("Вот бесплатный VPN конфиг:", reply_markup=keyboard)

@dp.callback_query(lambda c: c.data == "back_main")
async def back_handler(callback: types.CallbackQuery):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="VPN", callback_data="vpn_menu")]
        ]
    )
    await callback.message.edit_text("Главное меню:", reply_markup=keyboard)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
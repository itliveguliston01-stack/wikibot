import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import wikipedia

# 🔑 Bot tokenini shu yerga yoz
API_TOKEN = "8417055358:AAGAL0CWPrzpMd_sdDCTXRd72BAkMNHPL3s"

# Botni ishga tushirish uchun kerakli obyektlar
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# 3 tilda ishlash
languages = {
    "uz": "O'zbekcha",
    "ru": "Русский",
    "en": "English"
}

# Har foydalanuvchi uchun tanlangan tilni saqlaymiz
user_lang = {}

# /start buyrug‘i
@dp.message(Command("start"))
async def start(message: types.Message):
    keyboard = types.ReplyKeyboardMarkup(
        keyboard=[
            [types.KeyboardButton(text="O'zbekcha (uz)")],
            [types.KeyboardButton(text="Русский (ru)")],
            [types.KeyboardButton(text="English (en)")]
        ],
        resize_keyboard=True
    )
    await message.answer(
        "Tilni tanlang / Choose language / Выберите язык:",
        reply_markup=keyboard
    )

# Til tanlash qismi
@dp.message(lambda msg: any(code in msg.text for code in languages.keys()))
async def set_language(message: types.Message):
    for code, name in languages.items():
        if code in message.text:
            user_lang[message.from_user.id] = code
            wikipedia.set_lang(code)
            if code == "uz":
                await message.answer("Endi siz O'zbek tilida izlay olasiz. So'rov yuboring:")
            elif code == "ru":
                await message.answer("Теперь вы можете искать на русском. Введите запрос:")
            else:
                await message.answer("You can now search in English. Type your query:")
            break

# Foydalanuvchi so‘rov yuborganda
@dp.message()
async def search(message: types.Message):
    lang = user_lang.get(message.from_user.id, "uz")
    wikipedia.set_lang(lang)
    try:
        result = wikipedia.summary(message.text, sentences=3)
        await message.answer(result)
    except Exception:
        if lang == "uz":
            await message.answer("Kechirasiz, bu mavzu topilmadi 😔")
        elif lang == "ru":
            await message.answer("Извините, ничего не найдено 😔")
        else:
            await message.answer("Sorry, nothing found 😔")

# Asosiy ishga tushirish funksiyasi
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

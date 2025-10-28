import asyncio
import logging
import wikipedia
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram import F

API_TOKEN = '8296380772:AAF3_Ku326V9iZYGaSNbJtww_aGIJBCtg70'
wikipedia.set_lang('uz')

# Logging sozlamasi
logging.basicConfig(level=logging.INFO)

# Bot va Dispatcher yaratamiz
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# /start komandasi uchun
@dp.message(CommandStart())
async def send_welcome(message: types.Message):
    await message.answer(
        "📚 *Wikipediya Botiga Xush Kelibsiz!*\n"
        "Menga biror so‘z yuboring, men sizga uning izohini topaman.",
        parse_mode="Markdown"
    )

# Boshqa xabarlar uchun
@dp.message(F.text)
async def sendWiki(message: types.Message):
    try:
        respond = wikipedia.summary(message.text)
        await message.answer(respond)
    except:
        await message.answer("❌ Bu mavzuga oid maqola topilmadi.")

async def main():
    # 🔧 Avval webhook'ni tozalaymiz (shunda conflict bo'lmaydi)
    await bot.delete_webhook(drop_pending_updates=True)

    print("🚀 Bot ishga tushdi! Endi Telegram’da /start yozib ko‘r.")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

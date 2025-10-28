from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# Bosqichlarni aniqlovchi dict
user_data = {}

# Start komandasi
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("CHSB", callback_data='select_chsb')],
        [InlineKeyboardButton("BSB", callback_data='select_bsb')]
    ]
    await update.message.reply_text("Iltimos bo'limni tanlang:", reply_markup=InlineKeyboardMarkup(keyboard))

# Callback handler
async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id

    # Bo'lim tanlandi (CHSB yoki BSB)
    if query.data in ['select_chsb', 'select_bsb']:
        user_data[user_id] = {'type': query.data}

        keyboard = [
            [InlineKeyboardButton(str(sinf), callback_data=f'class_{sinf}') for sinf in range(5, 8)],
            [InlineKeyboardButton(str(sinf), callback_data=f'class_{sinf}') for sinf in range(8, 12)]
        ]
        await query.edit_message_text("Iltimos sinfni tanlang:", reply_markup=InlineKeyboardMarkup(keyboard))

    # Sinf tanlandi
    elif query.data.startswith('class_'):
        sinf = query.data.split('_')[1]
        selected_type = user_data.get(user_id, {}).get('type')

        if selected_type == 'select_chsb':
            url = "https://sor-soch.com"
        elif selected_type == 'select_bsb':
            url = "https://test-uz.ru"
        else:
            url = None

        if url:
            keyboard = [[InlineKeyboardButton("Saytga o'tish", url=url)]]
            await query.edit_message_text(
                f"{sinf}-sinf tanlandi.\nQuyidagi tugma orqali saytga o'ting:",
                reply_markup=InlineKeyboardMarkup(keyboard)
            )
        else:
            await query.edit_message_text("Xatolik yuz berdi. Iltimos /start buyrug'ini qayta yuboring.")

# Asosiy qism
if __name__ == '__main__':
    import os

    # Tokenni bu yerga qo'y
    TOKEN = "BOT_TOKENINGNI_BU_YERGA_QO'Y"

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler('start', start))
    app.add_handler(CallbackQueryHandler(handle_callback))

    print("Bot ishlayapti...")
    app.run_polling()

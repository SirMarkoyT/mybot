import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Updater, CommandHandler, CallbackQueryHandler, CallbackContext

TOKEN = os.getenv("8372216017:AAHOM3fXhZUb2-ubhtibium3Da5FHQhB3-Q")  # توکن از Environment Variable خونده میشه

def start(update: Update, context: CallbackContext):
    keyboard = [
        [InlineKeyboardButton("🎧 دوبله ۱", callback_data='dub1')],
        [InlineKeyboardButton("🎧 دوبله ۲", callback_data='dub2')],
        [InlineKeyboardButton("🎧 دوبله ۳", callback_data='dub3')],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    update.message.reply_text("سلام 👋\nاین لیست آثار ماست:", reply_markup=reply_markup)

def button(update: Update, context: CallbackContext):
    query = update.callback_query
    query.answer()
    if query.data == "dub1":
        query.edit_message_text("🎧 دوبله ۱: توضیحات این دوبله.")
    elif query.data == "dub2":
        query.edit_message_text("🎧 دوبله ۲: توضیحات این دوبله.")
    elif query.data == "dub3":
        query.edit_message_text("🎧 دوبله ۳: توضیحات این دوبله.")

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher
    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CallbackQueryHandler(button))
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()

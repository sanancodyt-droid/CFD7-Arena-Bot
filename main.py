from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
import os

BOT_TOKEN = os.getenv("8377050464:AAEp9BEdnZS5mlNWv4Q72m-4VRfzXiCM0BY")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🏪 فروشگاه", callback_data="shop")],
        [InlineKeyboardButton("💎 VIP", callback_data="vip")],
        [InlineKeyboardButton("⚔️ بازی", callback_data="game")],
        [InlineKeyboardButton("👥 دعوت", callback_data="invite")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "🎮 CFD7 ARENA\n💰 موجودی: 100 $\nلطفا یک گزینه انتخاب کنید:",
        reply_markup=reply_markup
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == "shop":
        await query.edit_message_text("🏪 فروشگاه\nمحصولات به زودی اضافه می‌شوند...")
    elif query.data == "vip":
        await query.edit_message_text("💎 بخش VIP\nمزایای ویژه به زودی...")
    elif query.data == "game":
        await query.edit_message_text("⚔️ بازی\nبه زودی فعال می‌شود...")
    elif query.data == "invite":
        await query.edit_message_text("👥 دعوت از دوستان\nلینک دعوت شما: ...")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.run_polling()

if name == "main":
    main()

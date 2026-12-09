import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters
import qrcode
from io import BytesIO

TOKEN = os . getenv ( "TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📝 Text QR", callback_data="text"), InlineKeyboardButton("🔗 Link QR", callback_data="link")],
        [InlineKeyboardButton("💸 UPI Payment QR", callback_data="upi"), InlineKeyboardButton("📶 WiFi QR", callback_data="wifi")]
    ]
    await update.message.reply_text("Namaste! 🙏 QR Maker Bot me swagat hai.\nKya banana hai?", reply_markup=InlineKeyboardMarkup(keyboard))

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    context.user_data['type'] = q.data
    msgs = {"text":"Apna Text bhejo", "link":"Apna Link bhejo, jaise https://youtube.com", "upi":"Apna UPI ID bhejo, jaise naam@paytm", "wifi":"WiFi aise bhejo: Naam,Password"}
    await q.message.reply_text(msgs.get(q.data, "Text bhejo"))

async def make_qr(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    typ = context.user_data.get('type','text')
    if typ == "upi":
        text = f"upi://pay?pa={text}&pn=QR Maker&cu=INR"
    img = qrcode.make(text)
    bio = BytesIO(); bio.name = "qr.png"; img.save(bio, "PNG"); bio.seek(0)
    await update.message.reply_photo(photo=bio, caption=f"✅ Tera QR Ban Gaya!\n👉 {text}")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, make_qr))
print("Bot Chal Gaya...")
app.run_polling()

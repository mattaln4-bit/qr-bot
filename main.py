 import os
from io import BytesIO
import qrcode
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hi! Mujhe koi bhi Text, Link, ya UPI ID bhejo, main turant uska QR Code bana dunga."
    )

async def make_qr(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    text = update.message.text.strip()
    if not text:
        return

    if len(text) > 1000:
        await update.message.reply_text("Text thoda lamba hai. Kripya 1000 characters se kam bhejein.")
        return

    if "@" in text and " " not in text and not text.startswith("http"):
        qr_payload = f"upi://pay?pa={text}&cu=INR"
        caption = f"UPI QR Code: {text}"
    else:
        qr_payload = text
        caption = f"Ye lo tumhara QR: {text[:100]}"

    qr = qrcode.QRCode(box_size=10, border=4)
    qr.add_data(qr_payload)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")

    bio = BytesIO()
    img.save(bio, format="PNG")
    bio.seek(0)

    await update.message.reply_photo(photo=bio, caption=caption)

def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN environment variable set nahi hai!")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, make_qr))
    print("Bot chal raha hai...")
    app.run_polling()

if __name__ == "__main__":
    main()

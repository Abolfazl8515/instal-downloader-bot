
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)
from urllib.parse import urlsplit
import os
from dotenv import load_dotenv
import asyncio
from services.instagram import getInfoPost,downloadVideo

load_dotenv()

TOKEN = os.getenv("TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "😁سلام! به ربات دانلود از اینستاگرام خوش امدید برای دانلود کافیه لینک ویدیوی اینستاگرام رو برام بفرستی"
    )
async def handle_message(update, context):

        user_url = update.message.text

        await update.message.reply_text("در حال دریافت ویدئو...")

        try:
            # Fetch Instagram information
            result = await asyncio.to_thread(
                getInfoPost,
                user_url
            )

            if not result:
                await update.message.reply_text("دریافت اطلاعات ناموفق بود.")
                return

            if not result["is_video"]:
                await update.message.reply_text("این پست ویدئویی نیست.")
                return

            # Download video
            file_path = await asyncio.to_thread(
                downloadVideo,
                result["media_url"],
                result["shortcode"]
            )
            file_size = os.path.getsize(file_path)
            size_mb = file_size / (1024 * 1024)

            if size_mb > 49:
                await update.message.reply_text(
                    f"حجم ویدئو {size_mb:.2f} مگابایت است و برای ارسال مستقیم بیش از حد بزرگ است."
                )
                return

            # Send video to Telegram
            with open(file_path, "rb") as video:
                await update.message.reply_video(
                    video=video,
                    caption="ویدئوی شما آماده است!"
                )

        except Exception as e:
            print(f"Error: {e}")
            await update.message.reply_text(
                "مشکلی در دریافت یا ارسال ویدئو رخ داد."
            )

        finally:
            if file_path and os.path.exists(file_path):
                os.remove(file_path)
                print(f"Deleted temporary file: {file_path}")


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )

    print("Bot is running...")

    app.run_polling()


if __name__ == "__main__":
    main()

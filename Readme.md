# 📥 Instagram Downloader Telegram Bot

A Telegram bot built with Python that allows users to download Instagram media by simply sending an Instagram post or Reel link.

The bot processes the provided URL, downloads the available media, and sends it directly back to the user through Telegram.

## ✨ Features

- 📎 **Instagram Link Support:** Receive Instagram post and Reel URLs.
- 🎬 **Video Download:** Download Instagram videos.
- 📤 **Telegram Integration:** Send downloaded media directly to Telegram users.
- 🗑️ **Automatic File Cleanup:** Remove temporary downloaded files from the server after sending them.
- ⚠️ **Error Handling:** Handle invalid URLs and download failures.

## 🛠️ Technologies

- **Python** – Main programming language.
- **python-telegram-bot** – Telegram Bot API integration.
- **Instaloader** – Instagram media extraction.
- **python-dotenv** – Environment variable management.

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd instagram-telegram-bot
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the root directory:

```env
BOT_TOKEN=your_telegram_bot_token
```

Replace `your_telegram_bot_token` with your actual Telegram bot token.

### 4. Run the Bot

```bash
python bot.py
```

## 📖 How to Use

1. Start a conversation with the Telegram bot.
2. Send `/start` to begin.
3. Copy an Instagram post or Reel URL.
4. Send the URL to the bot.
5. The bot downloads the available media and sends it back to you.

## ⚠️ Limitations

- Media availability depends on Instagram accessibility.
- Private or restricted content may not be accessible.
- Instagram may change its internal systems, which can affect media extraction.
- Telegram has file size and upload limitations.

## 🔒 Security

- Never commit your `.env` file or expose your Telegram bot token.
- Use environment variables for sensitive configuration.
- Temporary downloaded files should be deleted after processing.

## ☁️ Deployment

The bot can be deployed on a Python-compatible hosting service or VPS.

Make sure to:

- Install all dependencies.
- Configure the required environment variables.
- Set the startup command to `python bot.py`.
- Keep the bot process running.

## 📌 Disclaimer

This project is developed for educational and personal use.

Please respect Instagram's Terms of Service, content ownership, and copyright regulations. Only download and share content when you have the necessary permission.

## 👨‍💻 Author

**Abolfazl Boorboory**

- GitHub: [Abolfazl Boorboory](https://github.com/Abolfazl8515/)
- LinkedIn: [Abolfazl Boorboory](https://www.linkedin.com/in/abolfazl-boorboory/)

---

⭐ If you find this project useful, consider giving it a star!
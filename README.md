# ⚽ Telegram Football Bot (Render 24/7)
Bot Telegram tự động gửi kèo bóng đá hằng ngày.

## 🧩 Cấu hình cần thiết trên Render
- TELEGRAM_TOKEN = token bot của bạn
- CHAT_ID = ID nhóm Telegram muốn gửi
- FOOTBALL_API_KEY = key của bạn từ RapidAPI (API-Football)

## 🧱 Cách deploy
1. Fork repo này về GitHub của bạn
2. Trên Render → chọn **New + → Background Worker**
3. Chọn repo bạn vừa fork
4. Điền:
   - Name: football-bot
   - Language: Python
   - Start Command: `python main.py`
5. Trong phần Environment:
   - TELEGRAM_TOKEN = ...
   - CHAT_ID = ...
   - FOOTBALL_API_KEY = ...
6. Bấm **Deploy**

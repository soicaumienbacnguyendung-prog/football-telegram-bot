import requests
import time
import os
from datetime import datetime
from telegram import Bot

# Lấy biến môi trường từ Render
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
API_URL = "https://api-football-v1.p.rapidapi.com/v3/fixtures"  # API bóng đá ví dụ

HEADERS = {
    "x-rapidapi-key": os.getenv("FOOTBALL_API_KEY"),
    "x-rapidapi-host": "api-football-v1.p.rapidapi.com"
}

bot = Bot(token=TELEGRAM_TOKEN)

def get_today_fixtures():
    """Lấy danh sách trận đấu hôm nay."""
    today = datetime.utcnow().strftime("%Y-%m-%d")
    params = {"date": today, "league": "39", "season": "2024"}  # Premier League
    try:
        r = requests.get(API_URL, headers=HEADERS, params=params)
        data = r.json()
        fixtures = data.get("response", [])
        matches = []
        for f in fixtures:
            home = f["teams"]["home"]["name"]
            away = f["teams"]["away"]["name"]
            time_utc = f["fixture"]["date"]
            matches.append(f"{home} 🆚 {away} - {time_utc[11:16]} UTC")
        return matches
    except Exception as e:
        print("Lỗi lấy API:", e)
        return []

def send_matches():
    """Gửi tin nhắn kèo bóng đá vào Telegram."""
    matches = get_today_fixtures()
    if not matches:
        bot.send_message(chat_id=CHAT_ID, text="⚠️ Hôm nay chưa có trận đấu nào.")
        return

    text = "⚽ *Kèo bóng đá hôm nay:*\n\n" + "\n".join(matches)
    bot.send_message(chat_id=CHAT_ID, text=text, parse_mode="Markdown")

if __name__ == "__main__":
    while True:
        send_matches()
        print("Đã gửi kèo bóng đá 🕒", datetime.now())
        time.sleep(6 * 60 * 60)  # Gửi mỗi 6 tiếng

from flask import Flask
import requests
import os
import threading
import time

app = Flask(__name__)
BOT_TOKEN = os.environ.get("BOT_TOKEN")

def handle_message(chat_id, text):
    reply = f"أهلاً! 😊 رسالتك: {text}"
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": chat_id, "text": reply})

def run_bot():
    last_update = 0
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates"
    while True:
        try:
            r = requests.get(url, params={"offset": last_update + 1, "timeout": 30})
            for update in r.json().get("result", []):
                last_update = update["update_id"]
                msg = update.get("message")
                if msg and msg.get("text"):
                    handle_message(msg["chat"]["id"], msg["text"])
        except:
            pass
        time.sleep(1)

@app.route('/')
def home():
    return "Bot is running!"

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

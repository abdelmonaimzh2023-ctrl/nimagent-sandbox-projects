import os
import time
import requests

TOKEN = os.environ["TELEGRAM_BOT_TOKEN_1"]
BASE = f"https://api.telegram.org/bot{TOKEN}"

def get_updates(offset=None):
    params = {"timeout": 30, "allowed_updates": ["message"]}
    if offset:
        params["offset"] = offset
    r = requests.get(BASE + "/getUpdates", params=params, timeout=40)
    r.raise_for_status()
    return r.json().get("result", [])

def send_message(chat_id, text):
    r = requests.post(BASE + "/sendMessage", json={"chat_id": chat_id, "text": text}, timeout=20)
    r.raise_for_status()
    return r.json()

def main():
    print("Bot is running... Press Ctrl+C to stop.")
    offset = None
    while True:
        try:
            updates = get_updates(offset)
            for upd in updates:
                offset = upd["update_id"] + 1
                msg = upd.get("message", {})
                chat_id = msg.get("chat", {}).get("id")
                text = msg.get("text", "")
                if not chat_id:
                    continue
                reply = f"وصلت رسالتك: \"{text}\"\nأنا البوت البسيط الخاص بك ✅"
                send_message(chat_id, reply)
        except Exception as e:
            print("Error:", e)
            time.sleep(3)

if __name__ == "__main__":
    main()
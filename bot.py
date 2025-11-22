import requests
import time

# ==== BU YERGA O'Z TOKENLARINGIZNI QO'YASIZ ====
TELEGRAM_TOKEN = "8132006204:AAGsl9fWSPJY6Ha9T7U8iG0WUEWKy4Wa0fI"
GOOGLE_API_KEY = "AIzaSyAgiS7XZmqxFASCYXzx0MkTNuyLLFUcXew"
# ===============================================

TG_URL = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/"

def get_updates(offset=None):
    url = TG_URL + "getUpdates"
    params = {"offset": offset}
    return requests.get(url, params=params).json()

def send_photo(chat_id, photo_bytes):
    url = TG_URL + "sendPhoto"
    files = {"photo": ("image.png", photo_bytes)}
    data = {"chat_id": chat_id}
    requests.post(url, data=data, files=files)

def generate_image(prompt):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-lite-preview-02:generateImage?key={GOOGLE_API_KEY}"

    body = {
        "prompt": {"text": prompt},
        "imageFormat": "PNG"
    }

    r = requests.post(url, json=body)
    img_base64 = r.json()["images"][0]["imageBytes"]
    return requests.utils.unquote_to_bytes(img_base64)

def main():
    last_update_id = None

    while True:
        updates = get_updates(last_update_id)

        if "result" in updates and len(updates["result"]) > 0:
            for item in updates["result"]:
                last_update_id = item["update_id"] + 1
                message = item["message"]
                chat_id = message["chat"]["id"]
                text = message.get("text")

                if text:
                    try:
                        image = generate_image(text)
                        send_photo(chat_id, image)
                    except:
                        requests.post(TG_URL + "sendMessage", data={
                            "chat_id": chat_id,
                            "text": "❌ Xatolik yuz berdi, qayta urinib ko‘ring."
                        })

        time.sleep(1)

if __name__ == "__main__":
    main()

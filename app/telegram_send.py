import requests
import os

def send_video_to_telegram(bot_token: str, chat_id: str, video_path: str, caption: str = "") -> dict:
    url = f"https://api.telegram.org/bot{bot_token}/sendVideo"
    with open(video_path, "rb") as video_file:
        files = {"video": video_file}
        data = {"chat_id": chat_id, "caption": caption}
        response = requests.post(url, data=data, files=files)
    response.raise_for_status()
    return response.json()

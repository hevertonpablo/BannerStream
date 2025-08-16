import os
from app.telegram_send import send_video_to_telegram
import pytest

@pytest.mark.skip(reason="Evita envio real durante testes automatizados")
def test_send_video_to_telegram():
    bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = "469969520"
    video_path = "/tmp/test_final_video.mp4"
    if bot_token and os.path.exists(video_path):
        result = send_video_to_telegram(bot_token, chat_id, video_path, caption="Teste de envio")
        assert "ok" in result and result["ok"] is True

import os
from app.video_edit import overlay_image_on_video

# Para teste, use um vídeo pequeno e uma imagem gerada localmente

def test_overlay_image_on_video():
    video_path = "/tmp/test_video.mp4"
    image_path = "/tmp/test_headline.png"
    output_path = "/tmp/test_final_video.mp4"
    # Gere arquivos de teste ou mock
    # Aqui assume que já existem
    result = overlay_image_on_video(video_path, image_path, output_path, duration=5)
    assert os.path.exists(result)
    os.remove(result)

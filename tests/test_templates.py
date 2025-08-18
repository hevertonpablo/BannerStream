import os
import sys
import json
import pytest
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app.render import render_template_to_image
from app.video_edit import overlay_image_on_video

templates_dir = os.path.join(os.path.dirname(__file__), '../templates')
templates = [f for f in os.listdir(templates_dir) if f.endswith('.html')]

with open(os.path.join(os.path.dirname(__file__), '../docs/objeto_teste_canonico.json')) as f:
    base_obj = json.load(f)

@pytest.mark.parametrize('template_name', templates)
def test_template_render_and_video(template_name):
    obj = base_obj.copy()
    obj['template_name'] = template_name
    context = {
        'headline': obj['headline'],
        'product_info': obj['product_info']
    }
    image_path = f"/tmp/test_{template_name.replace('.html', '')}.png"
    video_path = f"/tmp/test_{template_name.replace('.html', '')}_video.mp4"
    # Renderiza imagem do template
    result_img = render_template_to_image(template_name, context, image_path)
    assert os.path.exists(result_img)
    # Sobrepõe imagem ao vídeo
    video_url = obj['product_info']['video_url']
    # Baixa vídeo de teste
    from app.download import download_video
    local_video = f"/tmp/test_{template_name.replace('.html', '')}_orig.mp4"
    download_video(video_url, local_video)
    result_video = overlay_image_on_video(local_video, result_img, video_path, duration=10)
    assert os.path.exists(result_video)
    # Opcional: validar que a imagem gerada contém headline e dados do produto
    # (pode ser feito com OCR ou inspeção manual)
    os.remove(result_img)
    os.remove(local_video)
    os.remove(result_video)

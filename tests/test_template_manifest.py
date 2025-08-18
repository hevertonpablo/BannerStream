import os
import sys
import json
import pytest
import time
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app.tasks import process_video_task

templates_dir = os.path.join(os.path.dirname(__file__), '../templates')
templates = [f for f in os.listdir(templates_dir) if f.endswith('.html')]

with open(os.path.join(os.path.dirname(__file__), '../docs/objeto_teste_canonico.json')) as f:
    base_obj = json.load(f)

@pytest.mark.parametrize('template_name', templates)
def test_template_render_and_manifest(template_name):
    obj = base_obj.copy()
    job_id = f"test_{int(time.time()*1000)}_{template_name.replace('.html','')}"
    obj['template_name'] = template_name
    obj['job_id'] = job_id
    # Dispara processamento via Celery
    result = process_video_task.delay(obj)
    result.get(timeout=120)  # Aguarda conclusão do job
    manifest_path = f"/tmp/manifest_{job_id}.json"
    assert os.path.exists(manifest_path)
    with open(manifest_path) as mf:
        manifest = json.load(mf)
    assert manifest['template_name_request'] == template_name
    assert manifest['template_name_used'] == template_name
    # Limpa arquivos
    if os.path.exists(manifest['image_path']):
        os.remove(manifest['image_path'])
    if os.path.exists(manifest_path):
        os.remove(manifest_path)

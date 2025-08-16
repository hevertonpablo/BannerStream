import pytest
from app.download import download_video
import os

@pytest.fixture
def sample_video_url():
    return "https://down-ws-br.vod.susercontent.com/api/v4/11110105/mms/br-11110105-6kfkq-lwooprv6zr06d5.16000081718735709.mp4"

def test_download_video(sample_video_url):
    output_path = "/tmp/test_video.mp4"
    result = download_video(sample_video_url, output_path)
    assert os.path.exists(result)
    assert os.path.getsize(result) > 0
    os.remove(result)

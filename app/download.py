import httpx
import os

def download_video(video_url: str, output_path: str) -> str:
    response = httpx.get(video_url, timeout=60)
    response.raise_for_status()
    with open(output_path, "wb") as f:
        f.write(response.content)
    return output_path

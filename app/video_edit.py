
# Patch para compatibilidade com Pillow >=10.0.0 (ANTIALIAS removido)
import PIL.Image
if not hasattr(PIL.Image, 'ANTIALIAS') and hasattr(PIL.Image, 'Resampling'):
    PIL.Image.ANTIALIAS = PIL.Image.Resampling.LANCZOS

from moviepy.editor import VideoFileClip, ImageClip, CompositeVideoClip
import os

def overlay_image_on_video(video_path: str, image_path: str, output_path: str, duration: int = 10):
    video = VideoFileClip(video_path)
    image = ImageClip(image_path).set_duration(duration)
    image = image.set_position(("center", "top")).resize(width=video.w)
    image = image.set_opacity(0.8)
    # Sobrepor imagem nos primeiros segundos do vídeo
    composite = CompositeVideoClip([
        video,
        image.set_start(0).set_end(duration)
    ])
    composite.write_videofile(output_path, codec="libx264", audio_codec="aac")
    return output_path

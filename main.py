from fastapi import FastAPI, Request
from pydantic import BaseModel
from app.tasks import process_video_task

app = FastAPI(title="BannerStream API", description="Manipulação de vídeo e envio via Telegram", version="1.0.0")

class ProductInfo(BaseModel):
    title: str
    price: str
    commission: str

class VideoRequest(BaseModel):
    video_url: str
    headline: str
    telegram_chat_id: str
    product_info: ProductInfo

@app.post("/process-video/")
async def process_video(request: VideoRequest):
    # Envia para fila Celery
    task = process_video_task.delay(request.dict())
    return {"task_id": task.id, "status": "queued"}

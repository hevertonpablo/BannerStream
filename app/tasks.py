
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from celery import Celery

celery_app = Celery(
    'bannerstream',
    broker='redis://redis:6379/0',
    backend='redis://redis:6379/0'
)

@celery_app.task
def process_video_task(request_data):
    import logging
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger("bannerstream.tasks")
    from app.download import download_video
    import os
    try:
        logger.info("[Celery] Iniciando processamento da task: %s", request_data)
        product_info = request_data["product_info"]
        video_url = product_info["video_url"]
        output_path = os.path.join("/tmp", os.path.basename(video_url))
        logger.info("[Celery] Baixando vídeo de %s para %s", video_url, output_path)
        download_video(video_url, output_path)
        logger.info("[Celery] Vídeo baixado com sucesso: %s", output_path)
        # 2. Renderizar template HTML -> imagem transparente
        from app.render import render_template_to_image
        from config.settings import TEMPLATE_MODE
        import random
        # Permite definir template fixo via request, senão usa config
        fixed_template = request_data.get("template_name")
        if TEMPLATE_MODE == "fixed" and fixed_template:
            template_name = fixed_template
        elif TEMPLATE_MODE == "fixed":
            template_name = "template1.html"  # default fixo
        else:
            # Seleção aleatória
            templates_dir = os.path.join(os.path.dirname(__file__), "../templates")
            templates = [f for f in os.listdir(templates_dir) if f.endswith(".html")]
            template_name = random.choice(templates)
        context = {
            "headline": request_data["headline"],
            "product_info": product_info
        }
        image_path = os.path.join("/tmp", "headline.png")
        logger.info(f"[Celery] Renderizando template '{template_name}' para imagem: {image_path}")
        render_template_to_image(template_name, context, image_path)
        logger.info("[Celery] Imagem renderizada: %s", image_path)
        # 3. Sobrepor imagem ao vídeo
        from app.video_edit import overlay_image_on_video
        final_video_path = os.path.join("/tmp", "final_video.mp4")
        from config.settings import HEADLINE_DURATION
        logger.info("[Celery] Sobrepondo imagem ao vídeo para gerar: %s", final_video_path)
        overlay_image_on_video(output_path, image_path, final_video_path, duration=HEADLINE_DURATION)
        logger.info("[Celery] Vídeo final gerado: %s", final_video_path)
        # 4. Enviar vídeo ao Telegram
        from app.telegram_send import send_video_to_telegram, build_markdown_caption
        bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
        chat_id = request_data["telegram_chat_id"]
        description = request_data.get("description", "")
        caption = build_markdown_caption(product_info, request_data["headline"], description)
        if bot_token:
            logger.info("[Celery] Enviando vídeo ao Telegram: chat_id=%s", chat_id)
            telegram_result = send_video_to_telegram(bot_token, chat_id, final_video_path, caption)
            logger.info("[Celery] Resultado do envio ao Telegram: %s", telegram_result)
        else:
            logger.error("[Celery] TELEGRAM_BOT_TOKEN não definido no ambiente!")
            telegram_result = {"error": "TELEGRAM_BOT_TOKEN não definido"}
        logger.info("[Celery] Task finalizada")
        return {"final_video_path": final_video_path, "telegram_result": telegram_result}
    except Exception as e:
        logger.exception("[Celery] Erro durante processamento da task: %s", e)
        return {"error": str(e)}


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
        import hashlib, time, json
        job_id = request_data.get('job_id') or f"job_{int(time.time()*1000)}"
        template_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../templates', template_name))
        with open(template_path, 'rb') as f:
            template_hash = hashlib.md5(f.read()).hexdigest()
        logger.info(f"[Celery] JOB_ID={job_id} TEMPLATE_MODE={TEMPLATE_MODE} template_name_request={fixed_template} template_selecionado={template_name} template_path={template_path} template_hash={template_hash}")
        # Mapeamento de formatação de headline por template
        template_map = {
            "headline_banner_template.html": lambda text: text,
            "headline_template.html": lambda text: text,
            "headline_text_border_radius_template.html": None,  # custom
            "headline_text_box_template.html": None,  # custom
            "headline_text_destaque.html": None,  # custom
            "template1.html": lambda text: text,
        }
        template_func = template_map.get(template_name)
        headline = request_data["headline"]
        # Funções customizadas (aproveitando lógica do BannerService)
        def escolher_palavra_destaque(texto):
            IGNORAR = {"a", "as", "o", "os", "de", "do", "da", "dos", "das", "em", "no", "na", "nos", "nas", "por", "para", "e", "que", "com", "sem", "um", "uma", "uns", "umas", "são", "se", "foi", "é", "ao"}
            palavras = texto.strip().split()
            palavras_validas = [p for p in palavras if p.lower() not in IGNORAR and len(p) > 3]
            if not palavras_validas:
                return palavras[len(palavras) // 2]
            return max(palavras_validas, key=len)
        def headline_text_border_radius(text):
            from textwrap import wrap
            num_blocos = 3 if len(text.split()) > 5 else 2
            blocos = wrap(text, width=len(text) // num_blocos + 2)
            blocos_html = "\n".join([f'<div class="headline-block">{bloco}</div>' for bloco in blocos])
            return blocos_html
        def headline_text_box_template(text):
            from textwrap import wrap
            highlight_word = escolher_palavra_destaque(text)
            palavras = text.strip().split()
            blocos = []
            linha = []
            for palavra in palavras:
                linha.append(palavra)
                if len(linha) >= 3:
                    blocos.append(" ".join(linha))
                    linha = []
            if linha:
                blocos.append(" ".join(linha))
            blocos_html = ""
            for bloco in blocos:
                if highlight_word.lower() in bloco.lower():
                    palavra_formatada = f'<span class="highlight">{highlight_word}</span>'
                    bloco_formatado = bloco.replace(highlight_word, palavra_formatada)
                    blocos_html += f'<div class="quote-line">{bloco_formatado}</div>\n'
                else:
                    blocos_html += f'<div class="quote-line">{bloco}</div>\n'
            return blocos_html
        def headline_text_destaque(text):
            highlight_word = escolher_palavra_destaque(text)
            highlight_html = f'<span class="highlight">{highlight_word}</span>'
            text_highlighted = text.replace(highlight_word, highlight_html)
            blocos_html = f'<div class="headline-block">{text_highlighted}</div>'
            return blocos_html
        # Aplica formatação conforme template
        if template_name == "headline_text_border_radius_template.html":
            headline_fmt = headline_text_border_radius(headline)
        elif template_name == "headline_text_box_template.html":
            headline_fmt = headline_text_box_template(headline)
        elif template_name == "headline_text_destaque.html":
            headline_fmt = headline_text_destaque(headline)
        else:
            headline_fmt = headline
        # Monta contexto para renderização
        if template_name == "template1.html":
            context = {"headline": headline_fmt, "product_info": product_info}
        else:
            context = {"headline": headline_fmt}
        image_path = os.path.join("/tmp", f"headline_{job_id}_{template_name.replace('.html','')}.png")
        logger.info(f"[Celery] JOB_ID={job_id} Renderizando template '{template_name}' para imagem: {image_path}")
        render_template_to_image(template_name, context, image_path)
        logger.info(f"[Celery] JOB_ID={job_id} Imagem renderizada: {image_path}. Confira o arquivo para inspeção visual.")
        # Manifest por job
        manifest = {
            "job_id": job_id,
            "template_name_request": fixed_template,
            "template_name_used": template_name,
            "template_path": template_path,
            "template_hash": template_hash,
            "image_path": image_path,
            "context": context,
            "timestamp": time.time()
        }
        manifest_path = os.path.join("/tmp", f"manifest_{job_id}.json")
        try:
            with open(manifest_path, 'w') as mf:
                json.dump(manifest, mf, indent=2, ensure_ascii=False)
            logger.info(f"[Celery] JOB_ID={job_id} Manifest gravado com sucesso: {manifest_path}")
        except Exception as e:
            logger.error(f"[Celery] JOB_ID={job_id} Erro ao gravar manifest: {manifest_path} - {e}")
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
